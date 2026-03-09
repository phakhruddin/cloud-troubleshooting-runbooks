# Title
Linux Memory Pressure and OOM Kills

## Applies To
Linux hosts with long-running services or dense workloads.

## Symptoms
- Service restarts without explicit deployment.
- Kernel logs include `Out of memory` and killed process records.
- Swap thrashing and degraded host responsiveness.

## Quick Triage
```bash
free -h
vmstat 1 5
dmesg -T | tail -100 | rg -i "oom|killed process" || true
ps -eo pid,cmd,%mem,rss --sort=-%mem | head -20
```

## Diagnosis Steps
1. Confirm OOM killer events and victim process.
2. Compare process RSS growth against expected baseline.
3. Inspect memory limits and cgroup constraints.
4. Identify leaks, cache growth, or unbounded queues.

## Root Cause Patterns
- Memory leak in service process.
- Under-sized memory limits for workload profile.
- Sudden traffic burst causing queue amplification.

## Fix / Recovery
- Restart leaking process for immediate recovery.
- Increase memory limit/request with measured headroom.
- Apply backpressure and cap queue sizes.

## Verification
```bash
free -h
vmstat 1 5
```
No new OOM entries and stable resident usage.

## Prevention / Hardening
- Add OOM and RSS trend alerts.
- Load-test memory envelope before releases.
- Enforce upper bounds on caches and queue depth.

## References
- `man free`
- `man vmstat`
