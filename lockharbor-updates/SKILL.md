---
name: lockharbor-updates
description: Rank pending software updates so actively exploited and internet facing software goes first. Use when the user has a list of pending updates or asks what to patch first.
---

# lockharbor-updates: Update Watch

Rank pending software updates so actively exploited and internet facing software goes first. Use when the user has a list of pending updates or asks what to patch first.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-updates/updates.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
