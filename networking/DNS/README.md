
#### Setting enviroment

kubectl create namespace otro-ns
kubectl apply -f pods.yml
kubectl apply -f services.yml

#### DNS CORE resolution by namespace
 
kubectl exec -it front-end-1 -- curl web-service-2.otro-ns

#### Ingress practice

1. Kubectl apply pods.yml & kubectl apply -f ingress-back-and-front.yml

2. Validate if pod front-end-1 has egress to pod front-end-3 (Should not)

brandon@DESKTOP-FJ26QOR:~/documents/k8s-cka/networking/DNS$ kubectl exec -it front-end-1 -- curl  10.244.205.194
^Ccommand terminated with exit code 130

3. Validate if pod front-end-1 has egress to pod front-end-2 (Should have)

brandon@DESKTOP-FJ26QOR:~/documents/k8s-cka/networking/DNS$ kubectl exec -it front-end-1 -- curl  10.244.205.195
<!DOCTYPE html>
<html>

4. Validate if pod front-end-1 has ingress from front-end-2 (Should not)

brandon@DESKTOP-FJ26QOR:~/documents/k8s-cka/networking/DNS$ kubectl exec -it -n otro-ns front-end-2 -- curl  10.244.205.193
^Ccommand terminated with exit code 130

5. Validate if pod front-end-1 has ingress from front-end-3 (Should have)

brandon@DESKTOP-FJ26QOR:~/documents/k8s-cka/networking/DNS$ kubectl exec -it -n otro-ns front-end-3 -- curl  10.244.205.193
<!DOCTYPE html>
<html>
