# Talos >= 1.14 rejects .machine.install next to UnattendedInstallConfig (where topf injects the installer
# image); branch on the node's running version until all nodes are on 1.14.
{{ if semverCompare ">= 1.14.0-0" .Node.RuntimeData.TalosVersion -}}
apiVersion: v1alpha1
kind: UnattendedInstallConfig
provisioning:
  diskSelector:
    match: disk.dev_path == "/dev/sda"
  wipe: false
{{ else -}}
machine:
  install:
    disk: /dev/sda
    wipe: false
{{ end -}}
