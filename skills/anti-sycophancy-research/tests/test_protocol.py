import re
import unittest
from pathlib import Path


class ProtocolTests(unittest.TestCase):
    """Check the gates and input boundary stated in the Markdown protocol."""

    def setUp(self):
        skill = Path(__file__).resolve().parents[1] / "SKILL.md"
        _, self.audit, self.output = re.split(
            r"(?m)^## [45]\. .+\n", skill.read_text(encoding="utf-8")
        )

    def test_audit_handoff_precedes_synthesis(self):
        audit_criterion = self.audit.split("*Completion criterion:*", 1)[1].lower()
        output_criterion = self.output.split("*Completion criterion:*", 1)[1].lower()

        self.assertNotIn("final synthesis", audit_criterion)
        self.assertIn("returns the audit findings or identifies the topic", audit_criterion)
        self.assertIn("audit", output_criterion)

    def test_blind_dissenter_receives_no_hypothesis_mapping(self):
        instructions = self.audit.split("Instruct the dissenter to:", 1)[1]
        dissenter_tasks = instructions.strip().split("\n\n", 1)[0]

        self.assertNotRegex(dissenter_tasks, r"\bH[01]\b")


if __name__ == "__main__":
    unittest.main()
