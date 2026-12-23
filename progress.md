# AI Security Architect: Progress Tracker

**Owner:** Balvant Biradar
**Plan start:** Dec 2026 | **Plan end:** Nov 2027
**Last updated:** 2026-12-22

> How to use: paste this file at the start of each chat (or keep it in Project knowledge). At the end of each session, replace it with the updated version Claude gives you. Keep it out of your public repo.

---

## Current status

- **Current week:** 4 of 52 (Month 1 deliverable done, theory items pending)
- **Current month focus:** Month 1 wrap-up, then Month 2 (CI/CD, Terraform, ML basics)
- **On track?** Yes (Weeks 1-3 complete, Week 4 deliverable complete)
- **Hours studied this week:** __ / 8-10 (update)
- **Streak (weeks hitting target):** unverified, update with real hours

## Next 3 actions
1. Week 4 theory: Hugging Face LLM Course ch. 1-2 (verify link), 3Blue1Brown neural network videos
2. Week 5: GitHub Actions workflow that runs the WAF log parser on every push
3. LinkedIn leftovers: profile photo, exact Palo Alto cert entry (title, date, valid to Dec 2028)

## Wins to add to resume and LinkedIn
- 2026-12-22: LinkedIn headline, summary, and LTM role description updated

## Plan changes
- Applied: LinkedIn employer name fix (TSYS Card Tech vs Global Payments) deferred until job search starts. Do not remind.
---

## Monthly roadmap

| Month | Focus | Deliverable | Status |
|---|---|---|---|
| 1 | Python and LLM foundations | Prompt-test script with JSON report | Done (theory items pending) |
| 2 | CI/CD, Terraform, ML basics | GitHub Actions pipeline with security gates | Not started |
| 3 | AI threat landscape | LLM red-team report | Not started |
| 4 | Secure RAG app (Portfolio 1) | Deployed app, README, architecture diagram | Not started |
| 5 | CompTIA SecAI+ (or CISSP, decision pending) | Exam passed | Not started |
| 6 | AZ-500 study | Labs completed | Not started |
| 7 | AZ-500 exam, AI runtime protection | Exam passed, comparison matrix | Not started |
| 8 | Threat model and governance (Portfolios 2, 3) | Threat model, FinTech AI playbook | Not started |
| 9 | Agents and MCP security | Secured agent, blog post | Not started |
| 10 | SC-100 | Exam passed | Not started |
| 11 | Visibility and interview prep | Resume, 2 blog posts, mock interviews | Not started |
| 12 | Job transition | Offers, negotiation | Not started |

---

## Weekly log

### Week 1 (Dec 2026)
- **Planned:** GitHub repo, Python setup, Kaggle Python start, LinkedIn headline
- **Completed:** repo ai-security-lab, commits, branch, PR #1 merged, Python and VS Code set up, hello.py
- **Hours:** not recorded
- **Blockers:** Git not recognized (fixed by restarting VS Code)
- **What I learned:** Git workflow (add, commit, push, branch, PR)
- **Quiz score:** Git 4/4
- **Deliverable link:** https://github.com/aisec2027/ai-security-lab

### Week 2 (Dec 2026)
- **Planned:** Python basics, WAF log parser script
- **Completed:** Kaggle Learn Python (7 lessons), file reading, split, dictionaries, functions, malformed-line handling, JSON report, README
- **Hours:** not recorded
- **Blockers:** Kaggle course lacked file handling and security context, so taught via the project
- **What I learned:** with open, split, dict counting, return tuples, JSON output, reading tracebacks
- **Quiz score:** Python quiz score not reported
- **Deliverable link:** repo folder Python_Practice

### Week 3 (Dec 2026)
- **Planned:** LLM call from Python, key in .env, Karpathy video
- **Completed:** Gemini API call (Google AI Studio free tier), key in .env (verified gitignored), model name via GEMINI_MODEL env var, API error handling, Karpathy "Intro to LLMs"
- **Hours:** not recorded
- **Blockers:** retired model (404), import path error, intermittent 503/429
- **What I learned:** config over code, reading error codes, LLM basics (next-token prediction, pretraining vs fine-tuning, hallucination, prompt injection root cause)
- **Quiz score:** LLM basics 4/4
- **Deliverable link:** repo folder LLM_Practice

