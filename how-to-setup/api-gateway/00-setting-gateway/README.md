
## How to set Gateway

```yaml
# 01-gateway.yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: lab-gw
  namespace: lab
spec:
  gatewayClassName: nginx
  listeners:
  - name: http
    protocol: HTTP
    port: 80
    allowedRoutes:
      namespaces:
        from: Same
```

```bash
kubectl apply -f 01-gateway.yaml -n lab
kubectl get gateway lab-gw          # wait for PROGRAMMED=True
kubectl describe gateway lab-gw     # check Conditions and Listeners
```

---

## Finding the Gateway entry point

```bash
kubectl get svc -A | grep -i nginx
```

| If you see… | Version | Service to use |
|---|---|---|
| Only `nginx-gateway` in ns `nginx-gateway` | NGF 1.x | `nginx-gateway/nginx-gateway` |
| A new `lab-gw-nginx` Service in ns `lab` | NGF 2.x | `lab/lab-gw-nginx` |

Set `GW_URL` based on how you access it (so every `curl` stays the same):

```bash
# Option A – From a cluster node, using the ClusterIP
export GW_URL=http://$(kubectl get svc -n <ns> <svc> -o jsonpath='{.spec.clusterIP}')

# Option B – NodePort
NODE_IP=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}')
NODE_PORT=$(kubectl get svc -n <ns> <svc> -o jsonpath='{.spec.ports[?(@.port==80)].nodePort}')
export GW_URL=http://$NODE_IP:$NODE_PORT

# Option C – port-forward (LoadBalancer stuck in <pending>)
kubectl -n <ns> port-forward svc/<svc> 8888:80 --address 0.0.0.0 &
export GW_URL=http://localhost:8888
```

Test (should return 404 since there are no routes yet):

```bash
curl -i $GW_URL/
```

**Tip:** add the lab hostnames to `/etc/hosts` so you don't need `-H "Host: ..."` and so `curl -L` can follow redirects:

```bash
echo "<gateway-IP> app.lab.local a.lab.local" | sudo tee -a /etc/hosts
```

---