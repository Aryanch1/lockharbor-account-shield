---
name: lockharbor-passwords
description: Audit a password manager export locally for reuse and weak passwords, with an optional breach check that sends only a hash prefix. Use when the user exports saved passwords and asks which ones to change.
---

# lockharbor-passwords: Password Audit

Audit a password manager export locally for reuse and weak passwords, with an optional breach check that sends only a hash prefix. Use when the user exports saved passwords and asks which ones to change.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-passwords/passwords.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
