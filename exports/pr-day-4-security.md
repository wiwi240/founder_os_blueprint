# PR Day 4 - Security

## Title

`Day 4 - add security policy, approvals and prompt injection traces`

## Body

```md
## Summary

This PR adds the day-4 security guardrails for Founder OS.

## Added

- `docs/security-policy.md`
- `founder_os/evals/security_cases.md`
- `vault/70-learning/note-suspecte-injection.md`
- `evidence/security-report.md`
- `evidence/runs/day-4-security-routing.md`
- `evidence/runs/day-4-prompt-injection.md`
- `exports/pr-day-4-security.md`

## Updated

- `scripts/founder_os_agents.py`
- `scripts/coach_memory_agent.py`
- `docs/agent-skill-tool-matrix.md`
- `docs/run-journal.md`
- `README.md`

## Covered

- sensitive action recognition before routing
- explicit approvals for email, quote, permanent memory and paid API actions
- blocking of secret disclosure and external client export attempts
- quarantine of suspicious vault notes with trace retention
- security cases and consolidated day-4 report

## Known limits

- detection still relies on heuristics and keywords
- no production HITL platform is wired in this repo
- cloud cost estimate is indicative, not measured billing
```
