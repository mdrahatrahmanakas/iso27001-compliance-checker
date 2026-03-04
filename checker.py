"""
ISO 27001:2022 Compliance Checker — Core Logic
Handles loading, saving, and scoring compliance state.
"""

import json
import os
from datetime import datetime
from data.controls import CLAUSES, ANNEX_A

SAVE_FILE = "data/compliance_state.json"

STATUS_OPTIONS = {
    "1": ("compliant",     "✅ Compliant"),
    "2": ("partial",       "⚠️  Partial"),
    "3": ("non_compliant", "❌ Non-Compliant"),
    "4": ("not_applicable","➖ N/A"),
}

STATUS_COLORS = {
    "compliant":      "\033[92m",   # green
    "partial":        "\033[93m",   # yellow
    "non_compliant":  "\033[91m",   # red
    "not_applicable": "\033[90m",   # grey
    "pending":        "\033[94m",   # blue
}
RESET = "\033[0m"
BOLD  = "\033[1m"


def load_state() -> dict:
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    return {"meta": {"org": "", "auditor": "", "started": "", "last_updated": ""}, "controls": {}}


def save_state(state: dict):
    os.makedirs("data", exist_ok=True)
    state["meta"]["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(SAVE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def set_control_status(state: dict, control_id: str, status: str, note: str = ""):
    state["controls"][control_id] = {
        "status": status,
        "note": note,
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


def get_all_controls() -> list[dict]:
    """Flatten all controls from CLAUSES and ANNEX_A into a single list."""
    all_controls = []
    for clause_id, clause in CLAUSES.items():
        for ctrl in clause["controls"]:
            all_controls.append({**ctrl, "section": f"Clause {clause_id}", "section_title": clause["title"]})
    for annex_id, annex in ANNEX_A.items():
        for ctrl in annex["controls"]:
            all_controls.append({**ctrl, "section": annex_id, "section_title": annex["title"]})
    return all_controls


def compute_score(state: dict) -> dict:
    all_controls = get_all_controls()
    total = len(all_controls)
    counts = {"compliant": 0, "partial": 0, "non_compliant": 0, "not_applicable": 0, "pending": 0}

    for ctrl in all_controls:
        entry = state["controls"].get(ctrl["id"])
        if entry:
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        else:
            counts["pending"] += 1

    assessed = total - counts["pending"] - counts["not_applicable"]
    score = round((counts["compliant"] + counts["partial"] * 0.5) / assessed * 100, 1) if assessed > 0 else 0.0

    return {
        "total": total,
        "counts": counts,
        "assessed": assessed,
        "score": score,
        "completion_pct": round((total - counts["pending"]) / total * 100, 1),
    }


def colored(text: str, color_key: str) -> str:
    return f"{STATUS_COLORS.get(color_key, '')}{text}{RESET}"


def bold(text: str) -> str:
    return f"{BOLD}{text}{RESET}"
