
1. Create CM by applying cm.yml

2. Create service account and cluster role binding

2.1 Check cluster roles 

kubectl get clusterrole -n kube-system | grep scheduler
system:kube-scheduler                                                  2026-07-18T00:22:11Z
system:volume-scheduler                                                2026-07-18T00:22:10Z

2.3 Create service account my-scheduler
kubectl create serviceaccount my-scheduler -n kube-system

2.4 Create binding of kube-scheduler
kubectl create clusterrolebinding my-scheduler-as-kube-scheduler \
> --clusterrole=system:kube-scheduler \
> --serviceaccount=kube-system:my-scheduler

2.5 Create binding of volume-scheduler for PVC's purposes
kubectl create clusterrolebinding my-scheduler-as-volume-scheduler \
  --clusterrole=system:volume-scheduler \
  --serviceaccount=kube-system:my-scheduler


2.6 Create role for CM
kubectl create role my-scheduler-cm-role --verb=create,list,get,update,delete,watch --resource=configmaps -n kube-system

2.7 Create rolebinding 
kubectl create rolebinding my-scheduler-cm-binding --role=my-scheduler-cm-role --serviceaccount=kube-system:my-scheduler -n kube-system

3. Create pod by applying pod-scheduler.yml

4. Validates by creating pod with schedulerName