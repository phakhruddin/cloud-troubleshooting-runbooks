# Title
Kubernetes ImagePullBackOff

## Applies To
Kubernetes clusters pulling container images from registries.

## Symptoms
- Pod events show `ErrImagePull` or `ImagePullBackOff`.
- Deployment rollout stalls.

## Quick Triage
```bash
kubectl describe pod <pod> -n <ns>
kubectl get events -n <ns> --sort-by=.metadata.creationTimestamp | tail -30
kubectl get secret -n <ns>
```

## Diagnosis Steps
1. Verify image name/tag or digest.
2. Validate imagePullSecrets and service account binding.
3. Confirm node egress and DNS to registry.
4. Check registry auth/rate-limit status.

## Root Cause Patterns
- Invalid image reference.
- Missing/expired pull secret.
- Network egress blocked to registry endpoints.

## Fix / Recovery
- Correct image reference.
- Refresh and attach pull credentials.
- Restore registry connectivity and policy rules.

## Verification
```bash
kubectl rollout status deploy/<name> -n <ns>
kubectl get pods -n <ns>
```
Pods should pull image and reach `Running`.

## Prevention / Hardening
- Enforce immutable image digests.
- Rotate pull secrets before expiry.
- Pre-pull critical images for high-priority workloads.

## References
- Kubernetes images documentation
