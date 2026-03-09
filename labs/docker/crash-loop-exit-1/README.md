# Docker Lab: Crash Loop (Exit 1)

## Objective
Reproduce a container crash loop and practice log-based triage.

## Prerequisites
- Docker Engine
- Docker Compose plugin

## Setup
```bash
docker compose up -d
```

## Reproduce Failure
```bash
docker compose ps
docker compose logs --tail 50 app
```

## Troubleshoot
- Container exits with code 1 after startup.

## Fix / Recovery
Edit `docker-compose.yml` and replace the failing command with `sleep 3600`, then run:
```bash
docker compose up -d --force-recreate
```

## Validate Recovery
```bash
docker compose ps
```
Container should remain `Up`.

## Cleanup
```bash
docker compose down -v
```
