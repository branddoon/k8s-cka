#### Pod security admission controller 

1. Create namespace 
kubectl create namespace psa-test

2. Set label restricted
kubectl label namespace psa-test \
  pod-security.kubernetes.io/enforce=restricted \
  pod-security.kubernetes.io/enforce-version=latest

3. Pods need to be set like pod-nginx-security.yml