### Empty node and mark unschedulable

kubectl drain node01 --ignore-daemonsets

kubectl uncordon node01 

kubectl cordon node01


### backup etcd

etcdctl snapshot save - is used for creating .db snapshots from live etcd clusters.
etcdctl snapshot status -  provides metadata information about the snapshot file.
etcdutl snapshot restore - is used to restore a .db snapshot file.

Steps to do backup

1. Execute snapshot save command 

sudo ETCDCTL_API=3 etcdctl snapshot save backup-etcd.db \ 
--endpoints=https://192.168.49.2:2379 \ 
--cacert=/var/lib/minikube/certs/etcd/ca.crt \
--cert=/var/lib/minikube/certs/etcd/server.crt \ 
--key=/var/lib/minikube/certs/etcd/server.key

2. Verify with snapshot status 
sudo ETCDCTL_API=3 etcdctl snapshot status etcd-backup.db --write-out=table

3. Restore backup 

sudo ETCDCTL_API=3 etcdctl snapshot restore etcd-backup.db \
  --data-dir=/var/lib/etcd-restore

4. Edit etcd pod in /etc/kubernetes/manifests/etcd.yaml it should point to the restore directory 

--data-dir=/var/lib/etcd-restore

5. Verify restore with kubectl get [deployment/pods/services] 


#### How to start in WSL

1. Turn off swap

free -h
sudo swapoff -a

2. Start containerd, kubelet, 
sudo systemctl start containerd
sleep 5
sudo systemctl start kubelet
sudo systemctl status kubelet

#### Backup and restore | using kubernetes with etcd static pod 
 
1. Take a snapshot 

sudo etcdctl snapshot save backup.db \
--endpoints=https://192.168.195.181:2379 \
--cacert=/etc/kubernetes/pki/etcd/ca.crt \
--cert=/etc/kubernetes/pki/apiserver-etcd-client.crt \
--key=/etc/kubernetes/pki/apiserver-etcd-client.key

2. Verify status 

sudo ectdutl snapshot status backup.db

3. Restore

sudo etcdutl snapshot restore backup-etcd.db --data-dir=/var/lib/etcd-restore

4. Modify hostPath in kubernetes static pod yaml, pointing to the restore directory "etcd-restore"

sudo grep -A3 "hostPath" /etc/kubernetes/manifests/etcd.yaml
  - hostPath:
      path: /etc/kubernetes/pki/etcd
      type: DirectoryOrCreate
    name: etcd-certs
  - hostPath:
      path: /var/lib/etcd-restore
      type: DirectoryOrCreate
    name: etcd-data