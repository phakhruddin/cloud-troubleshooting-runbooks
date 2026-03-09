# Title
Linux Host High CPU Saturation

## Applies To
Linux hosts running application or platform workloads.

## Symptoms
- Load average remains above core count.
- Elevated request latency and slow shell response.
- `top` shows one or more processes consuming sustained CPU.

## Quick Triage
```bash
uptime
top -o %CPU
ps -eo pid,ppid,cmd,%cpu,%mem --sort=-%cpu | head -20
mpstat -P ALL 1 5
```

## Diagnosis Steps
1. Identify if saturation is user, system, or iowait CPU.
2. Map top process PID to service owner and recent deployment.
3. Check for runaway loops, tight retries, or expensive queries.
4. Correlate with time-windowed traffic spikes.

## Root Cause Patterns
- Hot code path regression.
- Excessive retry loops or log amplification.
- Crypto/compression tasks running without resource controls.

## Fix / Recovery
- Restart or throttle offending process if impact is critical.
- Roll back recent release tied to the spike.
- Add CPU limits/requests and backoff policy where applicable.

## Verification
```bash
top -o %CPU
uptime
```
CPU usage should normalize and latency should recover.

## Prevention / Hardening
- Add per-service CPU SLO alerts.
- Enforce request/limit policies.
- Include CPU profile checks in release validation.

## References
- `man top`
- `man ps`
