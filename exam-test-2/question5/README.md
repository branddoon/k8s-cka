# Kubernetes: Create a User with Client Certificates + RBAC

This guide creates a new Kubernetes user (`john`) that signs in with an X.509 client certificate. It also gives the user permission to manage pods in one namespace through RBAC.

## Prerequisites

- `kubectl` configured with **cluster-admin** access (to approve CSRs and create RBAC objects)
- `openssl`
- Optional: alias `k=kubectl` (this guide writes `kubectl` in full)

## Variables

Set these once so every command below works without edits:

```bash
export K8S_USER=john
export K8S_GROUP=developers
export NAMESPACE=default
export CLUSTER_NAME=$(kubectl config view --minify -o jsonpath='{.clusters[0].name}')
```

> Kubernetes has no "User" object. The user's identity comes from the certificate: **CN = username** and **O = group**.

---

## 1. Generate a private key

```bash
openssl genrsa -out ${K8S_USER}.key 3072
```

## 2. Generate a Certificate Signing Request (CSR)

The subject's `CN` must be the username, and `O` sets the user's group.

```bash
openssl req -new -key ${K8S_USER}.key -out ${K8S_USER}.csr \
  -subj "/CN=${K8S_USER}/O=${K8S_GROUP}"
```

## 3. Submit the CSR to Kubernetes

```bash
cat <<EOF | kubectl apply -f -
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: ${K8S_USER}-csr
spec:
  request: $(base64 < ${K8S_USER}.csr | tr -d '\n')
  signerName: kubernetes.io/kube-apiserver-client
  expirationSeconds: 86400  # 1 day
  usages:
  - client auth
EOF
```

## 4. Check the CSR

```bash
kubectl get csr ${K8S_USER}-csr
```

The `CONDITION` column should read `Pending`.

## 5. Approve the CSR

```bash
kubectl certificate approve ${K8S_USER}-csr
```

Run `kubectl get csr ${K8S_USER}-csr` again. The condition should now read `Approved,Issued`.

## 6. Export the signed certificate

```bash
kubectl get csr ${K8S_USER}-csr -o jsonpath='{.status.certificate}' | base64 -d > ${K8S_USER}.crt
```

Optional: inspect it.

```bash
openssl x509 -in ${K8S_USER}.crt -noout -subject -enddate
```

## 7. Create a Role

```bash
kubectl create role developer \
  --verb=create,get,list,update,delete \
  --resource=pods \
  -n ${NAMESPACE}
```

## 8. Bind the Role to the user

```bash
kubectl create rolebinding developer-${K8S_USER} \
  --role=developer \
  --user=${K8S_USER} \
  -n ${NAMESPACE}
```

> To grant access to the whole group, use `--group=${K8S_GROUP}` instead of `--user`.

## 9. Add the user to your kubeconfig

```bash
kubectl config set-credentials ${K8S_USER} \
  --client-key=${K8S_USER}.key \
  --client-certificate=${K8S_USER}.crt \
  --embed-certs=true

kubectl config set-context ${K8S_USER} \
  --cluster=${CLUSTER_NAME} \
  --user=${K8S_USER} \
  --namespace=${NAMESPACE}
```

---

## Verification

### Authorization (RBAC): impersonate the user with your admin credentials

```bash
kubectl auth can-i list pods --as=${K8S_USER} -n ${NAMESPACE}         # yes
kubectl auth can-i list deployments --as=${K8S_USER} -n ${NAMESPACE}  # no
kubectl get pods --as=${K8S_USER} -n ${NAMESPACE}
```

`--as` only tests permissions. It does **not** use the certificate.

### Authentication: use the user's own certificate

```bash
kubectl --context=${K8S_USER} get pods                # allowed
kubectl --context=${K8S_USER} get pods -n kube-system # Forbidden
kubectl --context=${K8S_USER} auth whoami             # kubectl v1.28+
```

---

## Cleanup

```bash
kubectl delete rolebinding developer-${K8S_USER} -n ${NAMESPACE}
kubectl delete role developer -n ${NAMESPACE}
kubectl delete csr ${K8S_USER}-csr
kubectl config delete-context ${K8S_USER}
kubectl config delete-user ${K8S_USER}
rm -f ${K8S_USER}.key ${K8S_USER}.csr ${K8S_USER}.crt
```

## Notes

- The certificate expires after `expirationSeconds` (1 day here). To renew it, repeat steps 2–6 and step 9.
- Kubernetes cannot revoke a client certificate. Limit the damage of a leaked cert by giving it a short lifetime and by removing the RoleBinding.
- Keep `${K8S_USER}.key` private. Anyone who has the key and cert can act as this user.

## References

- [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)
- [Certificates and Certificate Signing Requests](https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/)
- [CertificateSigningRequest API (v1)](https://kubernetes.io/docs/reference/kubernetes-api/certificates/certificate-signing-request-v1/)