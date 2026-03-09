# Title
Linux DNS and Network Basics Triage

## Applies To
Linux hosts requiring outbound and service-to-service connectivity.

## Symptoms
- Hostname resolution intermittently fails.
- TCP connections time out to known endpoints.
- Dependency checks fail despite healthy local process.

## Quick Triage
```bash
cat /etc/resolv.conf
getent hosts example.com || true
dig +short example.com || true
ip route
ss -tulpen | head
```

## Diagnosis Steps
1. Verify resolver configuration and search domains.
2. Validate DNS response from configured resolver.
3. Confirm route table and default gateway.
4. Test endpoint reachability with `curl -v` or `nc -vz`.

## Root Cause Patterns
- Incorrect resolver IP or stale DNS settings.
- Routing changes or missing egress path.
- Firewall/security group policy blocking traffic.

## Fix / Recovery
- Correct resolver and networking configuration.
- Restore route/egress policies.
- Restart networking service only if required by platform standards.

## Verification
```bash
getent hosts example.com
curl -sS https://example.com >/dev/null
```
Resolution and outbound connectivity should succeed.

## Prevention / Hardening
- Monitor DNS error rates and latency.
- Use redundant resolvers.
- Validate network policy changes in staging first.

## References
- `man resolv.conf`
- `man ip`
