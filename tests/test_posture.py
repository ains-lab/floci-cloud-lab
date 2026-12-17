from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

SERIES = Path(__file__).resolve().parents[1] / 'static/labs/series'


class PostureExercise(unittest.TestCase):
    def test_report_and_missing_recheck(self):
        script = SERIES / '79-posture.py'
        data = SERIES / '79-sample.json'
        self.assertTrue(script.is_file() and data.is_file(), 'missing downloadable exercise')
        run = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=True)
        self.assertIn('coverage=3/4; checked_without_open_vulnerabilities=2; unassessed=1', run.stdout)
        self.assertIn('V-01 CLOSED due=2026-06-08', run.stdout)
        self.assertIn('V-02 OPEN_OVERDUE due=2026-06-09', run.stdout)
        self.assertIn('closed=1; open=1; open_overdue=1', run.stdout)
        sample = json.loads(data.read_text())
        with tempfile.TemporaryDirectory() as tmp:
            other = Path(tmp) / 'sample.json'
            sample['tickets'][0]['recheck'] = None
            other.write_text(json.dumps(sample))
            run = subprocess.run([sys.executable, str(script), str(other)], capture_output=True, text=True, check=True)
            self.assertIn('V-01 OPEN_OVERDUE', run.stdout)
            self.assertIn('closed=0; open=2; open_overdue=2', run.stdout)
