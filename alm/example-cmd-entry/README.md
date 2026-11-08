#### Overriding ENTRYPOINT and CMD: `my-sleep` example

The image is built from this Dockerfile:

```dockerfile
FROM busybox
ENTRYPOINT ["sleep"]
CMD ["5"]

```

### With Docker

```bash
# 1. No arguments: the default CMD is used
docker run --rm my-sleep
# runs: sleep 5

# 2. Override CMD: arguments after the image name replace CMD
docker run --rm my-sleep 10
# runs: sleep 10

# 3. Override ENTRYPOINT: --entrypoint replaces it, and the image's CMD is discarded
docker run --rm --entrypoint echo my-sleep "hello world"
# runs: echo "hello world"
```

### With Kubernetes

```bash
 kubectl run my-sleep-pod --image=my-sleep --command --dry-run=client -o yaml -- echo "hi"
```