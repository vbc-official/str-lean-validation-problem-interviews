# Lean Startup Problem Validation and Smoke-Test Experiments (Kiểm chứng vấn đề theo Lean Startup và thử nghiệm Smoke Test tinh gọn)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-lean-validation-problem-interviews` | **License:** MIT

- **EN:** Designs and evaluates Mom-Test style customer discovery interviews and low-cost smoke-test experiments to validate acute problem demand before writing production code.
- **VI:** **Kiểm chứng vấn đề theo Lean Startup và thử nghiệm Smoke Test tinh gọn** - Thiết kế và đánh giá phỏng vấn khám phá khách hàng theo phong cách Mom Test cùng thử nghiệm smoke test chi phí thấp để xác thực nhu cầu cấp bách trước khi lập trình sản phẩm.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Lean Startup Problem Validation and Smoke-Test Experiments** (**Kiểm chứng vấn đề theo Lean Startup và thử nghiệm Smoke Test tinh gọn**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Testing a new startup idea, product line, or feature expansion before committing engineering sprints.
- Diagnosing why early prototypes fail to convert signups into active or paying users.
- Gathering empirical willingness-to-pay evidence to support a pre-seed pitch or internal product bet.

**Sample Prompts (EN / VI):**
- *"Use `str-lean-validation-problem-interviews` to execute Lean Startup Problem Validation and Smoke-Test Experiments for my current project."*
- *"Áp dụng skill `str-lean-validation-problem-interviews` (Kiểm chứng vấn đề theo Lean Startup và thử nghiệm Smoke Test tinh gọn) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Lean Startup Problem Validation and Smoke-Test Experiments."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Ask about past behavior, actual workflows, and money already spent rather than hypothetical future interest.
- Separate problem validation from solution pitching until the customer confirms the pain is urgent and frequent.
- Require an observable commitment signal (deposit, LOI, waitlist referral, or scheduled follow-up) to count a test as passed.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Persona & Segment** | Specific job title, company size, or consumer profile experiencing the workflow pain. |
| **Riskiest Assumption** | The single unproven hypothesis that would invalidate the business if false. |
| **Interview & Experiment Budget** | Target sample size (e.g., 15-20 interviews), ad spend cap, and timeline. |
| **Pass/Fail Threshold** | Pre-committed quantitative conversion rate or commitment metric required to proceed. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Persona & Segment": "<Specific job title, company size, or consumer pr>",
  "Riskiest Assumption": "<The single unproven hypothesis that would invali>",
  "Interview & Experiment Budget": "<Target sample size (e.g., 15-20 interviews), ad >",
  "Pass/Fail Threshold": "<Pre-committed quantitative conversion rate or co>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Map and Rank Riskiest Assumptions
  - List desirability, viability, and feasibility assumptions on a 2x2 matrix of impact versus uncertainty.
  - Select the top high-impact, high-uncertainty assumption to test first without building software.

### Step 2: Write Non-Leading Discovery Scripts
  - Draft open-ended questions focused on the last time the interviewee encountered the problem and how they solved it.
  - Remove any mention of your proposed product or leading questions such as 'Would you use an app that...'.

### Step 3: Conduct Structured Problem Interviews
  - Run 15-20 recorded 20-minute interviews with target buyers and log exact quotes, workarounds, and current tool spend.
  - Tag each interview by pain severity (hair-on-fire, moderate, or latent) and budget ownership.

### Step 4: Launch Smoke-Test or Concierge MVP
  - Deploy a single-page value proposition test, fake-door click test, or manual concierge delivery for 5-10 prospects.
  - Track real commitment actions such as pre-order deposits, paid pilots, or calendar bookings rather than email likes.

### Step 5: Score Evidence Against Pre-Set Gate
  - Compare observed interview pain frequency and smoke-test conversion rates against the pre-committed threshold.
  - Document a clear proceed, narrow-segment, or pivot decision with supporting verbatim evidence.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Problem Validation Gate: >= 60% of interviewed target buyers actively spent time or money trying to solve the problem in the past 90 days.
- Smoke-Test Conversion Rate = (Qualified Commitment Actions / Unique Target Visitors) * 100.
- Never pitch the solution in the first 15 minutes of a problem discovery interview.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Asking friends or polite prospects 'Do you like this idea?' and mistaking compliments for market demand.
- [!] Building a full MVP for 3 months before verifying that buyers can even be reached or feel urgent pain.
- [!] Moving the goalpost after a failed smoke test instead of honoring the pre-set kill criteria.

### Verification Checklist
- [ ] Assumption Risk Matrix with ranked test priorities
- [ ] Non-leading customer discovery interview script and synthesis log
- [ ] Smoke-test landing page or concierge experiment report with conversion metrics
- [ ] Go / Narrow / Pivot decision memo backed by verbatim buyer evidence

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-lean-validation-problem-interviews.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-lean-validation-problem-interviews` (Windows) or `~/.gemini/config/plugins/str-lean-validation-problem-interviews` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-lean-validation-problem-interviews/` into `.agents/skills/str-lean-validation-problem-interviews` or `.claude/skills/str-lean-validation-problem-interviews`.

### Repository Layout / Cấu trúc tệp
```text
str-lean-validation-problem-interviews/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-lean-validation-problem-interviews/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
