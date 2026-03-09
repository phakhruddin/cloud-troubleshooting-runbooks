# Title
Cloud Load Balancer Connectivity Path Triage

## Applies To
Public/private load balancers routing to compute or Kubernetes backends.

## Symptoms
- End users receive timeout/5xx from load balancer.
- Health checks fail while backend appears partially healthy.

## Quick Triage
```bash
# Generic checks
curl -I http://<lb-endpoint>
# Verify DNS, firewall rules, and backend health targets in provider console/CLI
```

## Diagnosis Steps
1. Trace path: client -> DNS -> LB listener -> target group/backend -> application.
2. Verify listener rules and backend port/protocol mapping.
3. Confirm security policy permits health checks and data traffic.
4. Compare LB health-check path/timeout with app readiness behavior.

## Root Cause Patterns
- Listener/backend port mismatch.
- Security policy blocks health-check source ranges.
- Health-check endpoint incorrect or too strict.

## Fix / Recovery
- Correct listener and target backend mapping.
- Allow required source ranges and ports.
- Adjust health-check path/thresholds to match app startup profile.

## Verification
- LB reports healthy targets.
- End-to-end requests succeed consistently.

## Prevention / Hardening
- Standardize LB and target group templates.
- Monitor health-check pass rate and backend latency.

## References
- Cloud load balancer operational guides
