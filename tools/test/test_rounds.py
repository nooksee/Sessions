#!/usr/bin/env python3
"""Static rounds wrapper and unit checks; no service or collector is run."""
import configparser
import subprocess
import unittest
from pathlib import Path

ROOM = Path(__file__).resolve().parents[2]
TOOL = ROOM / "ops/lib/scripts/rounds.sh"
UNITS = ROOM / "ops/src/units"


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

if __name__ == "__main__":
    unittest.main()
