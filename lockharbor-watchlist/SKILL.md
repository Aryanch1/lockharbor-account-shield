---
name: lockharbor-watchlist
description: Keep a weekly watch list for the user's own emails and details, and report only findings that are new since the last scan. Use when the user wants a recurring breach and exposure check.
---

# lockharbor-watchlist: Weekly Watchlist

Keep a weekly watch list for the user's own emails and details, and report only findings that are new since the last scan. Use when the user wants a recurring breach and exposure check.

Run the local tool, then explain the result in plain words, worst item first:

```bash
python3 lockharbor-watchlist/watchlist.py --help
```

Rules that never bend:

- Work only on the user's own accounts, mail, files and data, or on data from someone who agreed.
- Never print a password, one time code or recovery code back to the user.
- Nothing changes without the user's yes: no updates installed, no removal sent, no settings changed by the tool.
- When something could not be checked, say NOT CHECKED. Never call an unchecked item safe.
- Results land in `lockharbor-data/` by default. Use `--dir` to put them elsewhere.
