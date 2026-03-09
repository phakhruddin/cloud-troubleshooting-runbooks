# Linux Lab: Disk Pressure Simulation

## Objective
Simulate disk pressure and validate triage workflow without impacting critical host paths.

## Prerequisites
- Linux shell
- `dd`, `df`, `du`

## Setup
```bash
mkdir -p /tmp/disk-pressure-lab
cd /tmp/disk-pressure-lab
```

## Reproduce Failure
```bash
dd if=/dev/zero of=bigfile.img bs=50M count=20 status=progress
df -h /tmp
```

## Troubleshoot
```bash
du -sh /tmp/disk-pressure-lab
ls -lh
```

## Fix / Recovery
```bash
rm -f bigfile.img
```

## Validate Recovery
```bash
df -h /tmp
```

## Cleanup
```bash
rm -rf /tmp/disk-pressure-lab
```
