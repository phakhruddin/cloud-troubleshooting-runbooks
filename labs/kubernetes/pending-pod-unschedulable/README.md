# Kubernetes Lab: Pending Pod (Unschedulable)

## Objective
Reproduce pod `Pending` state from impossible node selector constraints.

## Prerequisites
- Kubernetes cluster
- `kubectl`

## Setup
```bash
kubectl create ns trbl-lab || true
kubectl apply -n trbl-lab -f pod.yaml
```

## Reproduce Failure
```bash
kubectl get pod unschedulable-pod -n trbl-lab
kubectl describe pod unschedulable-pod -n trbl-lab
```

## Troubleshoot
- Inspect scheduler events showing node selector mismatch.

## Fix / Recovery
```bash
kubectl patch pod unschedulable-pod -n trbl-lab --type='json' -p='[{"op":"remove","path":"/spec/nodeSelector"}]'
```
If patching immutable fields fails, delete and reapply a corrected pod manifest.

## Validate Recovery
```bash
kubectl get pod unschedulable-pod -n trbl-lab -w
```

## Cleanup
```bash
kubectl delete ns trbl-lab
```