### Week 4 (Dec 2026)
- **Planned:** prompt test script with JSON report, Hugging Face ch. 1-2, 3Blue1Brown
- **Completed:** prompts.json, run_tests.py with retry and backoff, report.json, README
- **Pending:** Hugging Face ch. 1-2, 3Blue1Brown
- **Hours:** not recorded
- **Blockers:** 503 overload, then 429 quota; fixed by switching model in .env
- **What I learned:** retry with exponential backoff only for 429/503, recording errors per test, no system prompt means nothing to protect, one run is not a finding
- **Quiz score:** n/a
- **Deliverable link:** repo folder LLM_Practice

---

## Certifications

| Certification | Target date | Booked? | Exam date | Result | Cost |
|---|---|---|---|---|---|
| CompTIA SecAI+ (vs CISSP, decide first) | Month 5 | No | | | |
| AZ-500 | Month 7 | No | | | |
| SC-100 | Month 10 | No | | | |
| Optional: CAISP or SANS SEC545 | Month 12+ | No | | | |

Practice exam scores:
- (date, exam, score, weak domains)

---

## Portfolio

| Artifact | Link | Status | Notes |
|---|---|---|---|
| Mini-project: WAF log parser | github.com/aisec2027/ai-security-lab (Python_Practice) | Done | Fixed 6-field format, JSON report |
| Mini-project: LLM prompt test runner | github.com/aisec2027/ai-security-lab (LLM_Practice) | Done | Gemini, retry/backoff, JSON report, no scoring yet |
| Portfolio 1: Secure Enterprise RAG | | Not started | |
| Portfolio 2: AI Threat Model and Control Matrix | | Not started | |
| Portfolio 3: FinTech AI Risk, Governance and IR Playbook | | Not started | |
| Blog post 1 | | Not started | |
| Blog post 2 | | Not started | |
| Blog post 3 | | Not started | |
| Blog post 4 | | Not started | |

---

## Skills self-rating (1-5)

| Skill | Dec 2026 | Mar 2027 | Jun 2027 | Sep 2027 | Nov 2027 |
|---|---|---|---|---|---|
| Python scripting | 2 | | | | |
| LLM and RAG concepts | 1 | | | | |
| CI/CD and Terraform | 2 | | | | |
| OWASP LLM Top 10 and MITRE ATLAS | 1 | | | | |
| AI red-teaming tools | 1 | | | | |
| Azure security and AI services | 3 | | | | |
| AI runtime protection (gateways, guardrails) | 2 | | | | |
| Threat modeling for AI | 1 | | | | |
| AI governance (NIST AI RMF, ISO 42001) | 1 | | | | |
| Agent and MCP security | 1 | | | | |
| Architecture interviews | 1 | | | | |

---

## Weak topics (revisit these)

- Retry and backoff: confirm understanding (open question: does ask() retry on a 404, and why not?)
- Python quiz scores were never reported; run a quick quiz on functions and JSON

## Quiz and flashcard history

- 2026-12-18, Git basics: 4/4
- 2026-12-21, LLM basics (Karpathy): 4/4
- Python quizzes: scores not reported

## Plan changes

- Proposed, not applied: decide SecAI+ vs CISSP before Month 5 (verify first); add AWS AI security track (Months 7-8); deeper ISO 42001 (Month 8); start design decision log at LTM (Month 3). Run /replan to apply.
- Applied: Python taught through the log-parser project because Kaggle lacked file handling.
- Applied: Gemini free tier chosen for LLM practice (model name in .env). Muse app tokens are app-only, not API credits, so not used.

## Wins to add to resume and LinkedIn

- 2026-12-20: Built a Python WAF log parser (counts blocks by rule, skips malformed lines, JSON report), published on GitHub
- 2026-12-22: Built an LLM prompt-testing harness (JSON test cases, retry with backoff, per-test error recording, keys kept out of source control), published on GitHub

## Career and job search

- **Target roles:** AI Security Engineer, Cloud Security Architect, AI Security Architect
- **Target employers:** (GCCs, banks, FinTech, product companies, vendors)
- **Applications sent:**
- **Interviews done:**
- **Offers:**
- **Salary notes (with source and date):**

## Monthly check

- Did I ship the month's deliverable? Yes (Month 1)
- Can I explain this month's topic in 5 minutes?
- Am I more than 2 weeks behind? If yes, ask Claude to run `/replan`.
- Did I run `/whatschanged` this month?