Create a new service account with the name pvviewer. Grant this Service account access to list all PersistentVolumes in the cluster by creating an appropriate cluster role called pvviewer-role and ClusterRoleBinding called pvviewer-role-binding.
Next, create a pod called pvviewer with the image: redis and serviceAccount: pvviewer in the default namespace.

ServiceAccount: pvviewer

ClusterRole: pvviewer-role

ClusterRoleBinding: pvviewer-role-binding

Pod: pvviewer

Is the pod configured to use ServiceAccount pvviewer?



1. kubectl create serviceaccount pvviewer

controlplane ~ ✖ kubectl create clusterrole pvviewer-role --verb=list --resource=persistentvolumes 
role.rbac.authorization.k8s.io/pvviewer-role created

controlplane ~ ➜  kubectl create clusterrolebinding pvviewer-role-binding --user=pvviewer --role=pvviewer-role
rolebinding.rbac.authorization.k8s.io/pvviewer-role-binding created



controlplane ~ ➜  cat pod-redis.yaml
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: pvviewer
  name: pvviewer
spec:
  serviceAccountName: pvviewer
  containers:
  - image: redis
    name: pvviewer
    resources: {}
  dnsPolicy: ClusterFirst
  restartPolicy: Always
status: {}

controlplane ~ ✖ kubectl auth can-i list pv --as=pvviewer
Warning: resource 'persistentvolumes' is not namespace scoped

yes


kubectl create configmap app-config -n cm-namespace --from-literal=ENV=production --from-literal=LOG_LEVEL=info
configmap/app-config created

kubectl set env deployment/cm-webapp -n cm-namespace \
  --from=configmap/app-config



Dudas

kubeconfig

pvc modes

