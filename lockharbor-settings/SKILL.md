---
name: lockharbor-settings
description: Walk through the privacy settings that leak the most, app by app, and scan a draft post for private details before it goes out. Use when the user asks what to lock down or whether a post is safe to share.
---

# lockharbor-settings: Privacy Settings

Walk through the privacy settings that leak the most, app by app, and scan a draft post for private details before it goes out. Use when the user asks what to lock down or whether a post is safe to share.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-settings/settings.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
