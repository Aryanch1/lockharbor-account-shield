---
name: lockharbor-briefing
description: Gather every LockHarbor finding into one worst first list with first hour playbooks for a suspected hack. Use when the user asks for the full picture or thinks an account was taken over.
---

# lockharbor-briefing: Security Briefing

Gather every LockHarbor finding into one worst first list with first hour playbooks for a suspected hack. Use when the user asks for the full picture or thinks an account was taken over.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-briefing/briefing.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
