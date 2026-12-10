# Capstone — Phishing URL Scanner

*Link to Final Presentation:* https://youtu.be/7QiEz73cFa4

Senior capstone by Caleb Fuller, Fall 2026. Licensed under the MIT License (`SPDX-License-Identifier: MIT` — see [`LICENSE`](LICENSE)). A stateless, zero-persistence web application that evaluates URLs against the VirusTotal v3 threat intelligence API to deliver real-time **Safe**, **Unsafe**, or **Ambiguous** verdicts without storing user browsing history.

## What It Is and Who It Is For
Corporate employees, IT helpdesk staff, and security reviewers frequently encounter suspicious links in emails and messages, yet pasting unverified URLs into public web tools or logging scan histories risks leaking sensitive internal destinations. Phishing URL Scanner solves this problem by providing a fast, zero-persistence web interface and REST API that evaluates URLs against the VirusTotal v3 threat intelligence engine and immediately discards all request data from memory once a verdict is returned.

- **Status:** Working (`v1.0.1` release). End-to-end URL safety scanner with VirusTotal v3 integration, zero-persistence SSRF guard, full fault degradation, clean-clone verification (`71/71` tests green), and Keep a Changelog release notes.
- **What it does not do:** No database persistence, user accounts, or historical scan logs (strictly stateless per privacy constraint `CON-04`); no recursive redirect unshortening for shortened links (`bit.ly`/`tinyurl`, deferred via `CR-003` to `docs/backlog.md` item `B-01` for `v1.1`).

## Final Submission Block
Repository:   https://github.com/calebfuller1705/capstone
Tag:          v1.0.1
Commit SHA:   a445b8227ad752b4b2114d33190d67dce47d52c1
Access:       public
Verified on:  Windows 11 / Python 3.12 - clean-machine test 2026-12-09, tester Jacob
Known gaps:   none (all 17 Must FRs and Must NFRs verified; deferred Should items FR-EVAL-03 and FR-SYS-02 tracked in docs/backlog.md)
Integrity:    I confirm that all code, tests, and documentation in this repository represent my own work, that every AI-assisted step is logged and verified in docs/ai-usage.md, and that no secrets or fabricated test outputs are included. — Caleb Fuller, 2026-12-09

---

## Video Walkthrough Demo
Follow the link to view the offline-verified video demonstration of the project:
https://drive.google.com/file/d/1DrOW6yAYi_dGco_4G4RLE_AlnN27SuQi/view?usp=sharing

---

## Prerequisites

No administrator privileges are required—all Python dependencies install into a local `.venv/` folder inside the project directory.

**Tested with:** `fastapi==0.115.0`, `httpx==0.28.1`, `pydantic==2.10.0`, `pytest==8.3.0`, `uvicorn==0.34.0`

| Tool | Required Version | Check Command | What Breaks and How You Will Recognize It |
|---|---|---|---|
| **Python** | `3.12` – `3.14` (tested on `3.14.2`; **do not use `3.15+`** on Windows due to missing pre-built binary wheels) | `python --version` (or `py -3 --version` on Windows; `python3 --version` on macOS/Linux) | Python `< 3.12` fails Pydantic V2 validation; Python `3.15+` on Windows fails dependency installation trying to compile C extensions (`Microsoft Visual C++ 14.0 or greater is required`). |
| **Git** | `2.40+` (tested on `2.47.0`) | `git --version` | Without Git, you cannot clone the repository or checkout tags like `v1.0.1`. The terminal prints `'git' is not recognized as an internal or external command`. |
| **pip & venv** | Bundled with Python `3.12+` | `python -m pip --version` and `python -m venv --help` | On clean Debian/Ubuntu Linux installs without `python3-venv`, creating `.venv` fails with: `The virtual environment was not created successfully because ensurepip is not available.` |
| **VirusTotal v3 API Key** | Optional for offline tests & mock mode; free 64-char hex key for live scans | Configured in `.env` during Step 2 below | Automated tests (`pytest`) and the default `.env.example` placeholder key (`YourVirusTotalAPIKeyHere`) run offline without a key. Live internet scans fail with `HTTP 401 Unauthorized` if `.env` contains an invalid key. |

