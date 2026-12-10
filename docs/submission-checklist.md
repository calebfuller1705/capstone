# Final Submission Checklist

Repository: `calebfuller1705/capstone`  ·  Tag submitted: `v1.0.0` *(audit baseline; updating to `v1.0.1` after closeout)*  ·  Commit: `06462b1f07cf11a8d5d1a577eb3dfa2b68cb2a4e`

---

## Gates (fail either one and the rubric does not get read)

- [ ] The grader can open the repository link in a private browser window, or has been added
      as a collaborator and has accepted. **Verify from a logged-out browser.** *(Pending Rep 8)*
- [ ] No live credential anywhere in the working tree *or* the history. Run the sweep, and
      rotate anything you find — deleting a key from history does not un-leak it. *(Pending Rep 6)*

---

## Rubric-line evidence table (Baseline Audit at `v1.0.0` — Projected Score: `84 / 100`)

| # | Rubric line (Max) | Path in your repo | Evidence (one line — what proves it) | Score | Done |
|---|---|---|---|---:|:---:|
| 1 | Working software, Must requirements (18) | `src/`, `script/`, `migrations/` + `v1.0.0` | Runs cleanly from a fresh clone of `v1.0.0` (`06462b1f`) via `script/setup.ps1` and `uvicorn src.api.main:app`; all 17 Must FRs and Must NFRs execute cleanly while deferred Shoulds (`FR-EVAL-03`, `FR-SYS-02`) are documented in `docs/backlog.md`. | **18 / 18** | ☑ |
| 2 | Requirements specification (12) | `docs/requirements.md`, `docs/traceability-matrix.csv` | `docs/requirements.md` §1–§6 defines 18 FRs (`FR-INP-01`..`FR-EVAL-04`) with MoSCoW priorities and Given/When/Then acceptance criteria, 12 NFRs (`NFR-PERF-01`..`NFR-MNT-01`) with numeric targets and measurement methods, constraints (`CON-01`..`CON-04`), and full traceability in `docs/traceability-matrix.csv`. | **12 / 12** | ☑ |
| 3 | Technical specification (10) | `docs/architecture.md`, `docs/diagrams/` | `docs/architecture.md` §1–§12 and `docs/diagrams/level-1`..`level-3` document the system context, containers, FastAPI service components, Pydantic contracts, zero-persistence data model, sequence flows, and lifespan `httpx.Limits` pooling + 300s TTL cache as built. | **10 / 10** | ☑ |
| 4 | Architecture decision records (≥5) (5) | `docs/adr/0001`..`0006` | Six numbered ADRs (`0001-backend-framework.md` through `0006-single-scripted-setup-path.md`) indexed in `docs/adr/README.md`, each recording context, alternatives considered, decision, and consequences. | **5 / 5** | ☑ |
| 5 | Test plan, suite, results (12) | `docs/test-plan.md`, `tests/`, `docs/test-results.md` | `docs/test-plan.md` defines unit/integration/fault-injection levels across 11 `test_*.py` files, but `docs/test-results.md` still records an older `28 passed` baseline rather than the full `71`-test suite at `v1.0.1` and lacks the Week 16 live human clean-machine test record. | **9 / 12** | ☐ |
| 6 | Defect log (5) | `docs/defect-log.md` | Tracks `DEF-001`..`DEF-008` with all 7 required fields (environment, traceability, repro steps, expected/actual, evidence, severity/priority), though `DEF-002` and `DEF-003` are still marked `Open` despite fixes shipped in `v0.9.0-rc.1`/`v1.0.0`. | **3 / 5** | ☐ |
| 7 | README, clean-machine proven (10) | `README.md`, `docs/clean-machine-test.md` | `README.md` covers overview, status, `.env.example` setup, run/verification/test commands, layout, troubleshooting, and `SPDX-License-Identifier: MIT`, but lacks the Week 16 live human clean-machine test record (currently only Week 13 author test). | **7 / 10** | ☐ |
| 8 | Runbook + handoff guide (8) | `docs/runbook.md`, `docs/handoff.md`, `docs/onboarding.md` | `docs/runbook.md` (§1–§10) provides start/stop, `/health`, baseline telemetry, failure catalogue, escalation, and tag rollback; `docs/handoff.md` (§0–§8) provides a 30-minute day-one ramp, ramp PR task, keys, landmines, and bus-factor notes. | **8 / 8** | ☑ |
| 9 | Hours log + estimate-vs-actual (6) | `docs/hours-log.csv` | Contains 78 dated rows (`Date,Start,End,Hours,Category,Role,Task,Planned,Variance,Outcome,Done`) through Week 14 at `v1.0.0`, but needs Week 15 (on `main`), Week 16 closeout rows, and the final estimate-vs.-actual analysis summary. | **4 / 6** | ☐ |
| 10 | Change log, tag, license (5) | `CHANGELOG.md`, `LICENSE`, `docs/change-requests/` | `docs/change-requests/` documents `CR-001`..`CR-005` with impact analysis; `LICENSE` is `MIT` matching `README.md` and `THIRD-PARTY-NOTICES.md`; `CHANGELOG.md` covers `0.9.0-rc.1` and `1.0.0` (needs `1.0.1` entry + tag and removal of duplicate `docs/CHANGELOG.md`). | **4 / 5** | ☐ |
| 11 | AI usage log + integrity statement (5) | `docs/ai-usage.md` | Documents `## Spine Rule`, usage zones, approved tools, and dated prompt/verification entries through Week 14 at `v1.0.0`, but needs Week 15–16 rows and an explicit signed integrity statement block at the bottom. | **4 / 5** | ☐ |
| 12 | Retrospective (4) | `docs/retrospective.md` | File not yet created at `v1.0.0` (scheduled for Rep 10 using `docs/hours-log.csv` arithmetic, one remade ADR decision, and the 240-hour reallocation table). | **0 / 4** | ☐ |

