# Title
Kubernetes Service and Ingress Connectivity

## Applies To
Kubernetes services exposed internally or via ingress/load balancer.

## Symptoms
- Ingress returns 502/504 or timeout.
- Service has endpoints but traffic fails.
- External LB health checks failing.

## Quick Triage
```bash
kubectl get svc,ep,ing -n <ns>
kubectl describe ing <ingress> -n <ns>
kubectl get pods -l app=<app> -n <ns> -o wide
kubectl port-forward svc/<service> 8080:<port> -n <ns>
```

## Diagnosis Steps
1. Confirm service selector matches healthy pods.
2. Validate service targetPort and containerPort mapping.
3. Check ingress backend service/port and path rules.
4. Confirm network policy allows required flows.

## Root Cause Patterns
- Selector mismatch leaves empty endpoints.
- Port mapping misconfiguration.
- Ingress annotation/controller mismatch.

## Fix / Recovery
- Correct selectors and port mappings.
- Update ingress rules/annotations for controller.
- Adjust policies to permit traffic path.

## Verification
```bash
kubectl get ep <service> -n <ns>
curl -I http://<ingress-host>
```
Traffic path should resolve end-to-end.

## Prevention / Hardening
- Add endpoint and ingress synthetic checks.
- Standardize service/ingress templates.

## References
- Kubernetes service docs
- Kubernetes ingress docs
