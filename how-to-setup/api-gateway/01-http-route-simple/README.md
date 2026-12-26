## Exercise 1 – Basic hostname route

```yaml
# 02-route.yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app
spec:
  parentRefs:
  - name: lab-gw
  hostnames: ["app.lab.local"]
  rules:
  - backendRefs:
    - name: app-v1
      port: 5678
```

```bash
kubectl apply -f 01-route.yaml
curl -H "Host: app.lab.local" $GW_URL/     # hello from v1
curl -H "Host: other.local"   $GW_URL/     # 404: no hostname matches
curl $GW_URL/                              # 404: Host = the IP
```