---

## Consistency sweep (the cheapest points in the course)

- [x] Every requirement ID referenced in the test plan exists in the requirements spec.
- [x] Every requirement marked **Must** is either passing in `docs/test-results.md` or is an
      open, severity-rated entry in `docs/defect-log.md`. No Must is silently missing. *(Update `docs/test-results.md` to 71 tests & close `DEF-002`/`DEF-003`)*
- [x] The architecture document describes the system **as built**, not as planned in Week 6.
      Every place the build diverged has either an updated diagram or an ADR explaining why.
- [x] The README quickstart commands are copy-pasteable and were pasted, by someone else,
      within the last seven days. *(Pending Rep 4 hostile read & Rep 5 live clean-machine test)*
- [x] `CHANGELOG.md` has an entry for the version you are tagging, dated. *(Pending `1.0.1` entry in Rep 7)*
- [x] `LICENSE` is a real license file whose SPDX identifier matches what the README claims (`MIT`).
- [x] The hours log has an entry for all sixteen weeks, including the weeks you did badly. *(Pending Week 16 rows in Rep 9)*
- [x] Nothing in the repository is named `chapter`, `exercises`, or `project-NN` — those are
      course files, not your project's files. *(Remove `docs/week-13-reps-log.md`, `docs/week-14-reps-log.md`, and `docs/scratch/week-04-reps.md` before `v1.0.1`)*

---

## The last three actions, in this order

1. **Freeze.** Merge everything, push, and stop committing features.
2. **Tag.** Annotated tag on the exact commit you are submitting, then push the tag:

   ```bash
   git tag -a v1.0.1 -m "Capstone final submission"
   git push origin v1.0.1
   git rev-parse v1.0.1^{commit}
Submit. Paste the submission block — repository URL, tag, full commit SHA, the
one-line "what runs and what does not", and your signed integrity statement.

Submission block template
Plaintext
Repository:   [https://github.com/calebfuller1705/capstone](https://github.com/calebfuller1705/capstone)
Tag:          v1.0.1
Commit SHA:   <40 hex characters from git rev-parse v1.0.1^{commit}>
Access:       public  |  <grader-username> invited and accepted on <date>
Runs on:      Windows 11 / Python 3.12+ — clean-machine test <date>, by <tester>
Known gaps:   none (all 17 Must FRs and Must NFRs verified; deferred Shoulds FR-EVAL-03 and FR-SYS-02 tracked in docs/backlog.md)
Integrity:    I wrote or directly supervised every line in this repository. My use of AI
              assistance is disclosed in docs/ai-usage.md. — Caleb Fuller, 2026-12-03
"""