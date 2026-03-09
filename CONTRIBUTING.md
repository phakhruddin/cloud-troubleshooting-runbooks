# Contributing

## What to contribute
- New troubleshooting runbooks.
- Improvements to existing diagnosis/fix steps.
- Reproducible labs that match runbook scenarios.

## Runbook contract (required sections)
Every runbook must include these headings in order:
1. `Title`
2. `Applies To`
3. `Symptoms`
4. `Quick Triage`
5. `Diagnosis Steps`
6. `Root Cause Patterns`
7. `Fix / Recovery`
8. `Verification`
9. `Prevention / Hardening`
10. `References`

Use [`runbooks/TEMPLATE_RUNBOOK.md`](./runbooks/TEMPLATE_RUNBOOK.md).

## PR requirements
- Describe the issue and expected behavior.
- Include commands/output used to validate the change.
- For labs, include reproduction and recovery proof.
- Keep docs cloud-agnostic unless explicitly provider-specific.

## Local checks
```bash
python3 scripts/validate_runbooks.py
```
