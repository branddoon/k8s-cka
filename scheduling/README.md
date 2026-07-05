#### Declarative resources

- Create POD 

kubectl run nginx --image=nginx --dry-run=client -o yaml

- Generate Deployment YAML

kubectl create deployment --image=nginx nginx --dry-run=client -o yaml

- Generate Deployment with 4 replicas

kubectl create deployment --iamge=nginx nginx --replicas=4

- Scale Deployment manual

kubectl scale

- Service - Create a service named redis-service of type ClusterIP to expose pod redis on port 6379

#### Imperative resources

kubectl expose pod redis --port=6379 --name redis-service --dry-run=client -o yaml

kubectl create service clusterip redis --tpc=6379:6379 --dry-run=client -o yaml

#### Taint & Tolerations

- Add Taint to node

kubectl tain nodes <name-of-node> key=value:Effect
kubectl taint nodes minikube env=prod:NoSchedule

Possible effects: 
 - NoSchedule - No schedule new pods in a node (existins pods stay attached)
 - PreferNoSchedule - Tries to do not schedule pods, but there is not guaranteed.
 - NoExecute - Do not schedule new pods and expel existing ones which do not tolerate Taint.

 - Remove Taint from node

 kubectl taint nodes <name-of-node> key=value:Effect-

 - Add toleration to a pod 

 kubectl apply -f tolerations/toleration-1.yaml


 --

 kubectl describe nodes node01 | grep -A 7 -i Labels
 kubectl label node node01 color=blue 
 kubectl describe ndoe controlplane | grep -i Taint

 #### Static pods 

 kubectl run static-busybox --image=busybox -n default --dry-run=client -o yaml --command sleep 100 > /etc/kubernetes/manifests/static-busybox.yaml

- Where Kubelete searchs static pods. 

$ grep -i staticpod /var/lib/kubelet/config.yaml
$ staticPodPath: /etc/kubernetes/manifests


#### Priority classes

- Create template
kubectl create priorityclass mi-priority-class \
  --value=1000000 \
  --global-default=false \
  --description="Mi clase de prioridad personalizada" \
  --dry-run=client -o yaml

--preemption-policy PreemptLowerPriority (default) o Never

PreemptLowerPriority: When pod with high priority is not possible to schedule for lack of resources, kubernetes evicts pods with less priority
Never: Pods with high priority waits resources, kubernetes doesn't evict pods.

- get pods by NAME & PRIORITY
kubectl get pods -o custom-columns="NAME:.metadata.name,PRIORITY:.spec.priorityClassName"