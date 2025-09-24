# src/basics.py
from typing import Literal
import json
from pathlib import Path

# Numbers, strings, bools
price: float = 19.99
units: int = 3
is_urgent: bool = True
subject: str = "VPN not connecting"

total = price * units
message = f"[URGENT={is_urgent}] {subject} (total=${total:.2f})"

# Lists, tuples, sets, dicts
tags: list[str] = ["network", "vpn", "remote"]
coords: tuple[float, float] = (-37.8136, 144.9631)  # Melbourne lat/lon
unique_tags: set[str] = set(tags)
metadata: dict[str, str] = {"customer": "Acme", "priority": "high"}

# Control flow
if "vpn" in tags and metadata.get("priority") == "high":
    message += " → escalate"

# Functions with types
Severity = Literal["low", "medium", "high", "unknown"]

def classify_ticket(summary: str) -> Severity:
    rules = {
        "password": "low",
        "email": "medium",
        "vpn": "high",
    }
    for key, sev in rules.items():
        if key in summary.lower():
            return sev  # type: ignore[return-value]
    return "unknown"

def avg_minutes(values: list[int]) -> float:
    return sum(values) / max(len(values), 1)

if __name__ == "__main__":
    print(message)
    print("classify:", classify_ticket("VPN not connecting on home wifi"))
    print("avg:", avg_minutes([5, 10, 7]))

def load_tickets(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def add_severity(tickets: list[dict]) -> list[dict]:
    out: list[dict] = []
    for t in tickets:
        t2 = dict(t)
        t2["severity"] = classify_ticket(t["summary"])
        out.append(t2)
    return out

if __name__ == "__main__":
    # existing prints...
    tickets = load_tickets("data/sample_tickets.json")
    enriched = add_severity(tickets)
    print(enriched)
