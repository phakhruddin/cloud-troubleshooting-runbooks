# Title
Docker Image Pull Failures

## Applies To
Docker environments pulling from public/private registries.

## Symptoms
- `docker pull` fails with auth, DNS, timeout, or manifest errors.
- Deployment blocked due to unavailable image.

## Quick Triage
```bash
docker pull <image>:<tag>
docker login <registry>
nslookup <registry-host> || true
curl -I https://<registry-host>/v2/ || true
```

## Diagnosis Steps
1. Confirm image name/tag exists.
2. Verify registry auth token validity and scope.
3. Validate DNS and TLS path to registry.
4. Check rate limits and network egress restrictions.

## Root Cause Patterns
- Wrong image tag or repository path.
- Expired credentials.
- Network policy/proxy interruption.

## Fix / Recovery
- Correct image reference.
- Refresh credentials and secret distribution.
- Allow required egress and registry endpoints.

## Verification
```bash
docker pull <image>:<tag>
```
Pull should complete without auth/network errors.

## Prevention / Hardening
- Use immutable digests for production deploys.
- Rotate registry credentials proactively.
- Cache critical images in internal registry mirror.

## References
- Docker registry HTTP API v2
