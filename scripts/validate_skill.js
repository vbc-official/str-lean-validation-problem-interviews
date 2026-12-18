#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
