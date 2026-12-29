---
name: lockharbor-removal
description: Track people search and data broker opt outs, generate removal letters, and schedule a recheck. Use when the user finds their address or phone listed online and wants it taken down.
---

# lockharbor-removal: Data Removal

Track people search and data broker opt outs, generate removal letters, and schedule a recheck. Use when the user finds their address or phone listed online and wants it taken down.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-removal/removal.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
