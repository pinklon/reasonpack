#!/usr/bin/env python3
"""Exercise stale selections and a restart against the same on-disk intake ledger."""
from contextlib import closing
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / "ops" / "ghostmesh-reasonpack-intake.py"
spec = importlib.util.spec_from_file_location("intake", source)
intake = importlib.util.module_from_spec(spec)
spec.loader.exec_module(intake)


class CrashDuringAcknowledgement(BaseException):
    pass


class IntakeRecoveryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.database = self.root / "intake.sqlite3"

    def test_stale_acquisition_claim_is_inert(self):
        with closing(intake.open_state(self.database)) as first, closing(intake.open_state(self.database)) as second:
            first.execute("INSERT INTO jobs(job_key,event_id,source_seq,source_url,status,created_at,updated_at) "
                          "VALUES('work','event',1,'fixture','queued','0','0')")
            first.commit()
            selections = [db.execute("SELECT * FROM jobs WHERE status='queued'").fetchone() for db in (first, second)]
            failure = subprocess.CompletedProcess([], 1, "", "fixture refusal")
            with patch.object(intake.subprocess, "run", return_value=failure) as acquire:
                for db, row in zip((first, second), selections):
                    intake.process_one(db, row, self.root / "unused", self.root, self.root / "receipts")
            acquire.assert_called_once()
            self.assertEqual(second.execute("SELECT attempts FROM jobs").fetchone()[0], 1)

    def test_interruption_after_external_effect_holds_on_reopen(self):
        effects = []
        def accept_then_interrupt(*args):
            effects.append(1)
            raise CrashDuringAcknowledgement()

        with patch.dict(os.environ, {"SLACK_BOT_TOKEN": "fixture"}, clear=True):
            with closing(intake.open_state(self.database)) as before:
                before.execute("INSERT INTO deliveries(job_key,slack_channel,slack_thread_ts,body,status,updated_at) "
                               "VALUES('work','channel','thread','fixture','pending','0')")
                before.commit()
                with patch.object(intake, "post_slack", side_effect=accept_then_interrupt):
                    with self.assertRaises(CrashDuringAcknowledgement):
                        intake.drain_deliveries(before)
            with closing(intake.open_state(self.database)) as after, patch.object(intake, "post_slack") as sender:
                self.assertEqual(intake.drain_deliveries(after), 0)
                sender.assert_not_called()
                self.assertEqual(tuple(after.execute("SELECT status,attempts FROM deliveries").fetchone()), ("sending", 1))
        self.assertEqual(effects, [1])


if __name__ == "__main__":
    unittest.main()
