#!/usr/bin/env python3
"""Python runner and input validator for str-lean-validation-problem-interviews."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "376",
  "slug": "str-lean-validation-problem-interviews",
  "title": "Lean Startup Problem Validation and Smoke-Test Experiments",
  "description": "Designs and evaluates Mom-Test style customer discovery interviews and low-cost smoke-test experiments to validate acute problem demand before writing production code.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Persona & Segment",
      "detail": "Specific job title, company size, or consumer profile experiencing the workflow pain."
    },
    {
      "field": "Riskiest Assumption",
      "detail": "The single unproven hypothesis that would invalidate the business if false."
    },
    {
      "field": "Interview & Experiment Budget",
      "detail": "Target sample size (e.g., 15-20 interviews), ad spend cap, and timeline."
    },
    {
      "field": "Pass/Fail Threshold",
      "detail": "Pre-committed quantitative conversion rate or commitment metric required to proceed."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Map and Rank Riskiest Assumptions",
      "actions": [
        "List desirability, viability, and feasibility assumptions on a 2x2 matrix of impact versus uncertainty.",
        "Select the top high-impact, high-uncertainty assumption to test first without building software."
      ]
    },
    {
      "stepTitle": "Write Non-Leading Discovery Scripts",
      "actions": [
        "Draft open-ended questions focused on the last time the interviewee encountered the problem and how they solved it.",
        "Remove any mention of your proposed product or leading questions such as 'Would you use an app that...'."
      ]
    },
    {
      "stepTitle": "Conduct Structured Problem Interviews",
      "actions": [
        "Run 15-20 recorded 20-minute interviews with target buyers and log exact quotes, workarounds, and current tool spend.",
        "Tag each interview by pain severity (hair-on-fire, moderate, or latent) and budget ownership."
      ]
    },
    {
      "stepTitle": "Launch Smoke-Test or Concierge MVP",
      "actions": [
        "Deploy a single-page value proposition test, fake-door click test, or manual concierge delivery for 5-10 prospects.",
        "Track real commitment actions such as pre-order deposits, paid pilots, or calendar bookings rather than email likes."
      ]
    },
    {
      "stepTitle": "Score Evidence Against Pre-Set Gate",
      "actions": [
        "Compare observed interview pain frequency and smoke-test conversion rates against the pre-committed threshold.",
        "Document a clear proceed, narrow-segment, or pivot decision with supporting verbatim evidence."
      ]
    }
  ],
  "rules": [
    "Problem Validation Gate: >= 60% of interviewed target buyers actively spent time or money trying to solve the problem in the past 90 days.",
    "Smoke-Test Conversion Rate = (Qualified Commitment Actions / Unique Target Visitors) * 100.",
    "Never pitch the solution in the first 15 minutes of a problem discovery interview."
  ],
  "pitfalls": [
    "Asking friends or polite prospects 'Do you like this idea?' and mistaking compliments for market demand.",
    "Building a full MVP for 3 months before verifying that buyers can even be reached or feel urgent pain.",
    "Moving the goalpost after a failed smoke test instead of honoring the pre-set kill criteria."
  ],
  "checklist": [
    "Assumption Risk Matrix with ranked test priorities",
    "Non-leading customer discovery interview script and synthesis log",
    "Smoke-test landing page or concierge experiment report with conversion metrics",
    "Go / Narrow / Pivot decision memo backed by verbatim buyer evidence"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
