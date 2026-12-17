# Talos 1.14 has no KubeletConfig equivalent for extraMounts, and rejects .machine.kubelet next to KubeletConfig.
# openebs-hostpath (CNPG) needs /var/openebs/local inside the kubelet, so the kubelet stays in the deprecated
# v1alpha1 form until those volumes move to a UserVolumeConfig under /var/mnt.
apiVersion: v1alpha1
kind: KubeletConfig
$patch: delete
---
apiVersion: v1alpha1
kind: KubeNodeConfig
nodeIP:
  validSubnets:
    - 10.0.10.0/23
---
machine:
  kubelet:
    image: ghcr.io/siderolabs/kubelet:{{ .KubernetesVersion }}
    defaultRuntimeSeccompProfileEnabled: true
    disableManifestsDirectory: true
    extraConfig:
      serializeImagePulls: false
    extraMounts:
      - destination: /var/mnt
        type: bind
        source: /var/mnt
        options: [bind, rshared, rw]
      - destination: /var/openebs/local
        type: bind
        source: /var/openebs/local
        options: [bind, rshared, rw]
