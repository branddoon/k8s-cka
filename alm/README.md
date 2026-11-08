# ALM Kubernetes notes

## Updates and rollbacks

### Update strategies

| Strategy        | What it does                                              | Downtime |
|-----------------|-----------------------------------------------------------|----------|
| `RollingUpdate` | Replaces pods gradually (default)                         | No       |
| `Recreate`      | Deletes all old pods first, then creates the new ones     | Yes      |

The strategy is set in the Deployment spec:

```yaml
spec:
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1          # extra pods allowed above the desired count during the update
      maxUnavailable: 0    # pods that may be unavailable during the update
```

```yaml
spec:
  strategy:
    type: Recreate
```

### Trigger and follow an update

```bash
# Change the image (creates a new revision)
kubectl set image deployment/my-app my-app=my-app:2.0

# Record why it changed (shown in CHANGE-CAUSE in the history)
kubectl annotate deployment/my-app kubernetes.io/change-cause="update to 2.0"

# Watch the rollout until it finishes
kubectl rollout status deployment/my-app
```

### Rollback

```bash
# List all revisions
kubectl rollout history deployment/my-app

# Show the details of one revision
kubectl rollout history deployment/my-app --revision=2

# Go back to the previous revision
kubectl rollout undo deployment/my-app

# Go back to a specific revision
kubectl rollout undo deployment/my-app --to-revision=1
```

> A rollback creates a new revision with the old pod template, so revision numbers keep increasing.

## Commands and arguments

The container runs `ENTRYPOINT + CMD`. Docker and Kubernetes can override each part:

| Dockerfile   | `docker run`                    | Kubernetes field |
|--------------|---------------------------------|------------------|
| `ENTRYPOINT` | `--entrypoint`                  | `command`        |
| `CMD`        | arguments after the image name  | `args`           |

### Docker

```bash
docker run --name ubuntu-sleeper --entrypoint sleep2.0 ubuntu-sleeper 10
```

- `sleep2.0` replaces the `ENTRYPOINT`
- `10` replaces the `CMD`

### Kubernetes

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: ubuntu-sleeper
spec:
  containers:
    - name: ubuntu-sleeper
      image: ubuntu-sleeper
      command: ["sleep2.0"]   # replaces ENTRYPOINT
      args: ["10"]            # replaces CMD
```

> Setting `command` without `args` discards the image's `CMD`.

## ConfigMaps

Create a ConfigMap from literal values:

```bash
kubectl create configmap webapp-config-map \
  --from-literal=APP_COLOR=darkblue \
  --from-literal=APP_OTHER=disregard

kubectl describe configmap webapp-config-map
```

Use it in a pod as environment variables:

```yaml
spec:
  containers:
    - name: webapp
      image: webapp
      envFrom:
        - configMapRef:
            name: webapp-config-map
```

Or load a single key:

```yaml
      env:
        - name: APP_COLOR
          valueFrom:
            configMapKeyRef:
              name: webapp-config-map
              key: APP_COLOR
```

## Secrets

Create a generic Secret from literal values:

```bash
kubectl create secret generic db-secret \
  --from-literal=DB_HOST=sql01 \
  --from-literal=DB_USER=root

kubectl describe secret db-secret        # shows keys and sizes, not values
```

Use it in a pod:

```yaml
spec:
  containers:
    - name: webapp
      image: webapp
      envFrom:
        - secretRef:
            name: db-secret
```

> Secret values are only **base64-encoded**, not encrypted. Anyone who can read the Secret can decode it:
>
> ```bash
> kubectl get secret db-secret -o jsonpath='{.data.DB_HOST}' | base64 -d
> ```
>
> Also note that `--from-literal` leaves the value in your shell history. For real credentials, use `--from-file` or `--from-env-file`.

## Autoscaling: HPA and VPA

| Autoscaler | What it changes                         | Built into Kubernetes |
|------------|-----------------------------------------|-----------------------|
| HPA        | Number of pods (replicas)               | Yes                   |
| VPA        | CPU/memory requests of each pod         | No, must be installed |

### Horizontal Pod Autoscaler (HPA)

Requirements:
- [metrics-server](https://github.com/kubernetes-sigs/metrics-server) running in the cluster
- `resources.requests.cpu` set on the containers (the percentage is calculated against the request)

```bash
kubectl autoscale deployment my-app --cpu-percent=50 --min=1 --max=10

kubectl get hpa
kubectl describe hpa my-app
```

### Vertical Pod Autoscaler (VPA)

Requirement: the [VPA components](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler) installed in the cluster.

`vpa-hpa/vpa.yml`:

```yaml
apiVersion: autoscaling.k8s.io/v1
kind: VerticalPodAutoscaler
metadata:
  name: my-app-vpa
spec:
  targetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: my-app
  updatePolicy:
    updateMode: "Off"     # only recommend values; do not change pods
```

```bash
kubectl apply -f vpa-hpa/vpa.yml
kubectl describe vpa my-app-vpa      # see the recommendations
```

> Do not let HPA and VPA both act on CPU or memory for the same Deployment, because they will fight each other. Use VPA in `"Off"` mode (recommendations only) next to an HPA, or scale the HPA on a different metric.