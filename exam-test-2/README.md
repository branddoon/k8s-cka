#### Create ingress

kubectl create ingress webapp-ingress \
  --namespace=ingress-ns \
  --rule="kodekloud-ingress.app/=webapp-svc:80" \
  --class=nginx \
  --dry-run=client -o yaml

  ### Create deployment

- Create deployment

  kubectl create deployment nginx-deploy \
  --image=nginx:1.16 \
  --replicas=1

- Update image 

  kubectl set image deployment/nginx-deploy \
  nginx=nginx:1.17

- Check status 


#### State of rolling update
kubectl rollout status deployment/nginx-deploy

#### Confirm image is updated
kubectl describe deployment nginx-deploy | grep Image


#### Create role developer

kubectl create role developer --verb=create,list,get,update,delete --resource=pods

#### Create role binding

kubectl create rolebinding my-role-binding-1 \
> --role=developer \
> --user=john-develope

#### Validate access from john developer

cluster1-controlplane ~ ✖ kubectl auth can-i get pods --as=john-developer
yes

cluster1-controlplane ~ ➜  kubectl auth can-i get deployments --as=john-developer
no
