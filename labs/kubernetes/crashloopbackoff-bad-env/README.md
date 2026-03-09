# Kubernetes Lab: CrashLoopBackOff (Bad Environment Variable)

## Objective
Reproduce `CrashLoopBackOff` caused by missing required env var and validate remediation.

## Prerequisites
- Kubernetes cluster (kind/minikube/managed)
- `kubectl`

## Setup
```bash
kubectl create ns trbl-lab || true
kubectl apply -n trbl-lab -f deployment.yaml
```

## Reproduce Failure
```bash
kubectl get pods -n trbl-lab
kubectl describe pod -n trbl-lab -l app=bad-env
kubectl logs -n trbl-lab deploy/bad-env --previous
```

## Troubleshoot
- Observe exit due to missing `REQUIRED_TOKEN`.
- Correlate pod events and previous logs.

## Fix / Recovery
```bash
kubectl set env deploy/bad-env -n trbl-lab REQUIRED_TOKEN=ok
kubectl rollout status deploy/bad-env -n trbl-lab
```

## Validate Recovery
```bash
kubectl get pods -n trbl-lab -l app=bad-env
```

## Cleanup
```bash
kubectl delete ns trbl-lab
```
