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
