# How to Set Up a Kubernetes Cluster with kubeadm

## 1. Prerequisites

### Disable swap memory

```bash
sudo swapoff -a
```

Verify `/etc/fstab`, then confirm swap is off:

```bash
swapon --show
free -h
```

### Enable IPv4 packet forwarding

```bash
cat <<EOF | sudo tee /etc/sysctl.d/k8s.conf
net.ipv4.ip_forward = 1
EOF
```

## 2. Install containerd + runc

## 3. Install kubeadm, kubelet and kubectl

## 4. Run `kubeadm init` (control plane only)

```bash
sudo kubeadm init --pod-network-cidr=10.244.0.0/16
```

> **Note:** If `kubeadm init` fails, reset the configuration:
>
> ```bash
> sudo kubeadm reset -f
> rm -rf ~/.kube
> sudo systemctl restart containerd
> sudo systemctl restart kubelet
> ```
