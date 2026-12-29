---
name: lockharbor-mailcheck
description: Score messages for phishing signals and explain each signal in plain words. Use when the user pastes or exports a suspicious email and asks whether it is real.
---

# lockharbor-mailcheck: Mail Check

Score messages for phishing signals and explain each signal in plain words. Use when the user pastes or exports a suspicious email and asks whether it is real.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-mailcheck/mailcheck.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
