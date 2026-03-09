# Title
Kubernetes CrashLoopBackOff

## Applies To
Kubernetes workloads in any distribution.

## Symptoms
- Pod status shows `CrashLoopBackOff`.
- Restart count climbs rapidly.
- Service endpoints become unstable.

## Quick Triage
```bash
kubectl get pods -A
kubectl describe pod <pod> -n <ns>
kubectl logs <pod> -n <ns> --previous
```

## Diagnosis Steps
1. Read previous container logs and exit code.
2. Check config/env/secret references.
3. Validate probes and startup timing.
4. Confirm dependency readiness and DNS reachability.

## Root Cause Patterns
- Missing or invalid env var/secret value.
- Probe failure due to premature checks.
- Startup command exits on dependency timeout.

## Fix / Recovery
- Correct config/secret values.
- Tune startup/readiness/liveness probes.
- Add retry/backoff for external dependencies.

## Verification
```bash
kubectl get pod <pod> -n <ns> -w
kubectl logs <pod> -n <ns> --tail=50
```
Pod should stabilize in `Running` with no repeated restarts.

## Prevention / Hardening
- Validate config before deployment.
- Add startup probes for slow boot workloads.
- Include crash-loop regression tests in staging.

## References
- Kubernetes probes documentation
