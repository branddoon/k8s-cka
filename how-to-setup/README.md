1. Pre-requisites 

- Disable swap memory 
 
  swapoff -a 
  Verify /etc/fstab

  swapon --show
  free -h

- Enable IPv4 packet forwarding
  
  cat <<EOF | sudo tee /etc/sysctl.d/k8s.conf
    net.ipv4.ip_forward = 1
  EOF

2. Install containerd + runc


3. Install kubeadm & kubelet & kubectl 

4. kubeadm init (In case of control plane creation)

sudo kubeadm init --pod-network-cidr=10.244.0.0/16

Note: In case kubeadm falied, reset configuration

sudo kubeadm reset -f
rm -rf ~/.kube
sudo systemctl restart containerd
sudo systemctl restart kubelet