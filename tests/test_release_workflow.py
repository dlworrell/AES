"""Offline regression tests for the release workflow's check-run filter."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "release.yml"
CHECK_RUNS_FILTER = re.compile(
    r'(?m)^[ ]+runs=\$\(gh api --paginate "[^"\n]*/check-runs\?[^"\n]+"[ ]*\\\n'
    r"[ ]+--jq '([^']+)'\)"
)


def check(name, details_url, *, status="completed", conclusion="success"):
    return {"name": name, "details_url": details_url, "status": status, "conclusion": conclusion}


def action_run(run_id):
    return f"https://github.com/example/repo/actions/runs/{run_id}/job/99"


class ReleaseWorkflowTests(unittest.TestCase):
    def run_filter(self, rows):
        jq = shutil.which("jq")
        self.assertIsNotNone(jq, "jq must be on PATH for the release gate tests")
        # Execute the actual inline filter, not a copy that could drift.
        programs = CHECK_RUNS_FILTER.findall(WORKFLOW.read_text(encoding="utf-8"))
        self.assertEqual(len(programs), 1, "Could not find the actual check-run filter")
        return subprocess.run(
            [jq, "-r", programs[0]],
            input=json.dumps({"check_runs": rows}),
            env={"RELEASE_RUNS": " 111 123 "},
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
        ).stdout.splitlines()

    def test_refused_and_current_release_do_not_block_an_unrelated_ci_run(self):
        rows = [
            check("prior refused release", action_run(123), conclusion="failure"),
            check("current release", action_run(111), status="in_progress", conclusion=None),
            check("unrelated CI", action_run(456)),
        ]
        self.assertEqual(self.run_filter(rows), ["unrelated CI\tcompleted\tsuccess"])

    def test_run_id_prefix_is_not_an_exact_match(self):
        row = check("unrelated Actions failure", action_run(12), conclusion="failure")
        self.assertEqual(self.run_filter([row]), ["unrelated Actions failure\tcompleted\tfailure"])

    def test_check_without_details_url_remains_visible(self):
        row = check("unlinked check", None, status="queued", conclusion=None)
        self.assertEqual(self.run_filter([row]), ["unlinked check\tqueued\t"])

    def test_external_check_remains_visible(self):
        row = check("external check", "https://ci.example/check/7", conclusion="failure")
        self.assertEqual(self.run_filter([row]), ["external check\tcompleted\tfailure"])


if __name__ == "__main__":
    unittest.main()
