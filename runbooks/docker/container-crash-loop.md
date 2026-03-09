# Title
Docker Container Crash Loop

## Applies To
Docker Engine workloads, local or server environments.

## Symptoms
- Container repeatedly exits and restarts.
- Service unavailable or flapping.
- `docker ps` shows short-lived container uptime.

## Quick Triage
```bash
docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Image}}"
docker logs --tail 200 <container>
docker inspect <container> --format '{{.State.ExitCode}} {{.State.Error}}'
```

## Diagnosis Steps
1. Capture last logs before exit.
2. Check entrypoint/command and required env vars.
3. Confirm dependent services and startup ordering.
4. Validate container user permissions and mounted paths.

## Root Cause Patterns
- Bad startup configuration or missing env var.
- Entrypoint script exiting non-zero.
- Dependency not ready during bootstrap.

## Fix / Recovery
- Correct env/config and redeploy.
- Add startup retries/backoff for dependencies.
- Add healthcheck and explicit failure reason logging.

## Verification
```bash
docker ps --format "table {{.Names}}\t{{.Status}}"
docker logs --tail 50 <container>
```
Container should remain running and healthy.

## Prevention / Hardening
- Fail fast with actionable startup messages.
- Add preflight config validation.
- Pin known-good images and startup contracts.

## References
- Docker docs: restart policies
