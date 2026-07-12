#### Networking concepts

- is to list and modify interfaces in the host 
ip link 

- see the assign IP addresses on the interfaces 
ip addr 

- Set IP addresses on the interfaces 
ip addr add 192.168.1.10/24 dev eth0

- view the route table 
ip route 

- Add entries in the routing table 
ip route add 192.168.1.0/24 via 192.168.2.1

- Check if IP forwading is enabled, if you are working with a host configured as router

cat /proc/sys/net/ipv4/ip_forward

- DNS by IP
/etc/hosts

- DNS resolution config file
/etc/resolv.conf

- Create a namespace 
ip netns add red 

- List namespaces
ip netns

- See the interfaces inside of namespace
ip netns exec red ip link OR ip -n red link

- See iptables 
iptables -nvL -t nat

- Which port is listenign scheduler?
netstat -nplt | grep scheduler

- Count how many clients listening etcd
netstat -anp | grep etcd | grep 2379 | wc -l

#### Practice of namespaces

1. Create internal bridge network and namespaces

ip link add v-net-0 type bridge
ip netns add red 
ip netns add blue 

2. Bring it up 

ip link set dev v-net-0 up

3. Create a veth interface red

ip link add veth-red type veth peer name veth-red-br

4. Create a veth interface blue 

ip link add veth-blue type veth peer name veth-blue-br

5. Attach interface to namespaces 

ip link set veth-red netns red 
ip link set veth-red-br master v-net-0 

ip link set veth-blue netns blue
ip link set veth-blue-br master v-net-0 

6. Set IP addresses

ip -n red addr add 192.168.15.1/24 dev veth-red 
ip -n blue addr add 192.168.15.2/24 dev veth-blue 
ip addr add 192.168.15.5/24 dev v-net-0

7. Turn devices up 

ip -n red link set veth-red up 
ip -n blue link set veth-blue up 
ip link set veth-red-br up
ip link set veth-blue-br up

8. Add default via

sudo ip -n red route add default via 192.168.15.5
sudo ip -n blue route add default via 192.168.15.5

9. Forwading & Ip table

echo 1 | sudo tee /proc/sys/net/ipv4/ip_forward
sudo iptables -t nat -A POSTROUTING -s 192.168.15.0/24 -j MASQUERADE

. Test connectivity

- From red to blue
ip netns exec red ping 192.168.15.2

- From blue to red
ip netns exec blue ping 192.168.15.1

- To the bridge 

ip netns exec red ping 192.168.15.5
ip netns exec blue ping 192.168.15.5

#### CNI (Container network interface)

- Verify which CNI is using kubernetes

ls /etc/cni/net.d/

- Delete CNI, for example flannel 

kubectl delete daemonset -n kube-flannel kube-flannel-ds
kubectl delete cm kube-flannel-cfg -n kube-flannel
rm /etc/cni/net.d/10-flannel.conflist

- Install Calico 

Calico is a Container Network Interface (CNI) that provides support for Kubernetes NetworkPolicy enforcement.

1. Install calico CRDs:
kubectl create -f https://raw.githubusercontent.com/projectcalico/calico/v3.31.0/manifests/operator-crds.yaml
2. Install calico operator:
kubectl create -f https://raw.githubusercontent.com/projectcalico/calico/v3.31.0/manifests/tigera-operator.yaml
3. Download the custom resource definition yaml:
curl https://raw.githubusercontent.com/projectcalico/calico/v3.31.0/manifests/custom-resources.yaml -O
4. Edit the file to update the CIDR field to 172.17.0.0/16 for pod communication to work successfully on the cluster.
5. Apply changes
kubectl apply -f custom-resources.yaml
6. Wait until calico pods are running: 
watch kubectl get pods -A

#### Concepts of networking in kubernetes

- Check IP range of pods

cat /etc/kubernetes/manifests/kube-controller-manager.yaml   | grep cluster-cidr

- Check IP range of services

tes/manifests/kube-apiserver.yaml   | grep cluster-ip-range

- Check the type 

kubectl logs kube-proxy-dzwzz -n kube-system | grep -I iptables

- Search the configuration file in deployment of coredns 

kubectl -n kube-system describe deployments.apps coredns | grep -A2 Args | grep Corefile

- Also there's a CM which contains DNS information about cluster

kubectl describe cm coredns -n kube-system


#### Ingress 

kubectl get ingress

kubectl get deploy ingress-nginx-controller -n ingress-nginx -o yaml | grep default