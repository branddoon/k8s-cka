### Update & rollback 

#### Update strategys
Strategys: 
 - Rolling udpate: Replace pods gradually 
 - Recreate: Delete all old pods and creates new ones

#### Rollback 

##### Back to last version
kubectl rollout undo deployment/mi-app

##### Back to specific version
kubectl rollout undo deployment/mi-app --to-revision=1

##### See details
kubectl rollout history deployment/mi-app --revision=2

#### Commands and arguments 

- In docker for ubuntu with entry point and command 

docker run --name ubuntu-sleeper  --entrypoint sleep2.0 ubuntu-sleeper 10

sleep2.0 <-- ENTRYPOINT
10 <-- COMMAND

- In kubernetes for entry point and command 

spec:
  containers:
    - name: ubuntu-sleeper
      image: ubuntu-sleeper
      command ["sleep2.0"]<-- ENTRYPOINT
      args: ["10"]<-- COMMAND
 

#### CM

kubectl create configmap webapp-config-map --from-literal=APP_COLOR=darkblue --from-literal=APP_OTHER=disregard

#### Secrets

kubectl create secret generic db-secret --from-literal=DB_Host=sql01 --from-literal=DB_User=root

#### HPA Horizontal Pod Autoscaler | Vertical Pod Autoscaler

1. 

kubectl autoscale deployment my-app \
  --cpu-percent=50 --min=1 --max=10

kubectl get hpa

2.

kubectl apply -f vpa-hpa/vpa.yml

kubetl describe vpa my-app-vpa
