apiVersion: v1alpha1
kind: KubeletConfig
image: ghcr.io/siderolabs/kubelet:{{ .KubernetesVersion }}
defaultRuntimeSeccompProfileEnabled: true
config:
  serializeImagePulls: false
---
apiVersion: v1alpha1
kind: KubeNodeConfig
nodeIP:
  validSubnets:
    - 10.0.10.0/23
