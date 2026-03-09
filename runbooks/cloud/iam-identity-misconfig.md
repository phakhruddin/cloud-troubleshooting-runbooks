# Title
Cloud IAM / Identity Misconfiguration (Agnostic)

## Applies To
Workloads using cloud APIs with role- or key-based identity.

## Symptoms
- API calls fail with unauthorized/forbidden errors.
- Workload can run but cannot access dependent cloud resources.

## Quick Triage
```bash
# Replace with your cloud CLI equivalent
# aws sts get-caller-identity | gcloud auth list | az account show
printenv | rg -i 'role|identity|token|credential' || true
```

## Diagnosis Steps
1. Identify effective runtime identity.
2. Map denied action to required permission.
3. Confirm trust relationship/federation binding.
4. Verify token freshness and clock sync.

## Root Cause Patterns
- Wrong role/account binding.
- Missing least-privilege permission for required action.
- Expired credentials or broken trust chain.

## Fix / Recovery
- Bind correct runtime identity.
- Grant minimum required permission scope.
- Rotate/refresh credentials and validate trust policy.

## Verification
- Re-run failed API call with the target identity.
- Confirm denied action succeeds and audit logs show expected principal.

## Prevention / Hardening
- Version-control IAM policy changes.
- Add policy simulation checks in CI.
- Use short-lived credentials and automated rotation.

## References
- Cloud provider IAM best practices
