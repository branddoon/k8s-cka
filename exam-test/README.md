
#### Exposing app with service ClusterIP TYPE

kubectl create deployment my-nginx-1 --image=nginx --port=80
kubectl expose deployment my-nginx-1 --name=my-nginxs-expose-1 --port=30089 --target-port=80 --type=ClusterIP
