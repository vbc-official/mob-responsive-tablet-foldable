#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
