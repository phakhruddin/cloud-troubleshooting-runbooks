# Title
Linux Disk Full and Inode Exhaustion

## Applies To
Linux hosts and nodes with local or attached volumes.

## Symptoms
- Writes fail with `No space left on device`.
- Disk utilization alerts at 90%+.
- Services fail to rotate logs or create temp files.

## Quick Triage
```bash
df -h
df -i
sudo du -xhd1 /var | sort -h
sudo find /var/log -type f -size +100M | head
```

## Diagnosis Steps
1. Determine if issue is blocks (`df -h`) or inodes (`df -i`).
2. Locate top directories/files by growth rate.
3. Check deleted-but-open files via `lsof +L1`.
4. Confirm retention and log rotation state.

## Root Cause Patterns
- Log rotation disabled or failing.
- Runaway temp file generation.
- Large orphaned files held by active processes.

## Fix / Recovery
- Prune old logs and temp artifacts safely.
- Restart processes holding deleted files if needed.
- Expand volume only after immediate cleanup options.

## Verification
```bash
df -h
df -i
```
Usage/inodes should return below alert thresholds.

## Prevention / Hardening
- Enforce logrotate policies and retention caps.
- Add inode utilization alerts.
- Separate high-churn paths onto dedicated volumes.

## References
- `man df`
- `man du`
