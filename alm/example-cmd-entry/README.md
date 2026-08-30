#### Overriding CMD
# 1. Whitout arguments use CM by default
docker run mi-sleep
# executes: sleep 5

# 2. Overwriting CMD, sleeps ten seconds
docker run mi-sleep 10
# executes: sleep 10

# 3. Overwriting ENTRYPOINT
docker run --entrypoint echo mi-sleep "hola mundo"
# executes: echo "hola mundo"


#### From K8S

 kubectl run my-sleep-pod --image=my-sleep --command --dry-run=client -o yaml -- echo "hi"
