# Title
Kubernetes Node Pressure (CPU/Memory/Disk)

## Applies To
Kubernetes clusters with high workload density or noisy neighbors.

## Symptoms
- Pods evicted with memory/disk pressure reasons.
- Node conditions show `MemoryPressure` or `DiskPressure`.
- Increased pod churn and degraded SLOs.

## Quick Triage
```bash
kubectl describe node <node>
kubectl top nodes
kubectl get events -A --sort-by=.metadata.creationTimestamp | tail -50
```

## Diagnosis Steps
1. Identify pressure type from node conditions.
2. Determine top resource consumers on affected node.
3. Check daemonset overhead and pod request saturation.
4. Validate eviction thresholds and kubelet config.

## Root Cause Patterns
- Overcommitted node capacity.
- Unbounded logs/local storage growth.
- Workload request underestimation causing contention.

## Fix / Recovery
- Evict or reschedule non-critical workloads.
- Add node capacity or rebalance workloads.
- Adjust requests/limits and cleanup local storage.

## Verification
```bash
kubectl describe node <node>
kubectl get pods -A -o wide | rg <node> || true
```
Node pressure conditions should clear and evictions should stop.

## Prevention / Hardening
- Capacity planning with headroom targets.
- Resource governance policies per namespace.
- Alerts on node pressure and eviction rates.

## References
- Kubernetes node-pressure eviction docs
