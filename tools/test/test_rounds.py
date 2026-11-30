#!/usr/bin/env python3
"""Rounds wrapper and unit checks. No service, real collector or session reader is run.

The static checks read the tracked texts. The lock checks run a copy of the wrapper in an owned scratch
room with invented ward and alert stubs, so no real round is made and no real log is written.
"""
import configparser
import fcntl
import os
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

ROOM = Path(__file__).resolve().parents[2]
TOOL = ROOM / "ops/lib/scripts/rounds.sh"
UNITS = ROOM / "ops/src/units"
SCRATCH = ROOM / "var/tmp"


class SmokeTest(unittest.TestCase):
    def test_tool_exists(self):
        self.assertTrue(TOOL.is_file(), TOOL)

    def test_tool_compiles(self):
        r = subprocess.run(["bash", "-n", str(TOOL)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


    def test_only_local_health_remains(self):
        text = TOOL.read_text()
        for name in ("telemetry.py", "vitals.py", "alerts.py", "clinic-rounds-latest.txt", "clinic-rounds.log"):
            self.assertIn(name, text)
        for removed in ("check_resident_center_drift", "DRIFT_", "Control-Runtime", "/media/"):
            self.assertNotIn(removed, text)
        self.assertIn('if [ "${ANY_CRITICAL:-0}" = "1" ]; then', text)

    def test_service_template_runs_the_room_wrapper(self):
        service = configparser.ConfigParser(interpolation=None)
        service.read_string((UNITS / "session-health-rounds.service").read_text())
        self.assertEqual(service["Service"]["Type"], "oneshot")
        self.assertEqual(service["Service"].get("SuccessExitStatus"), "2")
        self.assertEqual(service["Service"]["ExecStart"], '/bin/bash "@SESSIONS_ROOT@/ops/lib/scripts/rounds.sh"')
        self.assertNotIn("User", service["Service"])

    def test_timer_template_names_the_service_and_quarter_hours(self):
        timer = configparser.ConfigParser(interpolation=None)
        timer.read_string((UNITS / "session-health-rounds.timer").read_text())
        self.assertEqual(timer["Timer"]["OnCalendar"], "*:0/15")
        self.assertEqual(timer["Timer"]["Unit"], "session-health-rounds.service")
        self.assertEqual(timer["Install"]["WantedBy"], "timers.target")

    def test_unit_texts_hold_one_slot_and_no_host_path(self):
        units = [(UNITS / f"session-health-rounds.{suffix}").read_text() for suffix in ("service", "timer")]
        self.assertEqual(sum(text.count("@SESSIONS_ROOT@") for text in units), 1)
        for text in units:
            for host_root in ("/media/", "/home/", "Control-Runtime"):
                self.assertNotIn(host_root, text)


class LockTest(unittest.TestCase):
    """One round at a time: a second round waits for the first; a lock held past the bound is a failure."""

    # The Codex stub marks its start and end in one shared file. The round tagged A then holds its place
    # until the test releases it, which keeps A inside the lock for as long as the test needs.
    CODEX = (
        "import os, pathlib, time\n"
        "root = pathlib.Path(__file__).resolve().parents[3]\n"
        "tag = os.environ.get('ROUND_TAG', 'x')\n"
        "with open(root / 'order', 'a') as f: f.write(tag + ' start\\n')\n"
        "end = time.time() + 30\n"
        "while tag == 'A' and not (root / 'release').exists() and time.time() < end: time.sleep(0.02)\n"
        "with open(root / 'order', 'a') as f: f.write(tag + ' end\\n')\n"
        "print('size  tokens  ctx%  resp_rows  compacts  carry  compactMB  session')\n"
    )
    CLAUDE = "print('worst verdict: healthy   flagged: 0')\n"
    # The alert stub writes the two files a real one writes, tagged with the round that wrote them.
    ALERTS = (
        "import os, pathlib\n"
        "logs = pathlib.Path(__file__).resolve().parents[3] / 'logs'\n"
        "tag = os.environ.get('ROUND_TAG', 'x')\n"
        "(logs / 'clinic-alert-state.json').write_text('state of ' + tag + '\\n')\n"
        "(logs / 'clinic-aggregate.json').write_text('aggregate of ' + tag + '\\n')\n"
        "print('chronic_flagged=0 new=0 worsened=0 resolved=0')\n"
        "print('SHOULD_ALERT=0 ANY_CRITICAL=0')\n"
    )

    def setUp(self):
        SCRATCH.mkdir(mode=0o700, parents=True, exist_ok=True)
        self._tmp = tempfile.TemporaryDirectory(prefix="rounds-test-", dir=SCRATCH)
        self.root = Path(self._tmp.name)
        self.scripts = self.root / "ops/lib/scripts"
        self.scripts.mkdir(parents=True)
        self.logs = self.root / "logs"
        (self.scripts / "telemetry.py").write_text(self.CODEX)
        (self.scripts / "vitals.py").write_text(self.CLAUDE)
        (self.scripts / "alerts.py").write_text(self.ALERTS)
        self.rounds = self.scripts / "rounds.sh"
        self.rounds.write_bytes(TOOL.read_bytes())
        self.running = []

    def tearDown(self):
        (self.root / "release").touch()
        for process in self.running:
            if process.poll() is None:
                process.kill()
            process.communicate()
        self._tmp.cleanup()

    def env(self, tag: str, wait: str) -> dict:
        return {**os.environ, "SESSION_ROUNDS_NOTIFY": "0", "ROUND_TAG": tag, "SESSION_ROUNDS_LOCK_WAIT": wait}

    def start(self, tag: str, wait: str = "30") -> subprocess.Popen:
        process = subprocess.Popen(["bash", str(self.rounds)], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   text=True, env=self.env(tag, wait))
        self.running.append(process)
        return process

    def order(self) -> list:
        path = self.root / "order"
        return path.read_text().splitlines() if path.exists() else []

    def until(self, wanted, seconds: float = 20.0) -> bool:
        end = time.time() + seconds
        while time.time() < end:
            if wanted():
                return True
            time.sleep(0.02)
        return False

    def test_a_second_round_waits_for_the_first_and_then_runs(self):
        first = self.start("A")
        self.assertTrue(self.until(lambda: self.order() == ["A start"]), self.order())
        second = self.start("B")
        time.sleep(0.6)                                   # long enough for an unlocked B to reach its ward
        self.assertEqual(self.order(), ["A start"], "the second round read a ward while the first held the lock")
        self.assertIsNone(second.poll(), "the second round ended instead of waiting")
        (self.root / "release").touch()
        self.assertEqual(first.wait(timeout=30), 0, first.stderr.read())
        self.assertEqual(second.wait(timeout=30), 0, second.stderr.read())
        self.assertEqual(self.order(), ["A start", "A end", "B start", "B end"])
        self.assertEqual((self.logs / "clinic-aggregate.json").read_text(), "aggregate of B\n")
        log = (self.logs / "clinic-rounds.log").read_text()
        self.assertEqual(log.count("clinic rounds: 0 flagged"), 2)
        self.assertNotIn("did not run", log)

    def test_a_lock_held_past_the_bound_is_a_mechanism_failure_and_changes_nothing(self):
        self.logs.mkdir()
        kept = {"clinic-alert-state.json": b"prior state\n", "clinic-aggregate.json": b"prior aggregate\n",
                "clinic-rounds-latest.txt": b"prior report\n", ".clinic-codex-raw.txt": b"prior codex\n",
                ".clinic-claude-raw.txt": b"prior claude\n"}
        for name, data in kept.items():
            (self.logs / name).write_bytes(data)
        with open(self.logs / "clinic-rounds.lock", "a") as holder:
            fcntl.flock(holder, fcntl.LOCK_EX)             # an invented stuck round
            result = subprocess.run(["bash", str(self.rounds)], capture_output=True, text=True,
                                    env=self.env("B", "1"), timeout=30)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(self.order(), [], "a ward was read without the lock")
        for name, data in kept.items():
            self.assertEqual((self.logs / name).read_bytes(), data, name)
        lines = (self.logs / "clinic-rounds.log").read_text().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn("clinic rounds: the lock logs/clinic-rounds.lock was still held after 1 s", lines[0])
        self.assertIn("this round did not run", lines[0])
        self.assertNotIn(str(self.root), lines[0])

    def test_the_lock_is_free_again_when_a_round_ends(self):
        for tag in ("B", "C"):
            result = subprocess.run(["bash", str(self.rounds)], capture_output=True, text=True,
                                    env=self.env(tag, "1"), timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.order(), ["B start", "B end", "C start", "C end"])
        with open(self.logs / "clinic-rounds.lock", "a") as probe:
            fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)        # raises if a finished round left it held

    def test_a_bound_that_is_not_a_number_falls_back_and_the_round_runs(self):
        result = subprocess.run(["bash", str(self.rounds)], capture_output=True, text=True,
                                env=self.env("B", "soon"), timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = TOOL.read_text()
        self.assertIn('LOCK_WAIT="${SESSION_ROUNDS_LOCK_WAIT:-120}"', text)
        self.assertIn("*[!0-9]*) LOCK_WAIT=120", text)

    def test_a_lock_that_cannot_be_opened_is_a_mechanism_failure(self):
        self.logs.mkdir()
        (self.logs / "clinic-rounds.lock").mkdir()         # a folder where the lock file should be
        (self.logs / "clinic-aggregate.json").write_bytes(b"prior aggregate\n")
        result = subprocess.run(["bash", str(self.rounds)], capture_output=True, text=True,
                                env=self.env("B", "1"), timeout=30)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(self.order(), [])
        self.assertEqual((self.logs / "clinic-aggregate.json").read_bytes(), b"prior aggregate\n")
        self.assertIn("could not be taken", (self.logs / "clinic-rounds.log").read_text())


if __name__ == "__main__":
    unittest.main()
