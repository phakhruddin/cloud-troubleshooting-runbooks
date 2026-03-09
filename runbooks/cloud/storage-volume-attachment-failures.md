# Title
Cloud Storage Class / Volume Attachment Failures

## Applies To
Stateful workloads using persistent volumes in cloud environments.

## Symptoms
- Pods or instances remain pending/initializing awaiting volume attach.
- Mount failures or attach timeout events.

## Quick Triage
```bash
# Kubernetes example
kubectl get pvc,pv -A
kubectl describe pvc <pvc> -n <ns>
kubectl describe pod <pod> -n <ns>
```

## Diagnosis Steps
1. Confirm storage class parameters and access mode compatibility.
2. Validate zone/region alignment between workload and volume.
3. Check volume quotas and attachment limits.
4. Inspect CSI/controller logs for attach errors.

## Root Cause Patterns
- Topology mismatch (volume zone vs node zone).
- Unsupported access mode for workload pattern.
- Controller or cloud API limit reached.

## Fix / Recovery
- Recreate or migrate volume in correct topology.
- Adjust storage class/access mode.
- Clear stale attachments and retry provisioning.

## Verification
- Volume attaches and mounts successfully.
- Workload reaches healthy state and I/O succeeds.

## Prevention / Hardening
- Enforce topology-aware scheduling defaults.
- Capacity/limit alerts for persistent storage.

## References
- CSI and cloud volume troubleshooting docs
