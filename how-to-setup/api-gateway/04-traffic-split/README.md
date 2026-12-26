## Exercise 4 – Traffic splitting (weighted canary)

```yaml
  rules:
  - backendRefs:
    - { name: app-v1, port: 5678, weight: 90 }
    - { name: app-v2, port: 5678, weight: 10 }
```

```bash
kubectl apply -f 04-route.yaml
for i in $(seq 100); do curl -s -H "Host: app.lab.local" $GW_URL/; done | sort | uniq -c
```

**Challenge:** roll out 90/10 → 50/50 → 0/100 with `kubectl apply` while this runs in another terminal, and verify there are no errors:

```bash
while true; do curl -s -o /dev/null -w "%{http_code}\n" -H "Host: app.lab.local" $GW_URL/; sleep 0.2; done
```