---

## Install

### Step 1: Clone the repository
Clone the repository into a parent workspace folder (do **not** manually create an empty `capstone` folder first, or you will end up inside `capstone\capstone`):

    git clone --branch v1.0.1 https://github.com/calebfuller1705/capstone.git
    cd capstone

- **Expected:** `Cloning into 'capstone'...` followed by `Resolving deltas: 100%` (~3 seconds).
- **If you see:** `fatal: destination path 'capstone' already exists`, enter the existing directory (`cd capstone`) or remove the duplicate folder before cloning.

### Step 2: Create a local virtual environment
Run from the repository root (`capstone/`):

**Windows (PowerShell):**

    python -m venv .venv

*(If `python` is not on your user PATH on Windows, use `py -3 -m venv .venv`.)*

**macOS / Linux (Bash):**

    python3 -m venv .venv

- **Expected:** Silent prompt return with `.venv/` created in the repository root (~2 seconds).
- **If you see (Windows):** `'python' is not recognized`, install Python `3.12`–`3.14` from python.org (user-level install requires no admin rights) and check **"Add Python to PATH"**, or invoke `py -3`.
- **If you see (Debian/Ubuntu Linux):** `ensurepip is not available`, install `python3-venv` (`sudo apt install python3-venv`).

### Step 3: Upgrade `pip` and install pinned dependencies
We invoke the `.venv` Python binary directly so you do **not** need to bypass Windows PowerShell `ExecutionPolicy` restrictions on `Activate.ps1`:

**Windows (PowerShell):**

    .\.venv\Scripts\python.exe -m pip install --upgrade pip
    .\.venv\Scripts\python.exe -m pip install -r requirements.lock

**macOS / Linux (Bash):**

    ./.venv/bin/python -m pip install --upgrade pip
    ./.venv/bin/python -m pip install -r requirements.lock

- **Expected:** `Successfully installed fastapi-0.115.0 httpx-0.28.1 pydantic-2.10.0 pytest-8.3.0 uvicorn-0.34.0 ...` (~12 seconds).
- **If you see:** `WARNING: There was an error checking the latest version of pip`, ignore it; package installation still completes cleanly.
- **If you see:** `ERROR: Could not find a version that satisfies the requirement`, confirm `.venv` uses Python `3.12`–`3.14` via `.\.venv\Scripts\python.exe --version`.

---

## Configuration

### Step 1: Initialize the local `.env` file

**Windows (PowerShell):**

    Copy-Item .env.example .env

**macOS / Linux (Bash):**

    cp .env.example .env

- **Expected:** Silent prompt return (<1 second).
- **If you see:** `No such file or directory`, verify your current working directory ends in `capstone` (`Get-Location` or `pwd`).

### Step 2: Configure VirusTotal API credentials in `.env`
`.env.example` ships with a safe offline placeholder key so you can start and verify the application immediately with **zero external account setup**:

    VIRUSTOTAL_API_KEY=YourVirusTotalAPIKeyHere
    PORT=8000
    FRONTEND_URL=http://localhost:8000

- **Offline / Mock Mode (default):** Leaving `VIRUSTOTAL_API_KEY=YourVirusTotalAPIKeyHere` returns a deterministic offline `Safe` verdict for public URLs while still enforcing full URL validation and SSRF blocking.
- **Live VirusTotal Mode (optional):** To query live VirusTotal threat intelligence, create a free account at `https://www.virustotal.com/gui/join-us`, copy your 64-character hex API key from **Profile -> API Key**, and replace `YourVirusTotalAPIKeyHere` in `.env` (no quotes or spaces).
- **If you see:** `HTTP 401 Unauthorized` or UI banner `Invalid or missing VirusTotal API key`, check `.env` for stray quotes, spaces, or line breaks around your key.

---

## Run

Start the FastAPI server from the repository root (`capstone/`):

**Windows (PowerShell):**

    .\.venv\Scripts\python.exe -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000

**macOS / Linux (Bash):**

    ./.venv/bin/python -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000

**What a working start looks like (~1.5 seconds):**

    INFO:     Started server process [12345]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
    INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)

