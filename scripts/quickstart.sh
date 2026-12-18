#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="093"
SKILL_SLUG="mob-responsive-tablet-foldable"
REPO_URL="https://github.com/vbc-official/mob-responsive-tablet-foldable.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Form Factors" "Phones, iPads, Android tablets, foldables (tabletop/book postures), and ChromeOS."
  printf '  - %s: %s\n' "UI Framework" "Jetpack Compose (WindowSizeClass), SwiftUI (horizontalSizeClass), Flutter, or React Native."
  printf '  - %s: %s\n' "Core Screen Patterns" "Navigation bars/rails, list-detail feeds, modals/sheets, and media players."
  printf '  - %s: %s\n' "Orientation Policy" "Support for unlocked orientation and multi-window resizing."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Window-size-class layout system with Compact/Medium/Expanded breakpoints."
  printf '%s\n' "2. [ ] Adaptive navigation (bottom bar -> rail -> drawer) and list-detail pane implementation."
  printf '%s\n' "3. [ ] State preservation across rotation, split-screen, and foldable posture changes."
  printf '%s\n' "4. [ ] Verification screenshots across phone, foldable, and tablet split-screen modes."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
