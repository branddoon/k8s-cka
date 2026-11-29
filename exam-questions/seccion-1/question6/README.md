### Question 6

Create an nginx pod called nginx-resolver using the image nginx and expose it internally with a service called nginx-resolver-service. Test that you are able to look up the service and pod names from within the cluster. Use the image: busybox:1.28 for dns lookup. Record results in /root/CKA/nginx.svc and /root/CKA/nginx.pod

### Solution 

**1. Create nginx-resolver pod**

```bash
  kubectl run pod nginx-resolver --image=nginx --port=80
```

**2. Expose nginx-resolver pod as service**

```bash
  kubectl expose pod nginx-resolver --name=nginx-resolver-service --type=ClusterIP --port=30080 --target-port=80
```

**3. Create busybox pod for service**

Use DNS resolution for services: 

```
my-svc.my-namespace.svc.cluster-domain.example

```

Save nslookup in the nginx.svc file 

```bash
  kubectl run pod -it --rm dns-test --image=buxsybox:1.28 -- nslookup nginx-resolver-service.default.svc.cluster-domain.exa > /root/CKA/nginx.svc
```

**4. Create busybox pod for pod**

<pod-IPv4-address>.<namespace>.pod.<cluster-domain>

Use DNS resolution for pods:

```
<pod-IPv4-address>.<namespace>.pod.<cluster-domain>
```

Save nslookup in the nginx.pod file 

```bash

  kubectl get pods -o wide #obtain the IP | 10.244.0.240

  kubectl get cm coredns -n kube-system -o yaml | grep kubernetes #If your cluster use CoreDNS, obtain the cluster domain | cluster.local

  kubectl run pod -it --rm dns-test --image=buxsybox:1.28 -- nslookup ${POD_IP}.default.pod.cluster.local  > /root/CKA/nginx.pod
```


## References

- [DNS for Services and Pods](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/#services)