
Create an nginx pod called nginx-resolver using the image nginx and expose it internally with a service called nginx-resolver-service. Test that you are able to look up the service and pod names from within the cluster. Use the image: busybox:1.28 for dns lookup. Record results in /root/CKA/nginx.svc and /root/CKA/nginx.pod



    4  kubectl run nginx-resolver --image=nginx --port=80 
 kubectl expose pod nginx-resolver --name=nginx-resolver-service --type=ClusterIP --port=30080 --target-port=80


  kubectl run dns-lookup --image=busybox --dry-run=client -o yaml -- /bin/sh -c "while true; do wget nginx-resolver-service:30080 > tee /vol/nginx.svc /vol/nginx.pod; done; " > dnspod.yaml


cluster1-controlplane ~ ➜  cat dnspod.yaml
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: dns-lookup
  name: dns-lookup
spec:
  volumes:
  - name: dns-vol
    hostPath:
      path: /root/CKA/
  containers:
  - args:
    - /bin/sh
    - -c
    - 'while true; do wget -qO- nginx-resolver-service:30080 >> tee /vol/nginx.svc /vol/nginx.pod;
      done; '
    image: busybox
    name: dns-lookup
    volumeMounts:
    - name: dns-vol
      mountPath: /vol 
    resources: {}
  dnsPolicy: ClusterFirst
  restartPolicy: Always
status: {}
