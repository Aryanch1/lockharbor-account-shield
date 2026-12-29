---
name: lockharbor-cascade
description: Simulate how one compromised account knocks over the rest, using only an account list the user provides. Use when the user asks what happens if they get hacked, wants a hack simulation, or asks which account to secure first.
---

# lockharbor-cascade: Cascade Drill

Simulate how one compromised account knocks over the rest, using only an account list the user provides. Use when the user asks what happens if they get hacked, wants a hack simulation, or asks which account to secure first.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-cascade/cascade.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
