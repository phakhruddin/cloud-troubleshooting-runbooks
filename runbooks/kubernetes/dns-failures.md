# Title
Kubernetes DNS Failures

## Applies To
Cluster DNS resolution for pod-to-service and external lookups.

## Symptoms
- Pods cannot resolve service names.
- Intermittent name resolution failures.
- Upstream dependencies unreachable by hostname.

## Quick Triage
```bash
kubectl get pods -n kube-system -l k8s-app=kube-dns
kubectl logs -n kube-system deploy/coredns --tail=200 || true
kubectl run -it dns-test --rm --image=busybox:1.36 --restart=Never -- nslookup kubernetes.default
```

## Diagnosis Steps
1. Verify CoreDNS pods are healthy.
2. Check CoreDNS configmap for syntax and upstreams.
3. Test in-cluster service DNS and external resolution separately.
4. Inspect network policies affecting kube-dns traffic.

## Root Cause Patterns
- CoreDNS deployment/config issue.
- DNS egress blocked to upstream resolvers.
- Pod DNS policy misconfiguration.

## Fix / Recovery
- Restore valid CoreDNS config.
- Allow DNS traffic to kube-dns and upstream resolvers.
- Correct pod DNS policy and namespace overrides.

## Verification
```bash
kubectl run -it dns-test --rm --image=busybox:1.36 --restart=Never -- nslookup kubernetes.default
```
Service DNS and external lookups should succeed.

## Prevention / Hardening
- Monitor CoreDNS error/latency metrics.
- Validate DNS config changes through canary rollout.

## References
- CoreDNS documentation
