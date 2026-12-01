#!/usr/bin/env bash
# Builds the whole test on a throwaway kind cluster. Needs Docker, kind, Helm and kubectl.
# Run it from the folder that holds the five files above. Made-up values only. Not run for the video.
# When you're done: kind delete cluster
set -euo pipefail
trap 'echo "Stopped with an error. Check it with kubectl describe, then remove the test cluster: kind delete cluster" >&2' ERR

kind create cluster
kubectl get nodes

# 1. The Secrets Store CSI Driver first (the common mistake is skipping it).
helm repo add secrets-store-csi-driver https://kubernetes-sigs.github.io/secrets-store-csi-driver/charts
helm install csi-secrets-store secrets-store-csi-driver/secrets-store-csi-driver --namespace kube-system

# 2. OpenBao's Helm chart at a fixed version, with the three switches in values-dev.yaml.
helm repo add openbao https://openbao.github.io/openbao-helm
helm install openbao openbao/openbao --version 0.30.8 -f values-dev.yaml --wait --timeout 5m
kubectl wait --for=condition=Ready pod/openbao-0 --timeout=180s
kubectl get pods

# 3. One fake password in dev mode's KV version 2 store at secret/.
kubectl exec openbao-0 -- bao kv put secret/myapp/config password=EXAMPLE-not-a-real-password

# 4. Kubernetes auth. The single quotes make the OpenBao pod, not your computer, fill in the host variables.
kubectl exec openbao-0 -- bao auth enable kubernetes
kubectl exec openbao-0 -- sh -c 'bao write auth/kubernetes/config \
  kubernetes_host="https://$KUBERNETES_SERVICE_HOST:$KUBERNETES_SERVICE_PORT"'

# 5. The app's namespace and service account, the view-only policy and the role.
kubectl apply -f namespace-and-serviceaccount.yaml
cat myapp-policy.hcl | kubectl exec -i openbao-0 -- bao policy write myapp -
kubectl exec openbao-0 -- bao write auth/kubernetes/role/myapp \
  bound_service_account_names=myapp \
  bound_service_account_namespaces=demo \
  policies=myapp \
  ttl=1h

# 6. Mount the secret into the pod, then list the folder: you should see one file, password.
kubectl apply -f secretproviderclass.yaml -f pod.yaml
kubectl wait --for=condition=Ready pod/myapp -n demo --timeout=180s
kubectl exec -n demo myapp -- ls /mnt/secrets-store
