## Exercise 8 – Debugging

Break each thing on purpose, read the `status`, then fix it.

```bash
kubectl get httproute <name> -o jsonpath='{range .status.parents[*].conditions[*]}{.type}={.status} {.reason}{"\n"}{end}'
kubectl describe gateway lab-gw
```

| What you break | What you'll see |
|---|---|
| Misspelled Service name | `ResolvedRefs=False BackendNotFound` |
| Route in a namespace without the label | `Accepted=False NotAllowedByListeners` |
| `sectionName: nonexistent` | `Accepted=False NoMatchingParent` |
| Hostname not matching the HTTPS listener | `Accepted=False NoMatchingListenerHostname` |
| Cross-namespace backend without ReferenceGrant | `ResolvedRefs=False RefNotPermitted` |
| Deployment scaled to 0 replicas | Route OK, but curl returns 502/503 |
| Wrong `gatewayClassName` | Gateway never reaches `Programmed=True` |

See what NGINX is doing under the hood:

```bash
# Control plane logs (why something is rejected)
kubectl logs -n nginx-gateway deploy/nginx-gateway -c nginx-gateway --tail=50

# Config generated from your HTTPRoutes
# NGF 1.x:
kubectl exec -n nginx-gateway deploy/nginx-gateway -c nginx -- nginx -T | less
# NGF 2.x:
kubectl exec -n lab deploy/lab-gw-nginx -- nginx -T | less

# Confirm the upstream uses pod IPs, not the ClusterIP
kubectl get endpointslices -l kubernetes.io/service-name=app-v1
kubectl exec -n nginx-gateway deploy/nginx-gateway -c nginx -- nginx -T | grep -A5 "upstream lab_app-v1"
```

In `nginx -T` you'll see each hostname become a `server_name`, each `match` a `location`, and each weight a `split_clients`.
