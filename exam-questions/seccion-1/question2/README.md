### Question 2

Create a deployment named logging-deployment in the namespace logging-ns with 1 replica, with the following specifications:

1) The main container must be named app-container, use the image busybox, and start by creating a log directory /var/log/app and run the below command to simulate generating logs:

while true; do 
  echo "Log entry" >> /var/log/app/app.log
  sleep 5
done

2) Add a co-located container named log-agent that also uses the busybox image and runs these commands:

touch /var/log/app/app.log
tail -f /var/log/app/app.log

3) Both containers must share the same emptyDir volume mounted at /var/log/app.

4) Use any consistent label for the Deployment selector and the Pod template labels (the exact key/value is up to you, as long as they match).

log-agent logs should display the entries logged by the main app-container.

### Solution 

**1. Generate a base manifest imperatively**

```sh
kubectl create deployment logging-deployment \
  --image=busybox \
  --replicas=1 \
  -n logging-ns \
  --dry-run=client -o yaml > dep-1.yaml
```

This generates:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: logging-deployment
  name: logging-deployment
  namespace: logging-ns
spec:
  replicas: 1
  selector:
    matchLabels:
      app: logging-deployment
  strategy: {}
  template:
    metadata:
      labels:
        app: logging-deployment
    spec:
      containers:
      - image: busybox
        name: busybox
        resources: {}
status: {}
```

**2. Edit the manifests**

- Rename the container `busybox` → `app-container` and add its command.
- Add the `log-agent` sidecar container.
- Add the shared `emptyDir` volume and mount it in both containers.
- Remove the empty fields (`strategy`, `resources`, `status`).

Final `dep-1.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: logging-deployment
  name: logging-deployment
  namespace: logging-ns
spec:
  replicas: 1
  selector:
    matchLabels:
      app: logging-deployment
  template:
    metadata:
      labels:
        app: logging-deployment
    spec:
      volumes:
      - name: log-volume
        emptyDir: {}
      containers:
      - name: app-container
        image: busybox
        command: ["/bin/sh", "-c"]
        args:
        - mkdir -p /var/log/app && while true; do echo "Log entry" >> /var/log/app/app.log; sleep 5; done
        volumeMounts:
        - name: log-volume
          mountPath: /var/log/app
      - name: log-agent
        image: busybox
        command: ["/bin/sh", "-c"]
        args:
        - touch /var/log/app/app.log && tail -f /var/log/app/app.log
        volumeMounts:
        - name: log-volume
          mountPath: /var/log/app
```

**3. Apply and verify**

```sh
kubectl apply -f dep-1.yaml

# Pod should show 2/2 READY
kubectl get pods -n logging-ns

# Sidecar should print "Log entry" every 5 seconds
kubectl logs deploy/logging-deployment -c log-agent -n logging-ns -f
```
