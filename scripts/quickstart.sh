#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="376"
SKILL_SLUG="str-lean-validation-problem-interviews"
REPO_URL="https://github.com/vbc-official/str-lean-validation-problem-interviews.git"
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
  printf '  - %s: %s\n' "Target Persona & Segment" "Specific job title, company size, or consumer profile experiencing the workflow pain."
  printf '  - %s: %s\n' "Riskiest Assumption" "The single unproven hypothesis that would invalidate the business if false."
  printf '  - %s: %s\n' "Interview & Experiment Budget" "Target sample size (e.g., 15-20 interviews), ad spend cap, and timeline."
  printf '  - %s: %s\n' "Pass/Fail Threshold" "Pre-committed quantitative conversion rate or commitment metric required to proceed."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Assumption Risk Matrix with ranked test priorities"
  printf '%s\n' "2. [ ] Non-leading customer discovery interview script and synthesis log"
  printf '%s\n' "3. [ ] Smoke-test landing page or concierge experiment report with conversion metrics"
  printf '%s\n' "4. [ ] Go / Narrow / Pivot decision memo backed by verbatim buyer evidence"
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
