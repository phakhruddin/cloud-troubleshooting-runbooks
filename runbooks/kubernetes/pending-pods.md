# Title
Kubernetes Pending Pods (Scheduling Failures)

## Applies To
Kubernetes clusters with constrained nodes or strict scheduling rules.

## Symptoms
- Pod remains in `Pending` state.
- Events indicate insufficient resources or selector mismatch.

## Quick Triage
```bash
kubectl get pod <pod> -n <ns>
kubectl describe pod <pod> -n <ns>
kubectl get nodes --show-labels
kubectl top nodes || true
```

## Diagnosis Steps
1. Read scheduler events for exact failure reason.
2. Validate nodeSelector, affinity, and tolerations.
3. Compare resource requests against node allocatable.
4. Check taints and required tolerations.

## Root Cause Patterns
- Unsatisfiable nodeSelector/affinity.
- Requests exceed cluster capacity.
- Missing tolerations for tainted nodes.

## Fix / Recovery
- Relax or correct scheduling constraints.
- Right-size requests/limits.
- Add nodes or rebalance workload placement.

## Verification
```bash
kubectl get pod <pod> -n <ns> -w
```
Pod should transition to `Running` once schedulable.

## Prevention / Hardening
- Validate scheduling policy in admission checks.
- Track headroom for CPU/memory per node pool.

## References
- Kubernetes scheduling docs
