# Capstone Retrospective — Phishing URL Scanner

Every metric, decision, and claim in this retrospective traces directly to artifacts committed in this repository (`docs/charter.md`, `docs/requirements.md`, `docs/hours-log.csv`, `docs/adr/`, `docs/defect-log.md`, `docs/backlog.md`, `docs/test-results.md`, and `CHANGELOG.md`).

---

## 1. What I set out to build

In Week 1 (`docs/charter.md`, started `2026-08-24`), I set out to build a web-based security tool that inspects suspicious links using the VirusTotal API and translates raw technical threat intelligence into a plain-English "safe" or "unsafe" verdict for everyday corporate employees, while adhering to a strict $0.00 hosting/API budget, a 15-hour weekly capacity cap (240 total budgeted hours), and industry-standard documentation so a stranger could clone, run, and inherit the system cleanly.

**What I actually shipped:** A stateless, zero-persistence FastAPI and vanilla HTML/JS web application and REST API (`v1.0.1`, commit `a445b8227ad752b4b2114d33190d67dce47d52c1`) covering all 17 Must functional and non-functional requirements with SSRF network isolation, deterministic offline mock support, `71/71` passing automated tests, and verified clean-machine setup in `4.79` minutes (`docs/test-results.md`).

## 2. The numbers

| | Planned | Actual | Delta |
|---|---:|---:|---:|
| Total hours | 240.00 (charter) / 203.00 (task estimates) | 213.50 | -26.50 vs. charter (+10.50 vs. task estimates) |
| Hours in construction (Weeks 9–12) | 65.25 | 67.25 | +2.00 (+3.1%) |
| Requirements: Must / Should / Could | 17 / 2 / 0 | 17 / 0 / 0 | -2 Shoulds deferred (`FR-EVAL-03`, `FR-SYS-02`) |
| Musts shipped and passing | 17 | 17 | 0 open Musts |
| Defects logged / open at submission | 8 logged | 2 open Minor/Trivial (`DEF-004`, `DEF-008`) | 6 fixed (`DEF-001`–`003`, `DEF-005`–`007`); 0 Critical/Major open |
| Largest single-task estimate error | 1.50 hrs (`2026-11-30`, Week 15 Rep 6) | 3.00 hrs | +1.50 hrs (2.00x) |

*Note: All figures are reconciled directly against `docs/hours-log.csv` (83 entries totaling 213.50 actual hours vs. 203.00 task-estimated hours), `docs/requirements.md`, and `docs/defect-log.md`.*

## 3. Estimate versus actual

Three worst single estimates from `docs/hours-log.csv`:

1. **Live Demo Script, URL Fixtures & Cold Dry-Run (`2026-11-30`, Week 15 Rep 6 — Demo Readiness):** Planned **1.50 hrs**, Actual **3.00 hrs** (**+1.50 hrs / 2.00x**). Building deterministic URL fixtures (`demo-fixtures.txt`), writing automated API boundary probe scripts (`run_demo_probes.py`), and executing a cold timed run against `src/static/index.html` doubled the estimate once edge-case responses were verified.
2. **Fallback Video Recording, Timed Rehearsals & Human Dress Rehearsal (`2026-12-02`, Week 15 Reps 7, 10, 11 — Presentation Delivery):** Planned **3.00 hrs**, Actual **4.50 hrs** (**+1.50 hrs / 1.50x**). Recording an offline-verified 4:39 fallback video, logging three timed rehearsals in `rehearsal-log.csv` (`pace.py` drift analysis), conducting a live 30-minute dress rehearsal with Q&A, and exporting `deck.pptx`/`deck.pdf` introduced retake and export overhead.
3. **Definition of Done, 4-Pass Code Review & Self-PR (`2026-10-20`, Week 9 Reps 3–5 — `NFR-MNT-01`):** Planned **1.25 hrs**, Actual **2.50 hrs** (**+1.25 hrs / 2.00x**). Executing four distinct line-by-line review passes and logging diff comments on PR #1 surfaced validation and error-handling gaps (`DEF-001`–`DEF-003`) that had to be documented before merge.

> **Estimation Rule:** Whenever a task pairs technical artifact creation with live verification, timed rehearsal, or multi-pass review, **multiply the initial build estimate by 1.75x** (adding at least **+45 minutes** per rehearsal or review cycle).

## 4. The decision I would make differently

**Decision:** Adopting a two-path setup experience in `README.md` (`ADR-0006` context, prior to `2026-11-18`) that defaulted new users to registering for a live VirusTotal API key while leaving the offline mock mode (`VIRUSTOTAL_API_KEY=YourVirusTotalAPIKeyHere`) buried rather than making a single scripted/mock-first setup path the canonical quickstart from Week 9 onward.

- **What I knew at the time:** In Week 5 (`ADR-0004`, `2026-09-22`), VirusTotal v3 was selected as the sole external threat-intelligence provider (`FR-SYS-01`), and during Construction (Weeks 9–12) I already had a personal API key in my local `.env`, so "copy `.env.example` and paste your key" felt obvious to me as the author.
- **What I know now:** A stranger or grader cloning the repository does not want to create a third-party account just to verify that the server boots and passes tests (`docs/submission-checklist.md` clean-clone audit on `2026-12-03` and the Week 16 Rep 4 hostile `README.md` read). Furthermore, maintaining manual `.env` examples without an automated secret-history gate let a real 64-character hex API key slip into early commit `b1a91d2c` before `cbfa3bd1` replaced it, requiring a full `git filter-branch` history scrub and key rotation in Week 16 Rep 6.
- **What I would do instead:** Enforce `ADR-0006` (single scripted setup path with `VIRUSTOTAL_API_KEY=YourVirusTotalAPIKeyHere` working out of the box) and add a pre-commit regex check for 64-hex strings in Week 9 before writing feature endpoints. That single change would have eliminated three documentation blockers (`ISSUE-DOC-01` through `ISSUE-DOC-03`), cut Week 16 remediation time, and prevented the historical secret leak entirely.

