from typing import TypedDict, Literal

Severity = Literal["low", "medium", "high", "unknown"]

class EchoArgs(TypedDict):
    q: str

class Ticket(TypedDict):
    id: int
    summary: str
    minutes_open: int
    severity: Severity
