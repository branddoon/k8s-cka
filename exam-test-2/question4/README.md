#### Question 4

Create a new deployment called nginx-deploy, with image nginx:1.16 and 1 replica. Next, upgrade the deployment to version 1.17 using rolling update.


#### Solution

**1. Create deployment**

```sh
$  kubectl create deployment nginx-deploy \
  --image=nginx:1.16 \
  --replicas=1
```

**2. Update image** 

```sh
$ kubectl set image deployment/nginx-deploy \
nginx=nginx:1.17
```

***3. Validate**

```sh
$ kubectl rollout history deployment/nginx-deploy #should return 2 revisions

$ kubectl kubectl rollout history deployment/nginx-deploy --revision=2 #should return your revision changes
```