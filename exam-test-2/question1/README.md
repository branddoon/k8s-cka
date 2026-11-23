#### Question 1

Create a StorageClass named local-sc with the following specifications and set it as the default storage class:

The provisioner should be kubernetes.io/no-provisioner
The volume binding mode should be WaitForFirstConsumer
Volume expansion should be enabled


#### Solution 

1. Search in the docs a SC example.

```
   https://kubernetes.io/docs/concepts/services-networking/ingress
```

2. Modify `name` `provisioner` `allowVolumeExpansion` `volumeBindingMode` `storageclass.kubernetes.io/is-default-class` parameters of the values indicated in the question. 