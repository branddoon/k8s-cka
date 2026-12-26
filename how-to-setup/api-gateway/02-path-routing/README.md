## Exercise 2 – Path routing

```yaml
  rules:
  - matches:
    - path: { type: PathPrefix, value: /v2 }
    backendRefs:
    - { name: app-v2, port: 5678 }
  - backendRefs:
    - { name: app-v1, port: 5678 }
```

```bash
kubectl apply -f 02-route.yaml
curl -H "Host: app.lab.local" $GW_URL/v2        # v2
curl -H "Host: app.lab.local" $GW_URL/v2/foo    # v2
curl -H "Host: app.lab.local" $GW_URL/v2foo     # v1 (PathPrefix respects path segments)
```