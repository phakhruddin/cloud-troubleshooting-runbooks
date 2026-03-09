# Title
Docker Network Connectivity Troubleshooting

## Applies To
Containers communicating across bridge/custom Docker networks.

## Symptoms
- Service-to-service calls fail between containers.
- Container can start but cannot reach dependency endpoints.

## Quick Triage
```bash
docker network ls
docker network inspect <network>
docker exec -it <container> sh -c 'ip route; cat /etc/resolv.conf'
docker exec -it <container> sh -c 'nc -vz <target> <port>'
```

## Diagnosis Steps
1. Verify both containers are attached to same network.
2. Resolve target by service/container name.
3. Test port reachability and listener presence.
4. Check host firewall and port publish configuration.

## Root Cause Patterns
- Wrong network attachment.
- DNS/service naming mismatch.
- Target service listening on unexpected interface/port.

## Fix / Recovery
- Attach services to correct network.
- Fix service names and endpoint config.
- Correct listener bind and published ports.

## Verification
```bash
docker exec -it <container> sh -c 'nc -vz <target> <port>'
```
Connectivity should consistently succeed.

## Prevention / Hardening
- Define network topology in compose/manifests.
- Add connectivity probes in deployment checks.

## References
- Docker networking overview
