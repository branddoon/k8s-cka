## Exercise 7 – HTTPS and HTTP→HTTPS redirect

```bash
openssl req -x509 -nodes -days 30 -newkey rsa:2048 \
  -keyout tls.key -out tls.crt -subj "/CN=app.lab.local"
kubectl create secret tls lab-tls --cert=tls.crt --key=tls.key -n lab
```

Add an HTTPS listener to the Gateway (`07-gateway-https.yaml`):

```yaml
  - name: https
    protocol: HTTPS
    port: 443
    hostname: app.lab.local
    tls:
      mode: Terminate
      certificateRefs:
      - name: lab-tls
    allowedRoutes:
      namespaces:
        from: Same
```

```bash
kubectl apply -f 07-gateway-https.yaml
```

Split the routes with `sectionName` (redirect on HTTP, serve on HTTPS):

```yaml
# 07-routes.yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app-redirect
spec:
  parentRefs:
  - { name: lab-gw, sectionName: http }
  hostnames: ["app.lab.local"]
  rules:
  - filters:
    - type: RequestRedirect
      requestRedirect:
        scheme: https
        statusCode: 301
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app
spec:
  parentRefs:
  - { name: lab-gw, sectionName: https }
  hostnames: ["app.lab.local"]
  rules:
  - backendRefs:
    - { name: app-v1, port: 5678 }
```

```bash
kubectl apply -f 07-routes.yaml
curl -I -H "Host: app.lab.local" $GW_URL/        # 301 → https://app.lab.local/
curl -k https://app.lab.local/                   # requires /etc/hosts and port 443 reachable
# With port-forward (8443:443):
curl -k --resolve app.lab.local:8443:127.0.0.1 https://app.lab.local:8443/
```