- **If you see:** `ERROR: [Errno 10048] error while attempting to bind on address ('127.0.0.1', 8000): address already in use` (or `[Errno 98]` on Linux), stop the lingering process on port `8000` or append `--port 8001`.

---

## Verification Action

With Uvicorn running in your first terminal, prove the entire application pipeline works end-to-end:

### Option A: Browser Interface
1. Open `http://127.0.0.1:8000` in your browser.
2. Enter `https://example.com` into the URL input bar and click **Scan URL**.
3. **Expected:** Within 1 second, the UI renders a green **Verdict: Safe** badge showing `0` detections across engines, confirming routing, template rendering, and scanner logic.

### Option B: CLI Scan Request (Second Terminal)

**Windows (PowerShell):**

    Invoke-RestMethod -Uri "http://127.0.0.1:8000/scan" -Method Post -ContentType "application/json" -Body '{"url":"https://example.com"}'

**macOS / Linux (Bash):**

    curl -s -X POST http://127.0.0.1:8000/scan -H "Content-Type: application/json" -d '{"url":"https://example.com"}'

- **Expected (`HTTP 200` in <1 second):**
  `{"url":"https://example.com","verdict":"Safe","positives":0,"total_engines":0,"scan_date":"N/A","cached":false,"raw_details":{}}`
- **If you see:** `Unable to connect to the remote server` or `curl: (7) Failed to connect`, confirm Uvicorn is still running on `127.0.0.1:8000` in your first terminal.

---

## Demo

Sample terminal session starting Uvicorn and verifying a scan request:

    $ .\.venv\Scripts\python.exe -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000
    INFO:     Started server process [12345]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
    INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)

    $ curl.exe -s -X POST http://127.0.0.1:8000/scan -H "Content-Type: application/json" -d "{\"url\":\"https://example.com\"}"
    {"url":"https://example.com","verdict":"Safe","positives":0,"total_engines":0,"scan_date":"N/A","cached":false,"raw_details":{}}

---

## Test

Execute the full automated verification suite (unit, integration, fault-injection, security boundary, and acceptance tests):

**Windows (PowerShell):**

    .\.venv\Scripts\python.exe -m pytest tests/ -v

**macOS / Linux (Bash):**

    ./.venv/bin/pytest tests/ -v

- **Expected:** `======================= 71 passed in ~6.0s =======================` with exit code `0`.
- **Known failures:** None. All 71 tests run offline via internal mock transports without requiring internet access or a VirusTotal API key.

---

## Project Layout

    capstone/
    ├── CHANGELOG.md                    # Keep a Changelog version history (v0.9.0-rc.1 through v1.0.1)
    ├── LICENSE                         # MIT License text (SPDX-License-Identifier: MIT)
    ├── README.md                       # Setup, configuration, run, test, and project index
    ├── THIRD-PARTY-NOTICES.md          # Dependency license audit across all 59 pinned packages
    ├── .env.example                    # Safe environment configuration template
    ├── requirements.txt                # Direct runtime and test dependencies
    ├── requirements.lock               # Exact pinned dependency lockfile
    ├── docs/
    │   ├── adr/                        # Architecture Decision Records (0001–0006) and index
    │   ├── ai-usage.md                 # Weekly AI tool usage log and signed integrity statement
    │   ├── architecture.md         # Technical specification as built (C4 L1–L3, contracts, flows)
    │   ├── backlog.md                  # Groomed post-release backlog items (B-01..B-06)
    │   ├── change-requests/            # Post-baseline change requests (CR-001..CR-005)
    │   ├── charter.md              # Problem statement, target users, and scope boundaries
    │   ├── defect-log.md           # Verified defects, severity/priority triage, and resolutions
    │   ├── definition-of-done.md       # Release quality gates
    │   ├── handoff.md              # Successor onboarding, day-one ramp, and bus-factor notes
    │   ├── hours-log.csv               # Complete 16-week effort log (planned vs. actual)
    │   ├── onboarding.md           # Developer orientation and first-PR walkthrough
    │   ├── performance.md              # NFR-PERF-01 latency benchmark and connection pooling evidence
    │   ├── presentation/               # Week 15 presentation deck, run sheet, demo script, rehearsals
    │   ├── requirements.md             # Functional & non-functional requirements (FR/NFR/CON)
    │   ├── retrospective.md            # Week 16 evidence-backed retrospective and 240-hr reallocation
    │   ├── runbook.md                  # Operational start/stop, health check, failure catalogue, rollback
    │   ├── submission-checklist.md     # Milestone 16 rubric evidence table and consistency sweep
    │   ├── test-plan.md                # Verification levels, environment, and exit criteria
    │   ├── test-results.md             # Recorded pytest runs and live human clean-machine test report
    │   └── traceability-matrix.csv     # Requirement-to-test traceability matrix
    ├── migrations/
    │   └── 0001-stateless.sql          # Empty sentinel confirming zero-database architecture
    ├── script/                         # POSIX helper scripts (build, lint, setup, smoke, start, test)
    ├── src/
    │   ├── api/
    │   │   ├── main.py                 # FastAPI routes, rate limiting, and RFC 7807 error envelopes
    │   │   └── schemas.py              # Pydantic request/response models and URL validation
    │   ├── services/
    │   │   └── vt_client.py            # VirusTotal v3 HTTP client, SSRF guard, and 300s TTL cache
    │   └── static/
    │       ├── app.js                  # Client-side validation, fetch logic, and DOM state
    │       ├── index.html              # Accessible single-page UI markup
    │       └── styles.css              # Application styling
    └── tests/
        ├── acceptance/                 # End-to-end acceptance path tests
        ├── fixtures/                   # Happy, boundary, hostile, and performance JSON fixtures
        ├── integration/                # Upstream contract, fault, and frontend tests
        ├── security/                   # SSRF and input boundary security tests
        └── unit/                       # Isolated schema, client, health, and linter tests

