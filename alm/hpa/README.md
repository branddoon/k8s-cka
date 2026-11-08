#### HPA - CPU utilization

1. Create deployment and service of PHP image used for the example

```bash
$ kubectl apply -f php-deployment-and-service.yaml
```

2. Create hpa that inspects 50% of CPU utilization and increase replicas to 20 

```bash
kubectl autoscale deployment php-apache --cpu-percent=50 --min=1 --max=20
```

3. Verify metrics server in cluster 

4. Obtain pod of metrics

```bash
$ kubectl get pods -n kube-system | grep metrics 
```

5. if error appears by metrics server can not establish connection with kubelet by TLS. Disable TLS in metrics pod (just for development purposes, not at prod site)

6. Add in ***spec.containers[].args*** the flag `--kubelet-insecure-tls` 

7. Once metrics server works, PHP service is UP and HPA is created. Create pod and send HTTP request to PHP service.

```bash
kubectl run -it random-pod --image=busybox -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://php-apache; done"
```

8. Verify how HPA works by watch 

```bash
$ kubectl get hpa php-apache --watch

#Runs: 
NAME         REFERENCE               TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache   cpu: 0%/50%   1         10        1          49m
php-apache   Deployment/php-apache   cpu: 173%/50%   1         10        1          49m
php-apache   Deployment/php-apache   cpu: 231%/50%   1         10        4          50m
php-apache   Deployment/php-apache   cpu: 88%/50%    1         10        5          50m
php-apache   Deployment/php-apache   cpu: 107%/50%   1         10        5          50m
php-apache   Deployment/php-apache   cpu: 118%/50%   1         10        5          50m
php-apache   Deployment/php-apache   cpu: 103%/50%   1         10        5          51m
php-apache   Deployment/php-apache   cpu: 113%/50%   1         10        5          51m
php-apache   Deployment/php-apache   cpu: 98%/50%    1         10        5          51m
php-apache   Deployment/php-apache   cpu: 53%/50%    1         10        5          51m
php-apache   Deployment/php-apache   cpu: 60%/50%    1         10        5          52m
php-apache   Deployment/php-apache   cpu: 70%/50%    1         10        6          52m
php-apache   Deployment/php-apache   cpu: 79%/50%    1         10        8          52m
php-apache   Deployment/php-apache   cpu: 61%/50%    1         10        8          52m
php-apache   Deployment/php-apache   cpu: 65%/50%    1         10        8          53m
php-apache   Deployment/php-apache   cpu: 54%/50%    1         10        10         53m
php-apache   Deployment/php-apache   cpu: 50%/50%    1         10        10         53m
php-apache   Deployment/php-apache   cpu: 48%/50%    1         10        10         53m
php-apache   Deployment/php-apache   cpu: 52%/50%    1         10        10         54m
php-apache   Deployment/php-apache   cpu: 48%/50%    1         10        10         54m
php-apache   Deployment/php-apache   cpu: 51%/50%    1         10        10         54m
php-apache   Deployment/php-apache   cpu: 52%/50%    1         10        10         55m
php-apache   Deployment/php-apache   cpu: 49%/50%    1         10        10         55m
php-apache   Deployment/php-apache   cpu: 55%/50%    1         10        10         55m
php-apache   Deployment/php-apache   cpu: 48%/50%    1         10        10         55m
php-apache   Deployment/php-apache   cpu: 53%/50%    1         10        10         56m
php-apache   Deployment/php-apache   cpu: 49%/50%    1         10        10         56m
php-apache   Deployment/php-apache   cpu: 16%/50%    1         10        10         56m
php-apache   Deployment/php-apache   cpu: 0%/50%     1         10        10         56m
php-apache   Deployment/php-apache   cpu: 0%/50%     1         10        10         60m
php-apache   Deployment/php-apache   cpu: 0%/50%     1         10        10         61m
php-apache   Deployment/php-apache   cpu: 0%/50%     1         10        4          61m
php-apache   Deployment/php-apache   cpu: 0%/50%     1         10        1          62m
php-apache   Deployment/php-apache   cpu: 205%/50%   1         10        1          77m
```