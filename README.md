<div align="center">

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/kubernetes.svg" alt="Kubernetes logo" width="140" height="140">

# Homelab Kubernetes Cluster

_Three tiny ThinkCentres, one Git repository, and a bit too much YAML_ <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f916/512.gif" alt="🤖" width="18" height="18">

[![Talos version](https://kromgo.marcolongo.dev/badges/talos_version)](https://www.talos.dev/) [![Kubernetes version](https://kromgo.marcolongo.dev/badges/kubernetes_version)](https://kubernetes.io/) [![Flux version](https://kromgo.marcolongo.dev/badges/flux_version)](https://fluxcd.io/) [![Cilium version](https://kromgo.marcolongo.dev/badges/cilium_version)](https://cilium.io/)

[![Cluster age](https://kromgo.marcolongo.dev/badges/cluster_age)](https://github.com/home-operations/kromgo) [![Ready nodes](https://kromgo.marcolongo.dev/badges/cluster_nodes)](https://github.com/home-operations/kromgo) [![Running pods](https://kromgo.marcolongo.dev/badges/cluster_pods)](https://github.com/home-operations/kromgo) [![CPU use](https://kromgo.marcolongo.dev/badges/cluster_cpu)](https://github.com/home-operations/kromgo) [![Memory use](https://kromgo.marcolongo.dev/badges/cluster_memory)](https://github.com/home-operations/kromgo) [![Ceph storage use](https://kromgo.marcolongo.dev/badges/cluster_storage)](https://github.com/home-operations/kromgo) [![Internet uptime, last 30 days](https://kromgo.marcolongo.dev/badges/internet_uptime)](https://github.com/home-operations/kromgo)

[![CI](https://img.shields.io/github/actions/workflow/status/marcolongol/homelab-cluster/ci.yaml?label=CI&event=pull_request&style=flat-square)](https://github.com/marcolongol/homelab-cluster/actions/workflows/ci.yaml) [![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen?logo=renovatebot&style=flat-square)](https://github.com/marcolongol/homelab-cluster/issues/419) [![Last commit](https://img.shields.io/github/last-commit/marcolongol/homelab-cluster?style=flat-square)](https://github.com/marcolongol/homelab-cluster/commits/main) [![License](https://img.shields.io/github/license/marcolongol/homelab-cluster?style=flat-square)](LICENSE)

<sub>The first two rows are live from the cluster, served by <a href="https://github.com/home-operations/kromgo">Kromgo</a>.</sub>

</div>

---

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f4a1/512.gif" alt="💡" width="22" height="22"> Overview

This repository is my home cluster. [Talos Linux](https://www.talos.dev/) runs Kubernetes on bare metal, [Flux](https://fluxcd.io/) applies whatever is merged here, and [Renovate](https://www.mend.io/renovate) keeps it up to date. Secrets are encrypted with [SOPS](https://github.com/getsops/sops) or stay in 1Password.

```mermaid
flowchart LR
    renovate([Renovate]) -->|pull requests| git[(This repository)]
    me([Me]) -->|git push| git
    git -->|watched by| flux[Flux]
    flux --> infra[cluster-infra]
    infra -->|then| apps[cluster-apps]
```

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/2699_fe0f/512.gif" alt="⚙️" width="22" height="22"> Hardware

| Node         | Machine                | CPU                | Memory | System disk | Data disk            |
| ------------ | ---------------------- | ------------------ | ------ | ----------- | -------------------- |
| `thinkctr01` | ThinkCentre M715q Tiny | Ryzen 5 PRO 2400GE | 32 GB  | 128 GB SSD  | 1 TB Samsung 990 PRO |
| `thinkctr02` | ThinkCentre M715q Tiny | Ryzen 5 PRO 2400GE | 32 GB  | 128 GB SSD  | 1 TB Samsung 990 PRO |
| `thinkctr03` | ThinkCentre M715q Tiny | Ryzen 5 PRO 2400GE | 32 GB  | 128 GB SSD  | 1 TB Samsung 990 PRO |

All three are control-plane nodes and also run workloads. The NVMe drives hold Ceph, Postgres and Talos data. OPNsense handles routing, and a NAS holds photos, documents and backups.

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f680/512.gif" alt="🚀" width="22" height="22"> Apps

|                                                                                                                         | App                                                               | What it does                                        |
| :---------------------------------------------------------------------------------------------------------------------: | ----------------------------------------------------------------- | --------------------------------------------------- |
|    <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/immich.svg" width="24" height="24" alt="">     | [Immich](https://immich.app/)                                     | Photos and videos, with GPU-accelerated transcoding |
| <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/paperless-ngx.svg" width="24" height="24" alt=""> | [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)   | Document archive                                    |
|     <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/gitea.svg" width="24" height="24" alt="">     | [Gitea](https://about.gitea.com/)                                 | Git hosting, with an Actions runner                 |
|                <img src="https://cdn.simpleicons.org/vaultwarden/175DDC" width="24" height="24" alt="">                 | [Vaultwarden](https://github.com/dani-garcia/vaultwarden)         | Password manager                                    |
| <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/actual-budget.svg" width="24" height="24" alt=""> | [Actual Budget](https://actualbudget.org/)                        | Personal finance                                    |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/syncthing.svg" width="24" height="24" alt="">   | [Syncthing](https://syncthing.net/)                               | File sync between machines                          |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/roundcube.svg" width="24" height="24" alt="">   | [Roundcube](https://roundcube.net/)                               | Webmail for a self-hosted docker-mailserver         |
|                  <img src="https://cdn.simpleicons.org/sonatype/00A3B4" width="24" height="24" alt="">                  | [Nexus](https://www.sonatype.com/products/nexus-repository)       | Package and container registry                      |
|  <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/orcaslicer.png" width="24" height="24" alt="">   | [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer)            | 3D printing slicer, in the browser                  |
|    <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/freecad.svg" width="24" height="24" alt="">    | [FreeCAD](https://www.freecad.org/)                               | CAD modeling, in the browser                        |
| <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/stirling-pdf.svg" width="24" height="24" alt="">  | [Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF)    | PDF editor, in the browser                          |
|     <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/webex.svg" width="24" height="24" alt="">     | [marcolongol-bot](https://github.com/marcolongol/marcolongol-bot) | Webex bot that posts Jira sprint burndowns          |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/homepage.png" width="24" height="24" alt="">    | [Homepage](https://gethomepage.dev/)                              | Dashboard for all of the above                      |

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f331/512.gif" alt="🌱" width="22" height="22"> Platform

|                                                                                                                        | App                                                              | What it does                                                                                     |
| :--------------------------------------------------------------------------------------------------------------------: | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
|    <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/talos.svg" width="24" height="24" alt="">     | [Talos Linux](https://www.talos.dev/)                            | Immutable, API-managed Kubernetes OS                                                             |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/flux-cd.svg" width="24" height="24" alt="">    | [Flux](https://fluxcd.io/)                                       | Applies this repository to the cluster                                                           |
|    <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/cilium.svg" width="24" height="24" alt="">    | [Cilium](https://cilium.io/)                                     | eBPF networking, load balancing over BGP, and Hubble traffic maps                                |
|                    <img src="https://cdn.simpleicons.org/envoyproxy" width="24" height="24" alt="">                    | [Envoy Gateway](https://gateway.envoyproxy.io/)                  | Internal and external gateways (Gateway API)                                                     |
|  <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/cloudflare.svg" width="24" height="24" alt="">  | [Cloudflare Tunnel](https://www.cloudflare.com/products/tunnel/) | Public web access without open web ports                                                         |
| <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/cert-manager.svg" width="24" height="24" alt=""> | [cert-manager](https://cert-manager.io/)                         | TLS certificates                                                                                 |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/authelia.svg" width="24" height="24" alt="">   | [Authelia](https://www.authelia.com/)                            | Single sign-on and two-factor login                                                              |
|  <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/1password.svg" width="24" height="24" alt="">   | [External Secrets](https://external-secrets.io/)                 | Secrets from 1Password, and passwords generated in the cluster                                   |
|     <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/rook.svg" width="24" height="24" alt="">     | [Rook Ceph](https://rook.io/)                                    | Replicated block, file and S3 storage                                                            |
|  <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/postgresql.svg" width="24" height="24" alt="">  | [CloudNativePG](https://cloudnative-pg.io/)                      | Highly available PostgreSQL, on node-local [miroir](https://miroir.home-operations.com/) volumes |
|  <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/prometheus.svg" width="24" height="24" alt="">  | [Prometheus](https://prometheus.io/)                             | Metrics and alerts                                                                               |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/grafana.svg" width="24" height="24" alt="">    | [Grafana](https://grafana.com/)                                  | Dashboards                                                                                       |
| <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/victorialogs.svg" width="24" height="24" alt=""> | [VictoriaLogs](https://docs.victoriametrics.com/victorialogs/)   | Logs                                                                                             |
|    <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/gatus.svg" width="24" height="24" alt="">     | [Gatus](https://gatus.io/)                                       | Status page                                                                                      |
|                 <img src="https://cdn.simpleicons.org/speedtest/00B2FF" width="24" height="24" alt="">                 | [Speedtest Tracker](https://docs.speedtest-tracker.dev/)         | Internet speed history                                                                           |
|   <img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/renovate.svg" width="24" height="24" alt="">   | [Renovate](https://www.mend.io/renovate)                         | Dependency updates                                                                               |

<details>
<summary><b>Everything else</b></summary>
<br>

- **Networking:** [external-dns](https://github.com/kubernetes-sigs/external-dns) for public DNS, [k8s-gateway](https://codeberg.org/k8s-gateway) for home DNS, CoreDNS
- **Storage:** [VolSync](https://volsync.readthedocs.io/) for backups, [csi-driver-nfs](https://github.com/kubernetes-csi/csi-driver-nfs), snapshot-controller, [VersityGW](https://github.com/versity/versitygw) for S3 on a volume
- **System:** [Spegel](https://github.com/spegel-org/spegel) for sharing images between nodes, [Reloader](https://github.com/stakater/Reloader), metrics-server, node-feature-discovery
- **Tools:** [mise](https://mise.jdx.dev/) for tool versions and tasks (`mise tasks` lists them)

</details>

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f30e/512.gif" alt="🌎" width="22" height="22"> Networking

```mermaid
flowchart LR
    internet([Internet]) --> cf[Cloudflare Tunnel] --> ext[envoy-external]
    home([Home network]) --> int[envoy-internal]
    home --> ext
    ext --> auth{{Authelia}}
    int --> auth
    auth --> apps[Apps]
```

Each app attaches to one of two gateways. Apps on `envoy-external` get a public Cloudflare DNS record from external-dns and are reached through the tunnel, so web traffic needs no open ports. Apps on `envoy-internal` only resolve at home, where the router forwards the domain to k8s-gateway. Authelia sits in front of the apps that need it; some handle their own login.

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f6df/512.gif" alt="🛟" width="22" height="22"> Backups

```mermaid
flowchart LR
    pg[(Postgres)] -->|Barman Cloud| s3[VersityGW]
    s3 --> pvc[(App volumes)]
    pvc -->|VolSync, hourly| nas[(NAS)]
```

App volumes are backed up every hour, keeping 24 hourly, 7 daily, 4 weekly and 6 monthly copies. When the cluster is rebuilt, those volumes are restored from their latest backup.

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f4da/512.gif" alt="📚" width="22" height="22"> Repository

```text
📁 bootstrap        # first install (Helmfile)
📁 kubernetes
├── 📁 apps         # applications
├── 📁 components   # shared Kustomize components
├── 📁 flux         # Flux entry point
└── 📁 infra        # networking, storage, monitoring, secrets
📁 talos            # node configuration (topf)
```

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f6e0_fe0f/512.gif" alt="🛠️" width="22" height="22"> Running it

<details>
<summary><b>Build it from scratch</b></summary>

**You need:**

- 3 bare-metal nodes or VMs (minimum 4 cores and 16GB RAM each), with a system disk and a 1TB NVMe drive for Ceph, Postgres and Talos data
- A Cloudflare account with a domain
- Basic knowledge of Kubernetes, Git, and YAML

**Then:**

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

</details>

<details>
<summary><b>Everyday commands</b></summary>

**Cluster Management**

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

**Talos Operations**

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

**Backups**

```bash
# Back up an app now (VolSync also does this every hour)
mise run //kubernetes:volsync-snapshot paperless

# Check a restore without stopping the app, then restore the previous snapshot
mise run //kubernetes:volsync-restore paperless 1 --dry-run
mise run //kubernetes:volsync-restore paperless 1
```

</details>

<details>
<summary><b>Secrets</b></summary>

Any secret stored in Git is encrypted with SOPS (age and PGP) first. The private age key is stored locally at `./age.key` and never committed.

- **Cluster secrets**: `kubernetes/components/sops/cluster-secrets.sops.yaml`
- **External secrets**: Synced from 1Password via External Secrets Operator
- **Encryption**: Kubernetes secrets keep their metadata visible, and only `data` and `stringData` are encrypted. `talos/secrets.sops.yaml` is fully encrypted

</details>

<details>
<summary><b>Automation</b></summary>

**Flux** applies `cluster-infra` first, then `cluster-apps`. Each HelmRelease defines its own chart source.

Renovate automatically creates pull requests for:

- Container image updates (Docker, Helm charts)
- Kubernetes manifests
- GitHub Actions
- Tool versions

Patch and minor updates merge automatically after a 3-day hold. Majors, critical infrastructure and apps that keep data wait for manual review.

**GitHub Actions**

- **Renovate**: Runs hourly to check for dependency updates
- **CI**: Renders and diffs Flux changes with flate, and lints workflows with zizmor
- **Claude**: Reviews pull requests
- **Label Sync**: Manages repository labels

</details>

## <img src="https://fonts.gstatic.com/s/e/notoemoji/latest/1f64f/512.gif" alt="🙏" width="22" height="22"> Thanks

This started from [onedr0p/cluster-template](https://github.com/onedr0p/cluster-template). Thanks to the [Home Operations](https://discord.gg/home-operations) community for the ideas and the tools, Kromgo included.

Licensed under [MIT](LICENSE). Take whatever is useful.
