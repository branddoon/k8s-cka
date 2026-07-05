### Empty node and mark unschedulable

kubectl drain node01 --ignore-daemonsets

kubectl uncordon node01 

kubectl cordon node01


### backup etcd

etcdctl snapshot save - is used for creating .db snapshots from live etcd clusters.
etcdctl snapshot status -  provides metadata information about the snapshot file.
etcdutl snapshot restore - is used to restore a .db snapshot file.