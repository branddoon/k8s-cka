### Question 1

Create a StorageClass named local-sc with the following specifications and set it as the default storage class:

The provisioner should be kubernetes.io/no-provisioner
The volume binding mode should be WaitForFirstConsumer
Volume expansion should be enabled


### Solution 

**1. Search in the docs a SC example.**

```
   https://kubernetes.io/docs/concepts/services-networking/ingress
```

**2. Modify `name` `provisioner` `allowVolumeExpansion` `volumeBindingMode` `storageclass.kubernetes.io/is-default-class` parameters of the values indicated in the question**

This generates:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: local-sc
  annotations:
    storageclass.kubernetes.io/is-default-class: "true"
provisioner: kubernetes.io/no-provisioner
allowVolumeExpansion: true
volumeBindingMode: WaitForFirstConsumer
```

**3. Apply file and validate**

```sh
$ kubectl apply -f sc-1.yaml

$ kubectl get sc #Should return local-sc storage class
```