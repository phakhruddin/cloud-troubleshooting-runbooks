# Title
Cloud Control Plane vs Data Plane Diagnosis

## Applies To
Distributed systems where API/control success may differ from runtime traffic/data success.

## Symptoms
- Configuration appears applied but traffic/data path is failing.
- API operations succeed while runtime remains degraded.

## Quick Triage
```bash
# Check both planes independently
# Control plane: API status/config resources
# Data plane: real request path, packet flow, app telemetry
```

## Diagnosis Steps
1. Validate control-plane intent was accepted and propagated.
2. Independently test data-plane path with synthetic traffic.
3. Compare timestamps for config rollout vs incident onset.
4. Isolate to network, policy, runtime, or storage path.

## Root Cause Patterns
- Config accepted but not applied to all runtimes.
- Data-plane policy denies expected traffic.
- Runtime dependency failure unrelated to control-plane status.

## Fix / Recovery
- Reconcile drift between intended and effective runtime config.
- Restore data-plane connectivity/policy.
- Roll back last config change if correlation is high.

## Verification
- Control-plane state matches expected config.
- Data-plane synthetic and real traffic recover to baseline.

## Prevention / Hardening
- Separate control-plane and data-plane SLOs.
- Add end-to-end synthetic probes tied to rollouts.

## References
- Cloud reliability architecture patterns
