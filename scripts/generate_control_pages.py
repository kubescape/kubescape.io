#!/usr/bin/env python3
"""Generate control pages (docs/docs/controls/c-*.md) from a regolibrary checkout.

Each page is built from the control's JSON in regolibrary's controls/ directory,
the rule metadata of its rules, and the frameworks that include it, in the same
layout as the existing pages. Run scripts/generate_control_index.py afterwards to
add the pages to the control explorer.

Usage:
    scripts/generate_control_pages.py --regolibrary ../regolibrary C-0297 C-0309
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
CONTROLS_DIR = REPO_ROOT / "docs" / "docs" / "controls"


def severity(base_score: float) -> str:
    """Map a control's baseScore to the severity Kubescape reports
    (ControlSeverityToString in kubescape/opa-utils)."""
    if base_score >= 9:
        return "Critical"
    if base_score >= 7:
        return "High"
    if base_score >= 4:
        return "Medium"
    if base_score >= 1:
        return "Low"
    return "Unknown"


def load_controls(regolibrary: Path) -> dict[str, dict]:
    controls = {}
    for path in sorted((regolibrary / "controls").glob("C-*.json")):
        control = json.loads(path.read_text(encoding="utf-8"))
        controls[control["controlID"]] = control
    return controls


def load_frameworks(regolibrary: Path) -> dict[str, list[str]]:
    """Map each control ID to the names of the frameworks that include it."""
    frameworks: dict[str, list[str]] = {}
    for path in sorted((regolibrary / "frameworks").glob("*.json")):
        framework = json.loads(path.read_text(encoding="utf-8"))
        for entry in framework.get("activeControls", []):
            frameworks.setdefault(entry["controlID"], []).append(framework["name"])
    return frameworks


def load_rules(regolibrary: Path) -> dict[str, dict]:
    """Map each rule name to its metadata. A rule's directory name can differ from its name."""
    rules = {}
    for path in sorted((regolibrary / "rules").glob("*/rule.metadata.json")):
        rule = json.loads(path.read_text(encoding="utf-8"))
        rules[rule["name"]] = rule
    return rules


def related_resources(rules: list[dict]) -> list[str]:
    kinds = set()
    for rule in rules:
        for match in rule.get("match", []):
            kinds.update(resource for resource in match.get("resources", []) if resource)
    return sorted(kinds)


def example_text(control: dict, regolibrary: Path) -> str:
    """The control's example. "@path" refers to a file in the regolibrary checkout."""
    example = control.get("example") or ""
    if example.startswith("@"):
        return (regolibrary / example[1:].strip()).read_text(encoding="utf-8")
    return example


def render(control: dict, rules: list[dict], frameworks: list[str], example: str) -> str:
    lines = [f"# {control['controlID']} - {control['name']}", "", "[← Back to all controls](index.md)", "", ""]
    if any(rule.get("attributes", {}).get("hostSensorRule") == "true" for rule in rules):
        lines += ["_Run Kubescape with host sensor (see [here](../../components/host-sensor))_", ""]

    def section(title: str, body: str, level: int = 2) -> None:
        lines.extend([f"{'#' * level} {title}", "", body, ""])

    section("Framework", ", ".join(frameworks))
    section("Severity", severity(control.get("baseScore", 0)))
    section("Description of the the issue", control.get("long_description") or control.get("description", ""))
    resources = related_resources(rules)
    lines.extend(["## Related resources", ""] + ([", ".join(resources), ""] if resources else []))
    section("What does this control test", control.get("test") or control.get("description", ""))
    if control.get("manual_test"):
        section("How to check it manually", control["manual_test"])
    section("Remediation", control.get("remediation", ""))
    if control.get("impact_statement"):
        section("Impact Statement", control["impact_statement"], level=3)
    if control.get("default_value"):
        section("Default Value", control["default_value"], level=3)
    lines.extend(["## Example", ""])
    lines.extend(["```", example.rstrip("\n"), "", "```"] if example else ["No example"])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--regolibrary", type=Path, required=True, help="path to a kubescape/regolibrary checkout")
    parser.add_argument("--output-dir", type=Path, default=CONTROLS_DIR, help="where to write the pages")
    parser.add_argument("control_ids", nargs="+", help="control IDs, e.g. C-0297")
    args = parser.parse_args()

    controls = load_controls(args.regolibrary)
    frameworks = load_frameworks(args.regolibrary)
    all_rules = load_rules(args.regolibrary)
    for control_id in args.control_ids:
        control = controls.get(control_id.upper())
        if control is None:
            print(f"{control_id}: not found in {args.regolibrary / 'controls'}", file=sys.stderr)
            return 1
        missing = [name for name in control.get("rulesNames", []) if name not in all_rules]
        if missing:
            print(f"{control_id}: rules not found: {', '.join(missing)}", file=sys.stderr)
            return 1
        rules = [all_rules[name] for name in control.get("rulesNames", [])]
        page = args.output_dir / f"{control['controlID'].lower()}.md"
        example = example_text(control, args.regolibrary)
        page.write_text(render(control, rules, frameworks.get(control["controlID"], []), example), encoding="utf-8")
        print(f"wrote {page.relative_to(REPO_ROOT) if page.is_relative_to(REPO_ROOT) else page}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
