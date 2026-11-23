#### Question 3 

A Deployment named webapp-deploy is running in the ingress-ns namespace and is exposed via a Service named webapp-svc.

Create an Ingress resource called webapp-ingress in the same namespace that will route traffic to the service. The Ingress must:

Use pathType: Prefix
Route requests sent to path / to the backend service
Forward traffic to port 80 of the service
Be configured for the host kodekloud-ingress.app
Note: The ingress controller in this cluster is Traefik (Kubernetes Ingress NGINX provider); it serves the nginx IngressClass and understands nginx.ingress.kubernetes.io annotations.

Test app availablility using the following command:

```sh
$ curl -s http://kodekloud-ingress.app/
```

#### Solution 

**1.Create ingress in the imperactive way**

```sh
$ kubectl create ingress webapp-ingress \
  --namespace=ingress-ns \
  --rule="kodekloud-ingress.app/=webapp-svc:80" \
  --class=nginx \
  --dry-run=client -o yaml
```

**2.Verify ingress and validate**

```sh
$ kubectl describe ingress webapp-ingress -n ingress-ns #should return your ingress

$ curl https://kodekloud-ingress.app/ #should return nginx page
```