## Exercise 6 – Multi-namespace and ReferenceGrant

Role model: the platform team owns the Gateway; app teams own their routes.

**Step 1.** Allow routes from namespaces with a label (see `06-gateway-selector.yaml`):

```yaml
    allowedRoutes:
      namespaces:
        from: Selector
        selector:
          matchLabels: { gateway-access: "true" }
```

```bash
kubectl apply -f 06-gateway-selector.yaml
kubectl label ns lab gateway-access=true    # keeps the original route accepted
kubectl create ns team-a
```

**Step 2.** A route in `team-a` pointing to a Service in `lab`:

```yaml
# 06-team-a-route.yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app-a
  namespace: team-a
spec:
  parentRefs:
  - name: lab-gw
    namespace: lab
  hostnames: ["a.lab.local"]
  rules:
  - backendRefs:
    - name: app-v2
      namespace: lab
      port: 5678
```

```bash
kubectl apply -f 06-team-a-route.yaml
kubectl get httproute app-a -n team-a -o yaml | grep -B2 -A3 "type: Accepted"
# → Accepted=False (NotAllowedByListeners): namespace lacks the label

kubectl label ns team-a gateway-access=true
# → Accepted=True, but ResolvedRefs=False (RefNotPermitted)
```

**Step 3.** `ReferenceGrant` in the **target** namespace (it's `v1beta1` in v1.2.1):

```yaml
# 06-refgrant.yaml
apiVersion: gateway.networking.k8s.io/v1beta1
kind: ReferenceGrant
metadata:
  name: allow-team-a
  namespace: lab
spec:
  from:
  - group: gateway.networking.k8s.io
    kind: HTTPRoute
    namespace: team-a
  to:
  - group: ""
    kind: Service
```

```bash
kubectl apply -f 06-refgrant.yaml
curl -H "Host: a.lab.local" $GW_URL/     # hello from v2
```