---

## Troubleshooting

- **Live scan fails with `HTTP 401 Unauthorized`:** Your `VIRUSTOTAL_API_KEY` in `.env` is malformed or wrapped in quotes. Either set `VIRUSTOTAL_API_KEY=YourVirusTotalAPIKeyHere` for offline mock mode or paste a clean 64-character hex key from your VirusTotal profile without quotes and restart Uvicorn.
- **Scan times out with `HTTP 504 Gateway Timeout`:** VirusTotal's public API exceeded the 3.0-second socket timeout or 10.0-second polling window. Wait 15 seconds (the public free tier is capped at 4 requests/minute) and click **Retry Scan**.
- **Server fails to start with address already in use (`Errno 10048` / `Errno 98`):** Another local server is bound to port `8000`. Terminate the lingering process or launch with `--port 8001`.
- **"Copy Result" button does nothing:** Browsers restrict `navigator.clipboard` on insecure non-localhost HTTP origins. Access the app via `http://127.0.0.1:8000` or `http://localhost:8000`.

---

## License
This project is released under the MIT License (`SPDX-License-Identifier: MIT`) — see [`LICENSE`](LICENSE) for full terms and [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md) for dependency attributions.

---

## Document Index & Contact
- **Author:** Caleb Fuller (`https://github.com/calebfuller1705/capstone`)
- **Post-Graduation Contact:** `calebfuller1705@gmail.com`
- **Requirements Specification:** [`docs/requirements.md`](docs/requirements.md) & [`docs/traceability-matrix.csv`](docs/traceability-matrix.csv)
- **Technical Specification:** [`docs/architecture.md`](docs/architecture.md)
- **Architecture Decision Records:** [`docs/adr/README.md`](docs/adr/README.md)
- **Test Plan & Results:** [`docs/test-plan.md`](docs/test-plan.md) & [`docs/test-results.md`](docs/test-results.md)
- **Defect Log:** [`docs/defect-log.md`](docs/defect-log.md)
- **Operational Runbook:** [`docs/runbook.md`](docs/runbook.md)
- **Successor Handoff Guide:** [`docs/handoff.md`](docs/handoff.md)
- **Changelog & License:** [`CHANGELOG.md`](CHANGELOG.md) & [`LICENSE`](LICENSE)
- **AI Usage Log:** [`docs/ai-usage.md`](docs/ai-usage.md)
- **Retrospective:** [`docs/retrospective.md`](docs/retrospective.md)