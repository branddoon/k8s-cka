## Exercise 5 – Filters: redirect, rewrite and headers

```yaml
  rules:
  # 301 redirect: /old/* -> /new/*  (client gets 301 + Location)
  - matches:
    - path: { type: PathPrefix, value: /old }
    filters:
    - type: RequestRedirect
      requestRedirect:
        path: { type: ReplacePrefixMatch, replacePrefixMatch: /new }
        statusCode: 301

  # Internal rewrite /api/* -> /*  + response header
  - matches:
    - path: { type: PathPrefix, value: /api }
    filters:
    - type: URLRewrite
      urlRewrite:
        path: { type: ReplacePrefixMatch, replacePrefixMatch: / }
    - type: ResponseHeaderModifier
      responseHeaderModifier:
        add:
        - { name: x-lab, value: gateway-api }
    backendRefs:
    - { name: app-v1, port: 5678 }

  # Default rule
  - backendRefs:
    - { name: app-v1, port: 5678 }
```

```bash
kubectl apply -f 05-route.yaml

# Redirect: see the Gateway's response (never reaches a pod)
curl -I -H "Host: app.lab.local" $GW_URL/old/x    # 301, Location: http://app.lab.local/new/x

# Follow the redirect (requires app.lab.local in /etc/hosts)
curl -L http://app.lab.local/old/x                # hello from v1 (hits the default rule)

# Rewrite: single request, no 301
curl -i -H "Host: app.lab.local" $GW_URL/api/foo  # header x-lab: gateway-api
```

**Remember:** `RequestRedirect` and `backendRefs` can't be in the same rule.

**Challenge:** change the `/old` rule to `URLRewrite` with `replacePrefixMatch: /new` and add `backendRefs`. Compare the `curl -i` output with the redirect's.
