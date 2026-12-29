---
name: lockharbor-devicecheck
description: Run read only checks on this computer and hand over phone and router checklists. Use when the user asks whether their laptop, phone or home network is set up safely.
---

# lockharbor-devicecheck: Device Check

Run read only checks on this computer and hand over phone and router checklists. Use when the user asks whether their laptop, phone or home network is set up safely.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-devicecheck/devicecheck.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
