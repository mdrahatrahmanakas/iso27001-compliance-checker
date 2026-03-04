"""
Report Generator — Produces a text-based compliance report
"""

import os
from datetime import datetime
from checker import compute_score, get_all_controls, STATUS_OPTIONS
from data.controls import CLAUSES, ANNEX_A


def generate_report(state: dict, output_dir: str = "reports") -> str:
    os.makedirs(output_dir, exist_ok=True)
    score_data = compute_score(state)
    timestamp   = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename    = os.path.join(output_dir, f"iso27001_report_{timestamp}.txt")
    meta        = state.get("meta", {})

    lines = []
    def ln(text=""): lines.append(text)

    border = "=" * 70
    thin   = "-" * 70

    ln(border)
    ln("       ISO 27001:2022 COMPLIANCE ASSESSMENT REPORT")
    ln(border)
    ln(f"  Organization : {meta.get('org', 'N/A')}")
    ln(f"  Auditor      : {meta.get('auditor', 'N/A')}")
    ln(f"  Started      : {meta.get('started', 'N/A')}")
    ln(f"  Generated    : {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    ln(border)

    # Summary
    c = score_data["counts"]
    ln()
    ln("  EXECUTIVE SUMMARY")
    ln(thin)
    ln(f"  Compliance Score     : {score_data['score']}%")
    ln(f"  Assessment Progress  : {score_data['completion_pct']}%  "
       f"({score_data['total'] - c['pending']}/{score_data['total']} controls assessed)")
    ln()
    ln(f"  ✅ Compliant         : {c['compliant']}")
    ln(f"  ⚠️  Partial           : {c['partial']}")
    ln(f"  ❌ Non-Compliant     : {c['non_compliant']}")
    ln(f"  ➖ Not Applicable    : {c['not_applicable']}")
    ln(f"  🔵 Pending           : {c['pending']}")
    ln()

    status_label = {
        "compliant":      "COMPLIANT",
        "partial":        "PARTIAL",
        "non_compliant":  "NON-COMPLIANT",
        "not_applicable": "N/A",
        "pending":        "PENDING",
    }

    # Clause-by-clause breakdown
    for section_key, section_data in {**{"Clause " + k: v for k, v in CLAUSES.items()}, **ANNEX_A}.items():
        ln()
        ln(thin)
        ln(f"  {section_key}: {section_data['title']}")
        ln(thin)
        for ctrl in section_data["controls"]:
            entry  = state["controls"].get(ctrl["id"], {})
            status = entry.get("status", "pending")
            note   = entry.get("note", "")
            label  = status_label.get(status, "PENDING")
            ln(f"  [{label:<15}]  {ctrl['id']:<10}  {ctrl['title']}")
            if note:
                ln(f"                      Note: {note}")

    # Non-compliant focus list
    ln()
    ln(border)
    ln("  REMEDIATION FOCUS — Non-Compliant & Partial Controls")
    ln(border)
    all_controls = get_all_controls()
    flagged = [
        c for c in all_controls
        if state["controls"].get(c["id"], {}).get("status") in ("non_compliant", "partial")
    ]
    if flagged:
        for ctrl in flagged:
            s    = state["controls"][ctrl["id"]]
            note = s.get("note", "No notes provided.")
            ln(f"  [{s['status'].upper():<15}]  {ctrl['id']:<10}  {ctrl['title']}")
            ln(f"                      Section : {ctrl['section']} — {ctrl['section_title']}")
            ln(f"                      Note    : {note}")
            ln()
    else:
        ln("  No non-compliant or partial controls found.")

    ln()
    ln(border)
    ln("  END OF REPORT")
    ln(border)

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return filename
