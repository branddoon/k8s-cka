#### Automate imperactive using config view

1. 
- kubectl config view -o jsonpath='{.current-context}' | sudo tee /opt/course/1/current-context
- kubectl config get current-context

2. 
- kubectl config view -o jsonpath='{.contexts[*].name}' | sudo tee /opt/course/1/contexts
- kubectl config get-contexts -o name

3. 
- kubectl config view --raw -o jsonpath='{.users[?(@.name=="kubernetes-admin")].user.client-certificate-data}' | base64 --decode | sudo tee /opt/course/1/cert