
#### Node afinnity

1. Label node minikube-m02

kubectl label nodes minikube-m02 disktype=ssd
kubectl label nodes minikube-m03 zone=m03
kubectl get nodes --show-labels

- Types of behivour 

requiredDuringSchedulingIgnoredDuringExecution : If there are not nodes fulfilling rules, pod is not scheduled and stays in pending state.

preferredDuringSchedulingIgnoredDuringExecution: Scheduler tries to assign based on rules, but if any rule is accomplish, pod is assigned to other node