# Cloud Troubleshooting Runbooks

Production-focused troubleshooting runbooks and reproducible labs for Linux, Docker, Kubernetes, and cloud-centric operations.

## Mission
Help platform engineers move from symptom to verified resolution quickly using incident-first runbooks and hands-on failure labs.

## Incident-First Navigation
- I have **high CPU on Linux host**: [Linux High CPU](./runbooks/linux/high-cpu.md)
- I have **disk full / inode exhaustion**: [Linux Disk Full and Inodes](./runbooks/linux/disk-full-inodes.md)
- I have **OOM or memory pressure**: [Linux Memory Pressure / OOM](./runbooks/linux/memory-pressure-oom.md)
- I have **container crash loops**: [Docker Crash Loop](./runbooks/docker/container-crash-loop.md), [Kubernetes CrashLoopBackOff](./runbooks/kubernetes/crashloopbackoff.md)
- I have **image pull failures**: [Docker Image Pull Failures](./runbooks/docker/image-pull-failures.md), [Kubernetes ImagePullBackOff](./runbooks/kubernetes/imagepullbackoff.md)
- I have **service unreachable / ingress failure**: [Kubernetes Service and Ingress Connectivity](./runbooks/kubernetes/service-ingress-connectivity.md)
- I have **pod pending / scheduling issues**: [Kubernetes Pending Pods](./runbooks/kubernetes/pending-pods.md)
- I have **DNS/network problems**: [Linux DNS and Network Basics](./runbooks/linux/dns-network-basics.md), [Kubernetes DNS Failures](./runbooks/kubernetes/dns-failures.md)
- I suspect **cloud IAM or routing issue**: [Cloud IAM Identity Misconfiguration](./runbooks/cloud/iam-identity-misconfig.md), [Cloud Load Balancer Connectivity Path](./runbooks/cloud/load-balancer-connectivity-path.md)

## Domain Navigation
- Linux: [`runbooks/linux`](./runbooks/linux)
- Docker: [`runbooks/docker`](./runbooks/docker)
- Kubernetes: [`runbooks/kubernetes`](./runbooks/kubernetes)
- Cloud (provider-agnostic): [`runbooks/cloud`](./runbooks/cloud)
- Labs: [`labs`](./labs)

## Quickstart
1. Clone the repository.
2. Pick a symptom from Incident-First Navigation.
3. Follow `Quick Triage` then `Diagnosis Steps` in the runbook.
4. If you want to reproduce and practice, run the matching lab under `labs/`.

### Local Validation
```bash
python3 scripts/validate_runbooks.py
```

## Labs Included (v1)
- Kubernetes: CrashLoopBackOff (bad env var)
- Kubernetes: Pending pod (unschedulable)
- Docker: Crash loop (process exits 1)
- Docker: Volume permission denied
- Linux: Disk pressure simulation

## Contribution Model
- Use [TEMPLATE_RUNBOOK.md](./runbooks/TEMPLATE_RUNBOOK.md) for new runbooks.
- Use [TEMPLATE_LAB.md](./labs/TEMPLATE_LAB.md) for new labs.
- Follow [CONTRIBUTING.md](./CONTRIBUTING.md).

## Discussions
Enable GitHub Discussions for troubleshooting Q&A and runbook requests after repository creation.

## License
MIT. See [LICENSE](./LICENSE).
