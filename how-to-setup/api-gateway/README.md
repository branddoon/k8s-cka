# Lab: Gateway API with HTTPRoute (kubeadm + NGINX Gateway Fabric)

Hands-on guide to learning Gateway API `HTTPRoute` on a **kubeadm** cluster that already has **NGINX Gateway Fabric (NGF)** installed.

**Reference environment**

| Component | Value |
|---|---|
| Cluster | kubeadm |
| Gateway API | v1.2.1, *standard* channel |
| Implementation | NGINX Gateway Fabric (`GatewayClass: nginx`) |

> Don't install another implementation or upgrade the CRDs: NGF is tied to the Gateway API version you already have.

---

## Table of contents

1. [Key concepts](#key-concepts)
2. [Pre-flight check](#0-pre-flight-check)
3. [Namespace and test backends](#1-namespace-and-test-backends)
4. [Setting the Gateway](00-setting-gateway/README.md)
5. [Exercise 1 – Basic hostname route](01-http-route-simple/README.md)
6. [Exercise 2 – Path routing](02-path-routing/README.md)
7. [Exercise 3 – Header and query param matching](03-header-and-query/README.md)
8. [Exercise 4 – Traffic splitting (canary)](04-traffic-split/README.md)
9. [Exercise 5 – Filters: redirect, rewrite and headers](05-filters/README.md)
10. [Exercise 6 – Multi-namespace and ReferenceGrant](06-multi-namespace/README.md)
11. [Exercise 7 – HTTPS and HTTP→HTTPS redirect](07-https/README.md)
12. [Exercise 8 – Debugging](08-debugging/README.md)
13. [Final challenges](#final-challenges-exam-style)
14. [CKA tips](#cka-tips)
15. [Cleanup](#cleanup)

---

## Key concepts

### Resources

| Resource | What it defines |
|---|---|
| `GatewayClass` |  Which controller implements the Gateways |
| `Gateway` | Entry points: listeners (port, protocol, hostname, TLS) and which routes it accepts |
| `HTTPRoute` | Routing rules: hostnames, matches, filters and backends |
| `ReferenceGrant` | Permission to reference resources across namespaces |

### Anatomy of an HTTPRoute

```yaml
spec:
  parentRefs:            # which Gateway (and listener) it attaches to
  hostnames:             # which domains it answers (Host header / SNI)
  rules:
  - matches:             # conditions: path, headers, queryParams, method
    filters:             # transformations: redirect, rewrite, headers...
    backendRefs:         # where traffic goes (Services)
```

### `hostnames`

Defines which domain names the route answers. The Gateway compares the request's `Host` header (and SNI for HTTPS) against this list.

- Accepts multiple values: `["app.lab.local", "www.lab.local"]`.
- Wildcards: `"*.lab.local"` matches `a.lab.local` but **not** `lab.local`. An exact name wins over a wildcard.
- If omitted, the route accepts any Host (as long as the listener allows it).
- Must intersect with the listener's `hostname`; otherwise the route is `Accepted=False` with `NoMatchingListenerHostname`.
- Name only: no port, no path.
- In NGINX it becomes `server { server_name app.lab.local; ... }`.

### `backendRefs` → Service → Pods

The backend is declared as a **Service** (`kind: Service` by default), but traffic **does not go through the ClusterIP**. NGF reads the Service's **EndpointSlices** and sends traffic straight to the pod IPs.

```
Client → Gateway (NGINX) → Pod IP:targetPort
              ↑
     reads the Service's EndpointSlices
```

- The `port` in `backendRefs` is the **Service** `port` (not the `targetPort`).
- A Service with no ready pods gives **502/503**, not `ResolvedRefs=False` (the Service exists; what's missing is endpoints).

### Redirect vs. Rewrite

| | `RequestRedirect` | `URLRewrite` |
|---|---|---|
| Who changes the path? | The **client** makes a new request | The **Gateway**, internally |
| Does the client notice? | Yes: gets a 301/302 + `Location` header | No |
| Does it reach the backend? | No (not in that request) | Yes, with the modified path |
| Has `backendRefs`? | No | Yes |

Redirect flow:

```
1. curl → Gateway:  GET /old   (Host: app.lab.local)
2. Gateway → curl:  301 Moved Permanently
                    Location: http://app.lab.local/new
3. curl → Gateway:  GET /new        ← only if the client follows the redirect (curl -L)
4. Gateway → Pods                   ← according to the rule that matches /new
```

### `ReplacePrefixMatch` vs. `ReplaceFullPath`

- **`ReplacePrefixMatch`**: replaces **only the prefix that matched** and keeps the rest. Requires a `type: PathPrefix` match.
- **`ReplaceFullPath`**: replaces the entire path with a fixed value.

With `PathPrefix: /api` and `replacePrefixMatch: /`:

| Request | Resulting path |
|---|---|
| `/api` | `/` |
| `/api/users` | `/users` |
| `/api/users/7?x=1` | `/users/7?x=1` |

With `replaceFullPath: /status`, any of those requests becomes `/status`.

Works the same inside `URLRewrite` (internal change) and `RequestRedirect` (goes into `Location`).

### Match logic

- Multiple entries in `matches` → **OR**.
- Conditions within the same entry (`path` + `headers`) → **AND**.
- Across rules, the **most specific** wins (exact path > longest prefix > more headers...), not the first one in the YAML.

---

## 0. Pre-flight check

```bash
kubectl get nodes                          # all Ready
kubectl get gatewayclass nginx             # ACCEPTED=True
kubectl get deploy,svc -n nginx-gateway    # NGF control plane
```

---

## 1. Namespace and test backends

Two versions of an app that reply with their name:

```bash
kubectl create ns lab
kubectl config set-context --current --namespace=lab

for v in v1 v2; do
  kubectl create deployment app-$v --image=hashicorp/http-echo -- /http-echo -text="hello from $v" -listen=:5678
  kubectl expose deployment app-$v --port=5678
done

kubectl get pods,svc
```

---

## Final challenges (exam style)

1. **5 minutes, no peeking:** Gateway + route sending `/shop` to `shop:8080` and everything else to `web:80`.
2. **Migration:** convert this Ingress to HTTPRoute: host `store.local`, `/api` → `api:3000`, `/` → `front:80`.
3. **Troubleshooting:** break a route with one of the errors from the Exercise 8 table, wait a day, and fix it using only `kubectl describe` and the `status`.

---

## CKA tips

- `kubectl explain httproute.spec.rules --recursive` to recall fields.
- The [gateway-api.sigs.k8s.io](https://gateway-api.sigs.k8s.io/) docs are allowed: bookmark the *HTTP routing* and *HTTP redirects and rewrites* guides.
- There are no imperative commands for HTTPRoute: practice writing the YAML fast.
- For any problem, start by reading the route's `status.parents[].conditions` and the Gateway's `status.listeners`.

---

## Cleanup

```bash
kubectl delete ns lab team-a
kubectl config set-context --current --namespace=default
# If you added entries to /etc/hosts, remove them:
sudo sed -i '/lab.local/d' /etc/hosts
```

This deletes the Gateway, routes, backends and Secret. NGINX Gateway Fabric and the CRDs are left untouched.
