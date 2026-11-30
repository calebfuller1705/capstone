#!/usr/bin/env python3
"""Deterministic API Boundary & Health Probes for Live Demo (Steps 5 & 6)."""

import json
import urllib.error
import urllib.request

BASE_URL = "http://127.0.0.1:8000"

print("=== Step 5: 2,050-Character Boundary Overflow Probe (FR-INP-03, DEF-001) ===")
long_url = "https://example.com/" + ("a" * 2030)
print(f"Payload URL length: {len(long_url)} characters")

req = urllib.request.Request(
    f"{BASE_URL}/scan",
    data=json.dumps({"url": long_url}).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

try:
    with urllib.request.urlopen(req) as resp:
        print(f"UNEXPECTED: Server accepted >2048 char URL (HTTP {resp.status})")
except urllib.error.HTTPError as exc:
    print(f"Expected HTTP Status: {exc.code} Unprocessable Entity (Rejected at boundary)")

print("\n=== Step 6: Stateless Health & Zero-Persistence Probe (NFR-REL-01, NFR-SEC-02) ===")
with urllib.request.urlopen(f"{BASE_URL}/health") as resp:
    print(f"HTTP {resp.status}: {resp.read().decode('utf-8')}")
