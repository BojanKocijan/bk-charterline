"""The thinking-modes skill keeps its six modes, the order Claude picks them
in, the mode line, thinking partner's three questions and the credit (#314)."""
from __future__ import annotations

import os, re, unittest  # noqa: E401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODES = ["thinking partner", "reverse engineer", "expert simulator",
         "opportunity hunter", "system builder", "strategic advisor"]


def skill() -> str:
    with open(os.path.join(ROOT, "skills", "thinking-modes", "SKILL.md"), encoding="utf-8") as f:
        return f.read()


def section(text: str, heading: str) -> str:
    """The text under a `##` or `###` heading, up to the next heading of any level."""
    m = re.search(rf"^#{{2,3}} {re.escape(heading)}\n(.*?)(?=^#{{2,3}} |\Z)", text, re.M | re.S)
    if not m:
        raise AssertionError(f"no section {heading!r}")
    return m.group(1)


class ThinkingModesTests(unittest.TestCase):
    def test_every_mode_has_its_section(self) -> None:
        text = skill()
        for mode in MODES:
            self.assertTrue(section(text, mode.capitalize()).strip(), mode)

    def test_the_description_names_the_modes_and_what_it_is_not_for(self) -> None:
        head = skill().split("---")[1]
        for mode in MODES:
            self.assertIn(mode, head)
        self.assertIn("Not for code", head)

    def test_the_checks_run_in_the_spec_order(self) -> None:
        checks = section(skill(), "Pick the mode")
        lines = re.findall(r"^\d\. (.+)$", checks, re.M)
        picked = [m.group(1) if (m := re.search(r":(?:\*\*)? ([a-z ]+)\.", line)) else line for line in lines]
        self.assertEqual(picked, ["use that one", "thinking partner", "strategic advisor", "reverse engineer",
                                  "system builder", "expert simulator", "opportunity hunter"])
        conditions = ["names a mode", "vague", "where they are now", "reach once", "keep reaching",
                      "how they do something now", "openings"]
        for line, condition in zip(lines, conditions):
            self.assertIn(condition, line.split("**")[1])

    def test_it_is_not_for_code(self) -> None:
        self.assertIn("writing or fixing code", section(skill(), "When to use it"))

    def test_the_reply_starts_with_the_mode(self) -> None:
        reply = section(skill(), "The reply")
        self.assertIn("first line names the mode", reply)
        self.assertIn("`Mode: strategic advisor`", reply)
        self.assertIn("The user's own format wins", reply)

    def test_thinking_partner_asks_three_questions_and_waits(self) -> None:
        text = skill()
        self.assertIn("exactly three numbered questions:", section(text, "Thinking partner"))
        self.assertIn("stop and wait", section(text, "Thinking partner"))
        self.assertIn("thinking partner doesn't wait", section(text, "The reply"))

    def test_the_idea_is_credited(self) -> None:
        self.assertTrue(skill().rstrip().endswith(
            "Based on six prompt patterns from an uncover.ai post on prompting (Instagram, December 2026)."))


if __name__ == "__main__":
    unittest.main()
