# Docker Lab: Volume Permission Denied

## Objective
Reproduce write failure caused by non-root container user and host directory ownership mismatch.

## Prerequisites
- Docker Engine
- Docker Compose plugin

## Setup
```bash
mkdir -p ./data
sudo chown root:root ./data
sudo chmod 755 ./data
docker compose up -d --build
```

## Reproduce Failure
```bash
docker compose logs --tail 50 app
```

## Troubleshoot
- Container runs as UID 10001 and fails to write to mounted `./data`.

## Fix / Recovery
```bash
sudo chown 10001:10001 ./data
docker compose restart app
```

## Validate Recovery
```bash
docker compose logs --tail 50 app
ls -l ./data
```

## Cleanup
```bash
docker compose down -v
rm -rf ./data
```
