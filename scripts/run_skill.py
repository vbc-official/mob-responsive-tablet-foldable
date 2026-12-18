#!/usr/bin/env python3
"""Python runner and input validator for mob-responsive-tablet-foldable."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "093",
  "slug": "mob-responsive-tablet-foldable",
  "title": "Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens",
  "description": "Builds adaptive mobile layouts that scale cleanly across phones, tablets, foldables, split-screen multi-window modes, and desktop-class window resizing.",
  "category": "Mobile, Desktop & Extensions",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Form Factors",
      "detail": "Phones, iPads, Android tablets, foldables (tabletop/book postures), and ChromeOS."
    },
    {
      "field": "UI Framework",
      "detail": "Jetpack Compose (WindowSizeClass), SwiftUI (horizontalSizeClass), Flutter, or React Native."
    },
    {
      "field": "Core Screen Patterns",
      "detail": "Navigation bars/rails, list-detail feeds, modals/sheets, and media players."
    },
    {
      "field": "Orientation Policy",
      "detail": "Support for unlocked orientation and multi-window resizing."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Adopt Window Size Classes and Breakpoints",
      "actions": [
        "Compute width/height window size classes dynamically on resize (Compact < 600dp, Medium 600-839dp, Expanded >= 840dp).",
        "Remove hardcoded screenOrientation=\"portrait\" locks that break tablet and foldable UX."
      ]
    },
    {
      "stepTitle": "Implement Adaptive Navigation Chrome",
      "actions": [
        "Switch from bottom navigation bar (Compact) to Navigation Rail (Medium) or permanent Drawer (Expanded).",
        "Respect safe-area insets, cutouts, and system bars across all orientations."
      ]
    },
    {
      "stepTitle": "Build Canonical List-Detail and Multi-Column Grids",
      "actions": [
        "Show single-pane navigation on Compact widths and two-pane list-detail on Medium/Expanded widths.",
        "Use adaptive grid columns (e.g., GridCells.Adaptive(minSize = 280.dp)) with max-width content containers."
      ]
    },
    {
      "stepTitle": "Handle Foldable Hinges and State Continuity",
      "actions": [
        "Use Jetpack WindowManager FoldingFeature or equivalent hinge bounds to avoid placing controls under a fold.",
        "Persist active selection and form state in ViewModel / SavedStateHandle / SceneStorage across fold transitions."
      ]
    },
    {
      "stepTitle": "Test Across Resizable Emulators and Split-Screen",
      "actions": [
        "Test 1/3, 1/2, and 2/3 split-screen sizes on iPadOS and Android Resizable Emulator.",
        "Verify touch targets, keyboard shortcuts, and hover states for external keyboards/trackpads."
      ]
    }
  ],
  "rules": [
    "Window width breakpoints: Compact < 600dp, Medium 600-839dp, Expanded >= 840dp.",
    "Keep optimal prose/form column width between 480dp and 720dp on large screens; center or split into two panes.",
    "Never query UIScreen.main.bounds or physical display metrics for layout; always use the current window/container bounds."
  ],
  "pitfalls": [
    "Checking UIDevice.current.userInterfaceIdiom == .pad and breaking iPad Split View where the app is Compact width.",
    "Locking portrait orientation on Android, causing letterboxing on tablets and Play Store large-screen warnings.",
    "Losing scroll position or resetting form inputs when a foldable opens or closes."
  ],
  "checklist": [
    "Window-size-class layout system with Compact/Medium/Expanded breakpoints.",
    "Adaptive navigation (bottom bar -> rail -> drawer) and list-detail pane implementation.",
    "State preservation across rotation, split-screen, and foldable posture changes.",
    "Verification screenshots across phone, foldable, and tablet split-screen modes."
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
