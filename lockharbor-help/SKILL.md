---
name: lockharbor-help
description: Lists every LockHarbor Account Shield command in one place. Use when the user says help, lockharbor help, or asks what LockHarbor can do.
---

# lockharbor-help: Every LockHarbor command

| Command | Name | What it does |
| --- | --- | --- |
| `/lockharbor-cascade` | Cascade Drill | Simulate how one compromised account knocks over the rest, using only an account list the user provides. |
| `/lockharbor-mailcheck` | Mail Check | Score messages for phishing signals and explain each signal in plain words. |
| `/lockharbor-passwords` | Password Audit | Audit a password manager export locally for reuse and weak passwords, with an optional breach check that sends only a hash prefix. |
| `/lockharbor-updates` | Update Watch | Rank pending software updates so actively exploited and internet facing software goes first. |
| `/lockharbor-twofactor` | Two Factor Audit | Check which important accounts have strong two factor sign in and which still rely on SMS or nothing. |
| `/lockharbor-watchlist` | Weekly Watchlist | Keep a weekly watch list for the user's own emails and details, and report only findings that are new since the last scan. |
| `/lockharbor-briefing` | Security Briefing | Gather every LockHarbor finding into one worst first list with first hour playbooks for a suspected hack. |
| `/lockharbor-removal` | Data Removal | Track people search and data broker opt outs, generate removal letters, and schedule a recheck. |
| `/lockharbor-copies` | Backup Check | Verify a backup folder with file hashes, check how fresh it is, and test the three two one rule. |
| `/lockharbor-devicecheck` | Device Check | Run read only checks on this computer and hand over phone and router checklists. |
| `/lockharbor-settings` | Privacy Settings | Walk through the privacy settings that leak the most, app by app, and scan a draft post for private details before it goes out. |
| `/lockharbor-help` | Help | This list. |

A good first pass: passwords, two factor, cascade, mail check, device check, then the briefing. Say "run my LockHarbor check" to walk the whole chain and finish with one worst first list.
