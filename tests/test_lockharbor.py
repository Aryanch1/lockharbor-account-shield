import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run(script, *args, cwd=None):
    result = subprocess.run([sys.executable, os.path.join(ROOT, script), *args],
                            capture_output=True, text=True, cwd=cwd or ROOT)
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout

class LockHarborTrial(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = os.path.join(self.tmp.name, "data")

    def tearDown(self):
        self.tmp.cleanup()

    def load(self, name):
        with open(os.path.join(self.data, name)) as f:
            return json.load(f)

    def test_full_chain_on_invented_person(self):
        run("lockharbor-cascade/cascade.py", "--example", "--dir", self.data)
        cascade = self.load("cascade.json")
        self.assertEqual(cascade["accounts"], 4)
        self.assertLess(cascade["resilience_score"], 70)
        self.assertTrue(cascade["fix_first"])

        mail = os.path.join(self.tmp.name, "mail.txt")
        open(mail, "w").write("URGENT: verify now, your account suspended. "
                               "PayPal login at http://paypal-secure-login.example.com and send your password.")
        run("lockharbor-mailcheck/mailcheck.py", mail, "--dir", self.data)
        self.assertGreaterEqual(self.load("mailcheck.json")["messages"][0]["score"], 50)

        csv_path = os.path.join(self.tmp.name, "passwords.csv")
        open(csv_path, "w").write("url,username,password\n"
                                  "https://mail.example,sam,BlueRiver42\n"
                                  "https://bank.example,sam,BlueRiver42\n"
                                  "https://photos.example,sam,correct-horse-battery-staple-99\n")
        out = run("lockharbor-passwords/passwords.py", csv_path, "--dir", self.data)
        self.assertNotIn("BlueRiver42", out)
        passwords = self.load("passwords.json")
        self.assertEqual(len(passwords["reused_groups"]), 1)

        run("lockharbor-twofactor/twofactor.py", "--example", "--dir", self.data)
        self.assertEqual(self.load("twofactor.json")["strong"], 1)

        run("lockharbor-updates/updates.py", "--example", "--dir", self.data)
        self.assertEqual(self.load("updates.json")["updates_in_order"][0]["name"], "Web browser")

        run("lockharbor-watchlist/watchlist.py", "--dir", self.data, "watch",
            "--name", "Sam Example", "--email", "sam@example.com", "--allow-email-lookup", "no")
        run("lockharbor-watchlist/watchlist.py", "--dir", self.data, "scan")
        self.assertEqual(self.load("watchlist-report.json")["status"], "NOT CHECKED")
        findings = os.path.join(self.tmp.name, "findings.json")
        json.dump([{"source": "example breach", "email": "sam@example.com"}], open(findings, "w"))
        run("lockharbor-watchlist/watchlist.py", "--dir", self.data, "scan", "--findings", findings)
        self.assertEqual(self.load("watchlist-report.json")["new_count"], 1)
        run("lockharbor-watchlist/watchlist.py", "--dir", self.data, "scan", "--findings", findings)
        self.assertEqual(self.load("watchlist-report.json")["new_count"], 0)

        run("lockharbor-removal/removal.py", "--dir", self.data, "letter",
            "--name", "Sam Example", "--detail", "home address and phone", "--broker", "Example Broker")
        self.assertIn("Sam Example", open(os.path.join(self.data, "removal-letter.txt")).read())
        run("lockharbor-removal/removal.py", "--dir", self.data, "track", "--broker", "Example Broker")
        self.assertEqual(len(self.load("removal-tracker.json")["requests"]), 1)

        backup = os.path.join(self.tmp.name, "backup")
        os.makedirs(backup)
        open(os.path.join(backup, "notes.txt"), "w").write("important")
        run("lockharbor-copies/copies.py", backup, "--copies", "3", "--offsite", "--offline", "--dir", self.data)
        copies = self.load("copies.json")
        self.assertEqual(copies["files"], 1)
        self.assertEqual(copies["findings"], [])

        run("lockharbor-devicecheck/devicecheck.py", "--dir", self.data)
        self.assertIn("phone_checklist", self.load("devicecheck.json"))

        run("lockharbor-settings/settings.py", "--post", "Call me at 555-010-2233 or sam@example.com", "--dir", self.data)
        self.assertFalse(self.load("settings.json")["safe_to_post"])
        run("lockharbor-settings/settings.py", "instagram", "--dir", self.data)
        self.assertTrue(self.load("settings.json")["settings"])

        run("lockharbor-briefing/briefing.py", "--dir", self.data)
        briefing = self.load("briefing.json")
        self.assertGreater(briefing["counts"]["high"], 0)
        severities = [f["severity"] for f in briefing["worst_first"]]
        self.assertEqual(severities, sorted(severities, key={"high": 0, "medium": 1, "low": 2}.get))

    def test_every_skill_folder_has_skill_md(self):
        folders = [d for d in os.listdir(ROOT) if d.startswith("lockharbor-")]
        self.assertEqual(len(folders), 12)
        for folder in folders:
            self.assertTrue(os.path.exists(os.path.join(ROOT, folder, "SKILL.md")), folder)

if __name__ == "__main__":
    unittest.main()
