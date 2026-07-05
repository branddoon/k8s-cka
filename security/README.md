#### Certificates CSR

- Create CSR 
kubectl apply csr/brandon.yml 

- View CSR
kubectl get csr

- Approve CSR
kubectl certificate approve brandon

- Obtain cert signed by CSR
kubectl get csr brandon -o jsonpath='{.status.certificate}' | base64 -d > brandon.crt

- Deny CSR & delete

kubectl certificate deny agent-smith
kubectl delete csr agent-smith


#### Kube config

kubectl config current-context --kubeconfig my-kube-config
kubectl config --kubeconfig=/root/my-kube-config use-context research


#### kube API server
curl https://${HOST}/apis \
--key  ~/documents/k8s-cka/security/csr/brandon.key \
--cert  ~/documents/k8s-cka/security/csr/brandon.crt \
--cacert /home/brandon/.minikube/ca.crt


#### RBAC

- View roles
kubectl get roles

- View role bindings
kubectl get rolebindings

- View more details about role
kubectl describe role developer

- View details of an existing rolebinding
kubectl describe rolebinding devuser-developer-binding

- Check if you can create deployments 
kubectl auth can-i create deployments --as dev-user

- Create a role 
kubectl create role developer --namespace=default --verb=list,create,delete --resource=pods

- Create role binding
kubectl create rolebinding dev-user-binding --namespace=default --role=developer --user=dev-user


#### RBAC - CLUSTER SCOPE

- See cluster roles
kubectl get clusterrole

- See cluster role bindings 
kubectl get clusterrolebindings


#### Service accounts

- List service accounts
kubectl get serviceaccounts

- Create service account 

kubectl create serviceaccount dashboard-sa


#### Secret for docker registry



- Create a secret for accesing docker registry

kubectl create secret docker-registry private-reg-cred --docker-username=dock_user --docker-password=dock_password --docker-server=myprivateregistry.com:5000 --docker-email=dock_user@myprivateregistry.com


- Add to the deployment at section "spec.template.spec"

imagePullSecrets:
- name: private-reg-cred


#### Security context 

- Docker runs process as root user by default with CAPABILITIES

- Run process at pod level 
spec:
  securityContext:
    runAsUser: 1001

- Run process at container level
  containers:
     securityContext:
      runAsUser: 1002

- Run as root user with capability SYS_TIME & NET_ADMIN

spec:
  containers:
  - command:
    - sleep
    - "4800"
    image: ubuntu
    name: ubuntu-sleeper
    securityContext:
      capabilities:
        add: ["SYS_TIME", "NET_ADMIN"]  


#### Network policies 
-Network trafic control between pods,namespaces and extenal IP's. Network policies allow or deny access.

Selectors:
- podSelector -
ingress:
  - from:
    - podSelector:
        matchLabels:
          role: frontend

- namespaceSelector -
ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: production

- ipBlock 
ingress:
  - from:
    - ipBlock:
        cidr: 192.168.1.0/24
        except:
          - 192.168.1.5/32

- If Ingress is declared in policyTypes but there are no rules. Then it blocks all ingress trafic.
policyTypes:
  - Ingress
ingress: [] # blocks all trafic here.

- Review network policies
kubectl get networkpolicy


#### CRD Custom Resource Definition

- It is an extension of the Kubernetes API that is not necessarily available in a default Kubernetes installation.
- Can be cluster scoped or namespace scoped


#### Custom Controller 
