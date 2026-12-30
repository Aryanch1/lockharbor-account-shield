# LockHarbor Account Shield

Twelve original skills that help one person lock down their own digital life: how a single break cascades across accounts, which mail is phishing, which passwords are reused or weak, which accounts still lack a strong second lock, what to update first, a weekly exposure watchlist, one worst first briefing with first hour playbooks, data broker removal tracking, backup proof, device checks, and privacy settings with a pre post scan. A help skill lists every command.

Free and MIT licensed. No signup and no API key. The tools are plain Python 3.8 or newer, run on your own machine, and change nothing without your yes.

## What is inside

| Command | What you get |
| --- | --- |
| `/lockharbor-cascade` | Cascade Drill |
| `/lockharbor-mailcheck` | Mail Check |
| `/lockharbor-passwords` | Password Audit |
| `/lockharbor-updates` | Update Watch |
| `/lockharbor-twofactor` | Two Factor Audit |
| `/lockharbor-watchlist` | Weekly Watchlist |
| `/lockharbor-briefing` | Security Briefing |
| `/lockharbor-removal` | Data Removal |
| `/lockharbor-copies` | Backup Check |
| `/lockharbor-devicecheck` | Device Check |
| `/lockharbor-settings` | Privacy Settings |
| `/lockharbor-help` | Every command in one place |

## Quick start

Copy the `lockharbor-*` folders into your skills folder, keeping them next to each other, then say "run my LockHarbor check". Or run the tools directly:

```bash
python3 lockharbor-cascade/cascade.py --example
python3 lockharbor-mailcheck/mailcheck.py ~/Downloads/mail.mbox
python3 lockharbor-passwords/passwords.py ~/Downloads/passwords.csv
python3 lockharbor-twofactor/twofactor.py --example
python3 lockharbor-updates/updates.py --example
python3 lockharbor-watchlist/watchlist.py watch --name "Your Name" --email you@example.com --allow-email-lookup no
python3 lockharbor-devicecheck/devicecheck.py
python3 lockharbor-settings/settings.py instagram
python3 lockharbor-briefing/briefing.py
```

Results land in a local `lockharbor-data/` folder that only you should read.

## What leaves your machine

Almost nothing. Every tool is offline except one opt in: `passwords.py --online` sends only the first five characters of each password's SHA-1 hash to Have I Been Pwned, never the password itself. The watchlist never looks an email up unless you allow it and supply findings from a lookup you approved.

## Honest limits

This is a set of good locks, not a guarantee. It does not replace antivirus software, your bank fraud team, or a security professional. If money is moving, call your bank first. The cascade is a simulation from the account list you provide; it never tries a login or a reset. When a check cannot run, the tools say NOT CHECKED instead of calling anything safe. Removal letters are templates, not legal advice, and brokers often list people again, which is why the tracker sets a recheck date.

Use it only on your own accounts and data, or for someone who agreed.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The suite runs offline on invented accounts, mail and files.

MIT licensed. Copyright (c) 2026 Aryanmouli Cherupalli.

A Claude skill by Aryanmouli Cherupalli.
