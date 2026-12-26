## Exercise 3 – Header and query param matching

```yaml
  - matches:
    - headers:
      - { name: x-canary, value: "true" }
    - queryParams:
      - { name: version, value: "2" }
    backendRefs:
    - { name: app-v2, port: 5678 }
```

```bash
kubectl apply -f 03-route.yaml
curl -H "Host: app.lab.local" -H "x-canary: true" $GW_URL/
curl -H "Host: app.lab.local" "$GW_URL/?version=2"
```