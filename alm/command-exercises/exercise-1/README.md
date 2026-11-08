## Working with entrypoint,CMD in docker

Both Docker and Kubernetes let you override each part:

 
| Dockerfile   | `docker run`                        | Kubernetes field | `kubectl run`                     |
|--------------|-------------------------------------|------------------|-----------------------------------|
| `ENTRYPOINT` | `--entrypoint <cmd>`                | `command`        | `--command -- <cmd> [args...]`    |
| `CMD`        | arguments after the image name      | `args`           | `-- [args...]` (no `--command`)   |

### Initial steps and set up for kubernetes. 

Firts build the image that we are going to use during this tutorial. 

```bash
# containerd / nerdctl
sudo nerdctl --namespace k8s.io build -t exercise-1:1.0.1 .
```
 
### Tutorial with Docker 

### 1. Override the ENTRYPOINT (run another Python file)

If you want to change entrypoint defined in the Dockerfile, specify `--entrypoint`command.Anything you write **after the image name** becomes the new `CMD`, so it is passed as arguments to the new entrypoint.

```bash
docker run --entrypoint "python" exercise-1:1.0.1 ../tmp/tst.py
```

### 2. Pass arguments without changing the ENTRYPOINT
 
Arguments after the image name replace `CMD` and are appended to the `ENTRYPOINT`:
 
```bash
docker run --rm exercise-1:1.0.1 --port=9090
# runs: python app.py --port=9090
```

##### 3. Validate SIGTERM execution (Additional)

As additional SIGTERM was included, it will help you to terminate the pod quickly once you execute `docker stop` command

```bash
docker run exercise-1:1.0.1
docker stop ${CONTAINER_ID}
```

### Tutorial with Kubernetes 

##### 1. Override the ENTRYPOINT with `command`

With `--command`, everything after `--` becomes the container's `command` (it replaces `ENTRYPOINT`, and the image's `CMD` is ignored).
 
```
kubectl run <name> --image=<image> --command -- <command> [args...]
```
 
```bash
kubectl run py-test-1 --image=exercise-1:1.0.1 --command -- python /tmp/tst.py
# runs: python /tmp/tst.py
```

##### Why if I need to add more arguments without touching entrypoint of the image?

Without `--command`, everything after `--` becomes the container's `args` (it replaces `CMD`). The image's `ENTRYPOINT` is kept.
 
```
kubectl run <name> --image=<image> -- [args...]
```
 
```bash
kubectl run py-test-2 --image=exercise-1:1.0.1 -- --port=9090
# runs: python app.py --port=9090
```

##### Why if I want to change ENTRYPOINT for a different execution

`--command` can run any program that exists in the image, not just Python:
 
```bash
kubectl run py-test-4 --image=exercise-1:1.0.1 --command -- sh /tmp/sh-tst.sh
# runs: sh /tmp/sh-tst.sh