# Demo Script — Phishing URL Scanner (`v1.0.0`)

Deterministic live demo script for Section 6 of the 30-minute capstone presentation.

```text
Demo target:      local  ->  URL: [http://127.0.0.1:8000](http://127.0.0.1:8000)
Account used:     None (stateless zero-auth application per CON-04; local .env uses operator VirusTotal free-tier key)
Seed command:     .\\script\\start   (or .\\.venv\\Scripts\\python.exe -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000)
Reset command:    Ctrl+C in server terminal && .\\script\\start   (clears 300s in-memory TTL cache to cold state)
Network needed:   yes (for live VirusTotal v3 lookup in Step 2; offline fallback covers 100% of steps if venue Wi-Fi drops)
Time budget:      6.5 minutes (390 seconds; scripted steps = 260s, slack = 130s)
Fallback video:   docs/presentation/demo-fallback.mp4
```

# | Do exactly this | Expect exactly this | Sec | Satisfies | If it fails |
1 | Open http://127.0.0.1:8000 (pre-loaded in Browser Tab 1) and show the landing screen | "Renders URL Security Scanner, URL input box, Scan URL button, and zero stored history (CON-04)" | 30 | "FR-UI-01, CON-04",Switch to docs/presentation/demo-fallback.mp4 at 00:00–00:30 |
2 | "Copy https://example.com from docs/presentation/demo-fixtures.txt, paste into input, and click Scan URL" | "Spinner resolves in < 2s to green CLEAN badge, 0 Malicious, and vendor breakdown" | 50 | "FR-INP-01, FR-EVAL-02, NFR-PERF-01" | "Retry once; if 429/504, say ""Upstream timeout/quota (DEF-003)"", play fallback 00:30–01:20" |
3 | "Copy example.com (no scheme) from demo-fixtures.txt, paste into input, and click Scan URL" | "Red alert card displays Protocol Error: ""URL must explicitly begin with http:// or https:// (FR-INP-01).""" | 35 | FR-INP-01 | Play fallback 01:20–01:55 |
4 | "Copy http://127.0.0.1:8000/admin from demo-fixtures.txt, paste into input, and click Scan URL" | Red alert card displays Invalid URL / Restricted Range (422) blocking loopback/intranet SSRF | 45 | "FR-EVAL-01, NFR-SEC-01" | Play fallback 01:55–02:40 |
5 | Switch to Terminal Tab 2 and run `.\\.venv\\Scripts\\python.exe docs\\presentation\\run_demo_probes.py` (boundary probe) | Prints `Payload URL length: 2050 characters` and `Expected HTTP Status: 422 Unprocessable Entity` (`DEF-001`) | 45 | `FR-INP-03`, `DEF-001` | Play fallback `02:40–03:25` |
6 | "In Terminal Tab 2, run Invoke-RestMethod http://127.0.0.1:8000/health" | Prints status : ok (HTTP 200) with zero scan records persisted to disk | 45 | "NFR-REL-01, NFR-SEC-02" | Play fallback 03:25–04:10 |

**Scripted Subtotal: 260 seconds (4:20 of 6:30 budget — 2:10 buffer for narration and transitions).**

## The Failure Protocol
One retry, maximum. If any step fails twice, stop improvising immediately.

Say the sentence out loud: "That's a known upstream or environment failure — here is the verified offline recording." (Name DEF-003 if upstream timeout, or DEF-007 if clipboard origin error.)

Cut to docs/presentation/demo-fallback.mp4 at the exact timestamp listed in the Step Table's If it fails column and keep narrating over it.

Never debug on stage. Never open .env, inspect stack traces, or restart Uvicorn live in front of the committee.

Never apologize twice. State the cause once, show the evidence, and move on.

## Cold Dry-Run Execution Log (Rep 6)
- **Date / Time:** 2026-11-30

- **Actual Elapsed Time:** `2:11` (131 seconds vs. 250 seconds scripted / 390 seconds total demo budget)

- **Step Overruns & Fix:** On the initial unscripted pass, Step 5 failed and stalled because constructing an inline PowerShell JSON payload with string multiplication (`'a'*2030`) caused command quoting errors and Windows execution policy blocked an unsigned `.ps1` file. Replacing live command typing with pre-staged copy-paste strings in `docs/presentation/demo-fixtures.txt` and a deterministic Python probe script (`docs/presentation/run_demo_probes.py`) eliminated all typing friction and brought the full six-step run down to `2:11` with zero errors.

## Offline Fallback Recording Log
- **Link:** https://drive.google.com/file/d/1RMaxxK8qXB9izvDkGvi1i7-W9G9njj88/view?usp=sharing
- **Total Duration:** `4:39` (`279 seconds` — within the `390-second` / `6.5-minute` demo budget)
- **Offline Playback Verification:** Tested end-to-end with Wi-Fi / network access disabled; video and voice narration played smoothly without network dependency.
- **Step Timestamp Reference (`4:39` Recording):**
  - Step 1 (Landing Screen): `00:00–00:40`
  - Step 2 (`https://example.com` CLEAN Verdict): `00:40–01:40`
  - Step 3 (`example.com` Missing-Protocol Error): `01:40–02:25`
  - Step 4 (`http://127.0.0.1:8000/admin` SSRF Block): `02:25–03:15`
  - Step 5 (2,050-Char Boundary Probe): `03:15–04:00`
  - Step 6 (`/health` Zero-Persistence Check): `04:00–04:39`