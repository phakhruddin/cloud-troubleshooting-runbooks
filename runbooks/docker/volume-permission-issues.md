# Title
Docker Volume Permission Issues

## Applies To
Containers mounting host paths or named volumes.

## Symptoms
- Application errors show `permission denied` on mounted path.
- Container starts but fails writes/reads on volume.

## Quick Triage
```bash
docker inspect <container> --format '{{json .Mounts}}'
docker exec -it <container> id
docker exec -it <container> sh -c 'ls -ld /data && touch /data/_test'
ls -ld <host-path>
```

## Diagnosis Steps
1. Compare container runtime UID/GID against host path ownership.
2. Check mount mode (`rw` vs `ro`).
3. Validate SELinux/AppArmor constraints where enabled.

## Root Cause Patterns
- UID/GID mismatch.
- Read-only mount unexpectedly configured.
- Security policy blocking file operations.

## Fix / Recovery
- Align file ownership with container user.
- Correct mount options.
- Adjust security context profile per platform policy.

## Verification
```bash
docker exec -it <container> sh -c 'touch /data/_verify && rm /data/_verify'
```
Read/write operations should succeed.

## Prevention / Hardening
- Standardize container user IDs.
- Document expected volume ownership in deployment manifests.
- Test write paths in CI smoke checks.

## References
- Docker volumes documentation
