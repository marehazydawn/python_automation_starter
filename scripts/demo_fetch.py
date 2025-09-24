# scripts/demo_fetch.py
from __future__ import annotations
from typing import Any, cast
from src.http_client_requests import HttpClient
from src.models import Ticket, Severity

def classify(summary: str) -> Severity:
    s = summary.lower()
    if "vpn" in s: return "high"
    if "email" in s: return "medium"
    if "password" in s: return "low"
    return "unknown"

def main() -> None:
    client = HttpClient("https://httpbin.org", timeout=10.0, retries=3)
    try:
        # GET
        info: dict[str, Any] = client.get_json("/get", params={"q": "vpn triage"})
        print("GET /get keys:", list(info.keys()))

        # POST (echo)
        payload = {"summary": "VPN not connecting", "minutes_open": 47}
        echoed: dict[str, Any] = client.post_json("/post", data=payload)
        print("POST /post JSON:", echoed["json"])

        # Build & enrich ticket here (where echoed is in scope)
        ticket = cast(Ticket, {
            "summary": echoed["json"]["summary"],
            "minutes_open": 47,
        })
        ticket["severity"] = classify(ticket["summary"])
        print("Enriched ticket:", ticket)
    finally:
        client.close()

if __name__ == "__main__":
    main()
