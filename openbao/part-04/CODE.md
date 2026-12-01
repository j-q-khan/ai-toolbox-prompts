# Full code: OpenBao Kubernetes Tutorial: Kubernetes Auth and Secrets for Your Pods

The files from this video, written from OpenBao's official docs and the OpenBao Helm chart (checked 2026-12-01), for a throwaway kind test cluster with made-up values only. Not run for the video.

### 1. values-dev.yaml
```
# OpenBao Helm chart 0.30.8 (OpenBao 2.7.3). Test cluster only.
# Dev mode: unsealed, in memory, TLS off, root token "root". Never for real data.
# The injector is off: the chart's default injector image is HashiCorp's vault-k8s.
server:
  dev:
    enabled: true
injector:
  enabled: false
csi:
  enabled: true
```

### 2. namespace-and-serviceaccount.yaml
```
# A namespace and a service account of the app's own. Never the default service account.
apiVersion: v1
kind: Namespace
metadata:
  name: demo
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: myapp
  namespace: demo
```

### 3. myapp-policy.hcl
```
path "secret/data/myapp/*" {
  capabilities = ["read"]
}

# View-only access to one app's secrets in the KV version 2 store at secret/.
# KV version 2 needs data/ in the path: secret/data/myapp/..., not secret/myapp/...
```

### 4. secretproviderclass.yaml
```
# Fetches one key, password, from secret/myapp/config and mounts it as the file "password".
# OpenBao's examples use secrets-store.csi.x-k8s.io/v1alpha1; the driver's own docs use v1.
# The OpenBao address normally comes from the Helm chart. If the provider can't find OpenBao,
# add under parameters, for this dev test only: baoAddress: "http://openbao.default.svc:8200"
apiVersion: secrets-store.csi.x-k8s.io/v1
kind: SecretProviderClass
metadata:
  name: myapp-secrets
  namespace: demo
spec:
  provider: openbao
  parameters:
    roleName: "myapp"
    objects: |
      - objectName: "password"
        secretPath: "secret/data/myapp/config"
        secretKey: "password"
```

### 5. pod.yaml
```
# A stand-in app that sleeps, so you can look at the mounted file. Runs as the myapp service account.
apiVersion: v1
kind: Pod
metadata:
  name: myapp
  namespace: demo
spec:
  serviceAccountName: myapp
  containers:
    - name: app
      image: busybox:1.37
      command: ["sleep", "3600"]
      volumeMounts:
        - name: secrets
          mountPath: /mnt/secrets-store
          readOnly: true
  volumes:
    - name: secrets
      csi:
        driver: secrets-store.csi.k8s.io
        readOnly: true
        volumeAttributes:
          secretProviderClass: myapp-secrets
```

### 6. setup.sh
```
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
```

### 7. k8s-secrets-checklist.md
```
# OpenBao on Kubernetes: checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.

## The words
- [ ] kind: a whole Kubernetes cluster inside Docker, for testing.
- [ ] Secrets Store driver: a Kubernetes add-on that mounts secrets into pods as files, through CSI (Container Storage Interface) volumes.
- [ ] Service account token: a signed note from Kubernetes saying which account and namespace a pod runs as.
- [ ] Kubernetes auth: OpenBao checks that token with Kubernetes (TokenReview) and hands back a short-lived OpenBao token.
- [ ] Policy: which paths a token may touch. Role: which service account, in which namespace, gets which policy.
- [ ] SecretProviderClass: a small Kubernetes file that says what to fetch and which file to put it in.

## 1. The test cluster
- [ ] kind create cluster, then kubectl get nodes shows Ready.
- [ ] Install the Secrets Store CSI Driver first, into kube-system: "A common mistake is to not install the CSI Secret Store Driver before using the OpenBao CSI Provider."
- [ ] OpenBao Helm chart 0.30.8 (OpenBao 2.7.3, released 2026-11-19), with --version in the command. The docs' install example still shows 0.4.0.
- [ ] values-dev.yaml: dev mode on, injector off, csi on. Dev mode is for testing only.

## 2. Kubernetes auth
- [ ] kubectl exec openbao-0 -- bao auth enable kubernetes
- [ ] The config command inside sh -c with single quotes, so the pod fills in the host variables.
- [ ] No reviewer token or certificate when OpenBao runs in the cluster: it uses its own service account files.
- [ ] The chart's authDelegator setting is on by default, so OpenBao may make the TokenReview check.

## 3. Policy and role
- [ ] A namespace and a service account of the app's own. Never the default service account.
- [ ] Policy path with data/: secret/data/myapp/*, view-only.
- [ ] Role bound to one service account name and one namespace. Never * in either.
- [ ] A short ttl (this video: 1h).

## 4. The pod
- [ ] SecretProviderClass: provider openbao, roleName, then objectName, secretPath (with data/) and secretKey.
- [ ] Pod: serviceAccountName, a CSI volume with driver secrets-store.csi.k8s.io, mounted view-only.
- [ ] ContainerCreating for a moment is normal: pods wait until the secret is in the volume.
- [ ] Stuck? kubectl describe pod -n demo myapp. Usual causes: driver missing, no data/ in the path, service account doesn't match the role.
- [ ] Syncing to a Kubernetes Secret (secretObjects) makes a copy in the cluster's own store. Only when you need environment variables.

## 5. The other routes (as the pages showed them on 2026-12-01)
- [ ] Agent injector: on by default in the chart, and its default image is hashicorp/vault-k8s 1.7.6; OpenBao's own injector (openbao-k8s) has no release, and its pages are not published (404).
- [ ] openbao-secrets-operator: archived; its README points to External Secrets Operator, which uses its HashiCorp Vault provider and was tested by ESO with ESO v0.16.1 and OpenBao v2.2.0.

## 6. Before anything real
- [ ] Dev mode: everything in memory, no TLS, root token "root".
- [ ] For real use: the chart's standalone mode, TLS, a real seal, and a root token nobody keeps using.
- [ ] Every install or upgrade with --dry-run first: helm upgrade openbao openbao/openbao --version 0.30.8 -f values-dev.yaml --dry-run
- [ ] Done testing? kind delete cluster

Sources: openbao.org/docs/platform/k8s ; openbao.org/docs/platform/k8s/helm ; openbao.org/docs/auth/kubernetes ; openbao.org/docs/api/auth/kubernetes ; openbao.org/docs/secrets/kv/kv-v2 ; openbao.org/docs/platform/k8s/csi ; openbao.org/docs/platform/k8s/csi/examples ; github.com/openbao/openbao-helm ; github.com/openbao/openbao-secrets-operator ; external-secrets.io/latest/provider/openbao ; secrets-store-csi-driver.sigs.k8s.io ; kind.sigs.k8s.io
```