## 5. The same 240 hours, spent better

| Take hours from | Hours | Give them to | Why |
|---|---:|---|---|
| Unallocated charter buffer (`240.00` budgeted vs. `213.50` logged in `docs/hours-log.csv`) | 4.00 | Week 9 Setup & Security Hygiene (`ADR-0006` & pre-commit secret check) | Prevents historical 64-hex key commit `b1a91d2c` (scrubbed in Week 16 Rep 6) and eliminates `ISSUE-DOC-01`–`03` before `v1.0.0`. |
| Week 15 Presentation & Rehearsal overruns (`2026-11-23` through `2026-12-02`, +4.25 hrs over estimate) | 3.00 | Week 11–12 Frontend & Observability Polish (`DEF-004` latency middleware & `DEF-008` UTC timestamp) | Time-boxing demo script and slide rehearsals earlier frees 3.00 hrs to close the last two minor open defects (`DEF-004`, `DEF-008`). |
| Redundant scratch/course log maintenance (`docs/week-13-reps-log.md`, `docs/week-14-reps-log.md`, duplicate `docs/CHANGELOG.md` removed in `v1.0.1`) | 2.00 | Week 13 Clean-Clone Rehearsal (`docs/submission-checklist.md`) | Writing directly into canonical `docs/` files instead of temporary week logs avoids duplicate cleanup and catches clean-clone `README.md` gaps two weeks earlier. |

## 6. What did not get done, and what it would take

| ID | What it is | Priority | State today | Remaining effort | Where the plan lives |
|---|---|---|---|---:|---|
| `FR-EVAL-03` (`B-01` / `KI-001`) | Recursive HTTP `301`/`302` redirect unshortening for shortened URLs (`bit.ly`, `tinyurl.com`) | Should (`CR-003`) | Deferred; scanner evaluates the shortener domain directly with documented workaround | 4.0 hrs | `docs/backlog.md` §2 (`B-01`) |
| `FR-SYS-02` (`B-04`) | Optional server-side audit log file persistence | Should (`CR-005`) | Deferred; zero-byte disk persistence enforced per privacy constraint `CON-04` | 5.0 hrs | `docs/backlog.md` §5 (`B-04`) |
| `DEF-004` | `latency_ms` metric includes client body-transfer lag instead of pure server execution time | Minor (`S3` / `P3`) | Open with documented workaround; scan verdict accuracy unaffected | 1.5 hrs | `docs/defect-log.md` (`DEF-004`) |
| `DEF-008` | Completion timestamp displays local server time instead of UTC ISO-8601 | Trivial (`S4` / `P4`) | Open with documented workaround | 0.5 hrs | `docs/defect-log.md` (`DEF-008`) |
| `ISSUE-DOC-04` | `GET /favicon.ico` logs `404 Not Found` in Uvicorn console | Low (`good-first-issue`) | Open; assigned as successor Week 1 starter task | 1.0 hrs | `docs/backlog.md` §1 & `docs/handoff.md` §2 |

*All 17 Must functional and non-functional requirements (`FR-INP-01..04`, `FR-EVAL-01..02`, `FR-EVAL-04`, `FR-UI-01..02`, `FR-ACT-01`, `FR-API-01..02`, `FR-SYS-01`, `NFR-SEC-01..02`, `NFR-REL-01`, `NFR-ACC-01..05`, `NFR-PERF-01`, `NFR-MNT-01`, and `CON-01..04`) are complete and passing (`71/71` tests).*

## 7. What the process taught me

1. **Bottom-up scope cuts protect schedule integrity:** Cutting `URLScan.io` in Week 2 (`2026-08-31` in `docs/hours-log.csv`, saving 12 planned hours) and deferring `FR-EVAL-03` (`CR-003`) and `FR-SYS-02` (`CR-005`) kept Construction within **3.1%** of plan (`67.25` actual vs. `65.25` planned hours).
2. **A clean-clone test reveals blind spots that local tests cannot catch:** Running `pytest` in an existing development directory hides missing `.env` defaults, unpinned dependencies, and ambiguous `README.md` instructions—whereas watching an independent tester (`Jacob`, `2026-12-09`) follow `README.md` cold proved the setup path in `4.79` minutes.
3. **Git history is an audit surface, not just a save button:** Scanning only the working tree missed a historical 64-hex key in commit `b1a91d2c`; automated full-history secret checks and upstream key rotation are mandatory before cutting a public release tag.
4. **Rehearsal and review loops require explicit multipliers:** Deterministic coding tasks consistently finished on estimate, whereas multi-pass PR reviews and live demo rehearsals systematically ran **1.5x–2.0x** over initial guesses until budgeted separately.

## 8. What I would tell the version of me in Week 1

Treat every document and setup script as if a stranger will grade it on a blank laptop at midnight without asking you a single question. Write the single-command mock-ready setup path (`ADR-0006`) and a pre-commit secret check in Week 9 before building endpoints, log your hours directly into canonical files instead of temporary weekly scratch notes, and apply a **1.75x** buffer to any task that requires live rehearsal or multi-pass review. Cutting scope early (`URLScan.io`) is why you finished all 17 Must requirements on time—trust the numbers in your hours log instead of guessing.

---

*Signed:* Caleb Fuller, 2026-12-09
