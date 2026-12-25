# 🏠 Homelab Kubernetes Cluster

[![CI](https://img.shields.io/github/actions/workflow/status/marcolongol/homelab-cluster/ci.yaml?branch=main&label=CI&style=flat-square)](https://github.com/marcolongol/homelab-cluster/actions/workflows/ci.yaml?query=branch%3Amain)
[![License](https://img.shields.io/github/license/marcolongol/homelab-cluster?style=flat-square)](LICENSE)
[![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot&style=flat-square)](https://github.com/marcolongol/homelab-cluster/issues/419)

Welcome to my personal homelab Kubernetes cluster repository! This is a production-grade, GitOps-driven Kubernetes setup running on bare-metal with Talos Linux, managing my self-hosted applications and infrastructure.

## 📋 Overview

This repository contains the complete infrastructure-as-code for my homelab Kubernetes cluster. Everything is managed declaratively through Git, automatically synchronized via Flux CD, with secrets encrypted using SOPS.

**Cluster Details:**

- **Nodes**: 3 control plane nodes (all capable of running workloads)
- **OS**: Talos Linux (Talos and Kubernetes versions are in [`talos/topf.yaml`](talos/topf.yaml))
- **CNI**: Cilium (eBPF-based networking)

## ✨ Features

- **GitOps Workflow**: Flux CD automatically syncs cluster state from this Git repository
- **Encrypted Secrets**: All secrets encrypted with SOPS (age and PGP)
- **Immutable OS**: Talos Linux provides a secure, minimal attack surface
- **High Availability**: 3-node control plane with virtual IP for API endpoint
- **Automated Updates**: Renovate bot keeps dependencies up-to-date
- **Split DNS**: Internal and external DNS with k8s-gateway and external-dns
- **Secure Remote Access**: Cloudflare Tunnel for safe external access
- **Comprehensive Monitoring**: Prometheus and Grafana for observability
- **Distributed Storage**: Rook Ceph with three copies of every volume

## 🗂️ Repository Structure

```
.
├── kubernetes/
│   ├── flux/              # Flux GitOps configuration
│   │   └── cluster/       # Main Kustomizations (infra, apps)
│   ├── infra/             # Infrastructure components
│   │   ├── cert-manager/  # TLS certificate management
│   │   ├── external-secrets/ # 1Password integration
│   │   ├── flux-system/   # Flux operator and instance
│   │   ├── kube-system/   # Core system services (Cilium, CoreDNS, etc.)
│   │   ├── network/       # Envoy Gateway, DNS, Cloudflare Tunnel
│   │   ├── rook-ceph/     # Ceph operator, CSI drivers, cluster
│   │   ├── storage/       # miroir, NFS drivers, Volsync
│   │   └── observability/ # Prometheus, Grafana monitoring
│   ├── apps/              # User applications
│   │   ├── cloudnative-pg/ # PostgreSQL operator and clusters
│   │   ├── default/       # Main apps (Immich, Paperless, Gitea, etc.)
│   │   ├── gitea-runner/  # Gitea Actions runner
│   │   └── security/      # Authelia, Vaultwarden
│   └── components/        # Reusable Kustomize components
├── talos/                 # Talos Linux configuration
│   ├── all/               # Patches for every node (topf)
│   ├── control-plane/     # Control-plane patches (topf)
│   └── topf.yaml          # Node definitions (topf)
└── bootstrap/             # Initial cluster bootstrap (Helmfile)
```

## 🛠️ Tech Stack

### Core Infrastructure

- **[Talos Linux](https://www.talos.dev/)** - Immutable Kubernetes OS
- **[Flux](https://fluxcd.io/)** - GitOps continuous delivery
- **[Cilium](https://cilium.io/)** - eBPF-based networking and security
- **[cert-manager](https://cert-manager.io/)** - Automated TLS certificates
- **[SOPS](https://github.com/getsops/sops)** - Encrypted secrets management

### Storage

- **[Rook Ceph](https://rook.io/)** - Replicated block, shared filesystem and S3 storage
- **[miroir](https://miroir.home-operations.com/)** - Node-local volumes for Postgres
- **[csi-driver-nfs](https://github.com/kubernetes-csi/csi-driver-nfs)** - NFS persistent volumes
- **[Volsync](https://volsync.readthedocs.io/)** - PVC backup and replication

### Networking & Access

- **[Envoy Gateway](https://gateway.envoyproxy.io/)** - Internal and external gateways (Gateway API)
- **[k8s-gateway](https://codeberg.org/k8s-gateway)** - Internal DNS for services
- **[external-dns](https://github.com/kubernetes-sigs/external-dns)** - Cloudflare DNS automation
- **[Cloudflare Tunnel](https://www.cloudflare.com/products/tunnel/)** - Secure external access

### Security

- **[Authelia](https://www.authelia.com/)** - Authentication and authorization
- **[External Secrets](https://external-secrets.io/)** - 1Password integration
- **age and PGP** - SOPS encryption backends

### Monitoring

- **[Prometheus](https://prometheus.io/)** - Metrics collection
- **[Grafana](https://grafana.com/)** - Visualization dashboards
- **[Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/)** - Alert routing

### Development Tools

- **[mise](https://mise.jdx.dev/)** - Tool versions and tasks (`mise tasks` lists them)
- **[Renovate](https://www.mend.io/renovate)** - Dependency automation

## 📦 Deployed Applications

- **[Paperless-NGX](https://github.com/paperless-ngx/paperless-ngx)** - Document management system
- **[Immich](https://immich.app/)** - Photo and video management
- **[Gitea](https://about.gitea.com/)** - Git hosting, with an Actions runner
- **[Vaultwarden](https://github.com/dani-garcia/vaultwarden)** - Password manager
- **[Homepage](https://gethomepage.dev/)** - Application dashboard
- **[Nexus3](https://www.sonatype.com/products/nexus-repository)** - Repository manager
- **[Actual Budget](https://actualbudget.org/)** - Personal finance tracking
- **[OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer)** - 3D printing slicer
- **[FreeCAD](https://www.freecad.org/)** - CAD modeling application
- **[Syncthing](https://syncthing.net/)** - File sync between machines
- **[Authelia](https://www.authelia.com/)** - SSO authentication server
- **[CloudNative-PG](https://cloudnative-pg.io/)** - PostgreSQL operator for databases

## 🚀 Getting Started

### Prerequisites

- 3 bare-metal nodes or VMs (minimum 4 cores and 16GB RAM each), with a system disk and a 1TB NVMe drive for Ceph, Postgres and Talos data
- A Cloudflare account with a domain
- Basic knowledge of Kubernetes, Git, and YAML

### Setup

1. **Install tools and Git hooks** using mise:

    ```bash
    mise trust
    mise install
    ```

2. **Define the nodes** in `talos/topf.yaml` and their patches in `talos/all/` and `talos/control-plane/`. The disks in `00-install.yaml` and `12-volumes.yaml` are specific to this hardware

3. **Bootstrap Talos and Kubernetes** (generates `talos/secrets.sops.yaml` if missing):

    ```bash
    mise run //bootstrap:talos
    mise run //bootstrap:apps
    ```

4. **Watch your cluster come online**:
    ```bash
    kubectl get pods --all-namespaces --watch
    ```

## 🔧 Common Operations

### Cluster Management

```bash
# Force Flux to sync from Git
mise run //kubernetes:reconcile

# Check Flux status
flux check
flux get ks -A
flux get hr -A

# Check Cilium status
cilium status
```

### Talos Operations

```bash
# Show pending config changes for all nodes
mise run //talos:diff

# Apply configuration to a node
mise run //talos:apply-node thinkctr01

# Save an etcd snapshot before an upgrade
mise run //talos:etcd-snapshot

# Upgrade Talos on a node (version from talos/topf.yaml)
mise run //talos:upgrade-node thinkctr01

# Upgrade Kubernetes (version from talos/topf.yaml)
mise run //talos:upgrade-k8s

# Reset cluster (use with caution!)
mise run //talos:reset
```

### Backups

```bash
# Back up an app now (VolSync also does this every hour)
mise run //kubernetes:volsync-snapshot paperless

# Check a restore without stopping the app, then restore the previous snapshot
mise run //kubernetes:volsync-restore paperless 1 --dry-run
mise run //kubernetes:volsync-restore paperless 1
```

## 🔐 Secrets Management

All secrets are encrypted using SOPS (age and PGP) before being committed to Git. The private age key is stored locally at `./age.key` and never committed.

- **Cluster secrets**: `kubernetes/components/sops/cluster-secrets.sops.yaml`
- **External secrets**: Synced from 1Password via External Secrets Operator
- **Encryption**: Kubernetes secrets keep their metadata visible, and only `data` and `stringData` are encrypted. `talos/secrets.sops.yaml` is fully encrypted

## 🤖 Automation

### GitOps with Flux

Flux continuously monitors this Git repository and automatically applies changes to the cluster. The reconciliation hierarchy:

1. **cluster-infra** - Infrastructure components
2. **cluster-apps** - Applications (depends on infra)

Each HelmRelease defines its own chart source inline.

### Dependency Updates with Renovate

Renovate automatically creates pull requests for:

- Container image updates (Docker, Helm charts)
- Kubernetes manifests
- GitHub Actions
- Tool versions

Patch and minor updates merge automatically after a 3-day hold. Majors, critical infrastructure and apps that keep data wait for manual review.

### GitHub Actions

- **Renovate**: Runs hourly to check for dependency updates
- **CI**: Renders and diffs Flux changes with flate, and lints workflows with zizmor
- **Claude**: Reviews pull requests
- **Label Sync**: Manages repository labels

## 📊 Monitoring

Access Grafana dashboards for:

- Cluster health and resource usage
- Cilium network metrics
- Ceph and miroir storage
- Application-specific metrics
- Prometheus alerts

## 🌐 DNS Configuration

### Internal DNS (Home Network)

Configure your home DNS server to forward queries for your domain to the k8s-gateway IP. This enables accessing services via friendly DNS names on your local network.

### External DNS (Internet)

external-dns automatically creates Cloudflare DNS records for HTTPRoutes attached to the `envoy-external` gateway. Cloudflare Tunnel provides secure access without exposing ports.

## 🙏 Acknowledgments

This repository is based on the excellent [onedr0p/cluster-template](https://github.com/onedr0p/cluster-template). Huge thanks to the Home Operations community for their guidance and inspiration!

## 📄 License

[MIT](LICENSE). Feel free to learn from it and adapt it to your own needs!

---

**Built with** ❤️ **using GitOps principles**
