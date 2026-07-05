
#### Setting enviroment

kubectl create namespace otro-ns
kubectl apply -f pods.yml
kubectl apply -f services.yml

#### Test connectivity

kubectl exec -it web -- sh
curl web-service | WORKS!
curl web-service-2.otro-ns | WORKS!