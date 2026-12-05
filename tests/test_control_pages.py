"""Unit tests for the control page generator."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_control_pages.py"


class ControlPageGeneratorTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.regolibrary = self.root / "regolibrary"
        self.output = self.root / "pages"
        self.output.mkdir()
        for sub in ("controls/examples", "frameworks", "rules/workload-rule-dir", "rules/host-rule"):
            (self.regolibrary / sub).mkdir(parents=True)

    def write_json(self, relative: str, data: dict):
        (self.regolibrary / relative).write_text(json.dumps(data), encoding="utf-8")

    def run_script(self, *control_ids: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--regolibrary", str(self.regolibrary), "--output-dir", str(self.output), *control_ids],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_workload_control_page(self):
        self.write_json("controls/C-0900-workload.json", {
            "controlID": "C-0900",
            "name": "Workload control",
            "description": "Short description.",
            "long_description": "Long description.",
            "test": "What the rule checks.",
            "remediation": "Fix it.",
            "example": "@controls/examples/c900.yaml",
            "rulesNames": ["workload-rule"],
            "baseScore": 7,
        })
        (self.regolibrary / "controls/examples/c900.yaml").write_text("kind: Pod\n", encoding="utf-8")
        # The directory name differs from the rule name, as some regolibrary rules do.
        self.write_json("rules/workload-rule-dir/rule.metadata.json", {
            "name": "workload-rule",
            "match": [{"resources": ["Pod", "Deployment"]}, {"resources": ["Pod"]}],
        })
        self.write_json("frameworks/b.json", {"name": "FrameworkB", "activeControls": [{"controlID": "C-0900"}]})
        self.write_json("frameworks/a.json", {"name": "FrameworkA", "activeControls": [{"controlID": "C-0900"}]})

        result = self.run_script("c-0900")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            (self.output / "c-0900.md").read_text(encoding="utf-8"),
            "# C-0900 - Workload control\n\n"
            "[← Back to all controls](index.md)\n\n\n"
            "## Framework\n\nFrameworkA, FrameworkB\n\n"
            "## Severity\n\nHigh\n\n"
            "## Description of the the issue\n\nLong description.\n\n"
            "## Related resources\n\nDeployment, Pod\n\n"
            "## What does this control test\n\nWhat the rule checks.\n\n"
            "## Remediation\n\nFix it.\n\n"
            "## Example\n\n```\nkind: Pod\n\n```\n",
        )

    def test_host_sensor_control_page(self):
        self.write_json("controls/C-0901-host.json", {
            "controlID": "C-0901",
            "name": "Host control",
            "description": "Checks a kubelet flag.",
            "long_description": "Long description.",
            "manual_test": "Look at the flag.",
            "remediation": "Set the flag.",
            "impact_statement": "Some impact.",
            "default_value": "Not set.",
            "rulesNames": ["host-rule"],
            "baseScore": 2,
        })
        self.write_json("rules/host-rule/rule.metadata.json", {
            "name": "host-rule",
            "attributes": {"hostSensorRule": "true"},
            "match": [{"resources": []}],
        })

        result = self.run_script("C-0901")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            (self.output / "c-0901.md").read_text(encoding="utf-8"),
            "# C-0901 - Host control\n\n"
            "[← Back to all controls](index.md)\n\n\n"
            "_Run Kubescape with host sensor (see [here](../../components/host-sensor))_\n\n"
            "## Framework\n\n\n\n"
            "## Severity\n\nLow\n\n"
            "## Description of the the issue\n\nLong description.\n\n"
            "## Related resources\n\n"
            "## What does this control test\n\nChecks a kubelet flag.\n\n"
            "## How to check it manually\n\nLook at the flag.\n\n"
            "## Remediation\n\nSet the flag.\n\n"
            "### Impact Statement\n\nSome impact.\n\n"
            "### Default Value\n\nNot set.\n\n"
            "## Example\n\nNo example\n",
        )

    def test_unknown_control_fails(self):
        result = self.run_script("C-0999")

        self.assertEqual(result.returncode, 1)
        self.assertIn("C-0999: not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
