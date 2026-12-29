---
name: lockharbor-twofactor
description: Check which important accounts have strong two factor sign in and which still rely on SMS or nothing. Use when the user lists accounts and asks where the second lock is missing.
---

# lockharbor-twofactor: Two Factor Audit

Check which important accounts have strong two factor sign in and which still rely on SMS or nothing. Use when the user lists accounts and asks where the second lock is missing.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-twofactor/twofactor.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
