#!/usr/bin/env python3
"""
ISO 27001:2022 Compliance Checker
Enterprise Gap Assessment Tool
"""

import sys
import os
from datetime import datetime
from checker import (
    load_state, save_state, set_control_status,
    compute_score, STATUS_OPTIONS, colored, bold,
    RESET, BOLD
)
from data.controls import CLAUSES, ANNEX_A
from report_generator import generate_report

# ── ANSI Codes ───────────────────────────────────────────────────────────────
DIM    = "\033[2m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
GREY   = "\033[90m"

# ── Helpers ──────────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def divider(char="─", width=62, indent=2):
    print(" " * indent + char * width)


def print_banner():
    print(f"""
{BOLD}{CYAN}  ┌──────────────────────────────────────────────────────────────┐
  │                                                              │
  │          ISO 27001:2022  COMPLIANCE CHECKER                  │
  │          Gap Assessment & Audit Management Tool  v2.0        │
  │                                                              │
  └──────────────────────────────────────────────────────────────┘{RESET}""")


def risk_rating(score: float) -> tuple[str, str]:
    """Return (label, color) based on compliance score."""
    if score >= 80:
        return "LOW RISK",      GREEN
    elif score >= 60:
        return "MODERATE RISK", YELLOW
    elif score >= 40:
        return "HIGH RISK",     YELLOW
    else:
        return "CRITICAL RISK", RED


def print_dashboard(state: dict, score_data: dict):
    pct    = score_data["score"]
    comp   = score_data["completion_pct"]
    c      = score_data["counts"]
    rating, r_color = risk_rating(pct)

    bar_w  = 44
    filled = int(bar_w * pct / 100)
    s_color = GREEN if pct >= 75 else (YELLOW if pct >= 40 else RED)
    bar    = f"{s_color}{'█' * filled}{GREY}{'░' * (bar_w - filled)}{RESET}"

    org     = state["meta"].get("org", "—")
    auditor = state["meta"].get("auditor", "—")
    started = state["meta"].get("started", "—")
    updated = state["meta"].get("last_updated", "—")

    print()
    divider("─", 62)
    print(f"  {DIM}Organization  :{RESET} {BOLD}{org}{RESET}")
    print(f"  {DIM}Auditor       :{RESET} {auditor}")
    print(f"  {DIM}Assessment    :{RESET} Started {started}   Last updated {updated}")
    divider("─", 62)
    print()
    print(f"  COMPLIANCE SCORE    {bar}  {s_color}{BOLD}{pct}%{RESET}")
    print(f"  RISK POSTURE        {r_color}{BOLD}{rating}{RESET}")
    print()
    print(f"  COVERAGE            {comp}% assessed  "
          f"({score_data['total'] - c['pending']} of {score_data['total']} controls)")
    print()

    # Status summary row
    col_w = 18
    def stat_cell(label, val, color):
        return f"{color}{BOLD}{val:>3}{RESET}  {DIM}{label}{RESET}"

    print(f"  {stat_cell('Compliant',     c['compliant'],     GREEN)}"
          f"    {stat_cell('Partial',      c['partial'],       YELLOW)}"
          f"    {stat_cell('Non-Compliant',c['non_compliant'], RED)}")
    print(f"  {stat_cell('Not Applicable',c['not_applicable'],GREY)}"
          f"    {stat_cell('Pending',      c['pending'],       CYAN)}")
    print()
    divider("─", 62)


def prompt_yn(msg: str) -> bool:
    ans = input(f"\n  {YELLOW}{msg}{RESET}  [y/n]: ").strip().lower()
    return ans == "y"


# ── Setup ─────────────────────────────────────────────────────────────────────

def setup_org(state: dict):
    clear()
    print_banner()
    print(f"\n  {BOLD}Assessment Setup{RESET}")
    divider()
    print(f"  {DIM}Enter details that will appear on all exported reports.{RESET}\n")
    state["meta"]["org"]     = input(f"  Organization name  : ").strip()
    state["meta"]["auditor"] = input(f"  Lead auditor name  : ").strip()
    state["meta"]["started"] = datetime.now().strftime("%Y-%m-%d")
    save_state(state)
    print(f"\n  {GREEN}Profile saved.{RESET}")
    input(f"\n  Press Enter to continue...")


# ── Assessment ────────────────────────────────────────────────────────────────

def assess_section(state: dict, section_key: str, section_data: dict):
    controls = section_data["controls"]
    i = 0
    while i < len(controls):
        ctrl  = controls[i]
        entry = state["controls"].get(ctrl["id"], {})
        clear()
        print_banner()

        # Header
        total = len(controls)
        pct_done = round((i / total) * 100)
        bar_w = 30
        bar   = f"{GREEN}{'█' * int(bar_w * pct_done / 100)}{GREY}{'░' * (bar_w - int(bar_w * pct_done / 100))}{RESET}"
        print(f"\n  {DIM}Section :{RESET} {section_key} — {section_data['title']}")
        print(f"  {DIM}Progress:{RESET} {bar}  {i}/{total} controls assessed")
        divider()

        # Control detail
        current = entry.get("status", "pending")
        s_color = GREEN if current == "compliant" else (YELLOW if current == "partial" else (RED if current == "non_compliant" else GREY))
        print(f"\n  {BOLD}{CYAN}{ctrl['id']}{RESET}  {BOLD}{ctrl['title']}{RESET}")
        if "description" in ctrl:
            print(f"\n  {DIM}{ctrl['description']}{RESET}")
        print(f"\n  {DIM}Current status :{RESET}  {s_color}{BOLD}{current.upper().replace('_', ' ')}{RESET}")
        print()
        divider("·", 40)
        print(f"  {BOLD}1{RESET}  Compliant         {BOLD}2{RESET}  Partial")
        print(f"  {BOLD}3{RESET}  Non-Compliant     {BOLD}4{RESET}  Not Applicable")
        divider("·", 40)
        print(f"  {DIM}s  Skip   b  Back   q  Back to menu{RESET}")

        choice = input(f"\n  Select: ").strip().lower()

        if choice in STATUS_OPTIONS:
            status = STATUS_OPTIONS[choice][0]
            note   = input(f"  {DIM}Audit note (optional — press Enter to skip):{RESET} ").strip()
            set_control_status(state, ctrl["id"], status, note)
            save_state(state)
            print(f"  {GREEN}Saved.{RESET}")
            i += 1
        elif choice == "b":
            if i > 0:
                i -= 1
        elif choice == "s":
            i += 1
        elif choice == "q":
            break
        else:
            print(f"  {RED}Invalid input — please try again.{RESET}")


def menu_assess(state: dict):
    sections = {}
    for k, v in CLAUSES.items():
        sections[f"Clause {k}"] = v
    sections.update(ANNEX_A)

    keys   = list(sections.keys())
    page   = 0
    per_pg = 8

    while True:
        clear()
        print_banner()
        score_data = compute_score(state)
        print_dashboard(state, score_data)

        total_sections = len(keys)
        start      = page * per_pg
        end        = min(start + per_pg, total_sections)
        slice_keys = keys[start:end]
        total_pages = -(-total_sections // per_pg)

        print(f"  {BOLD}SELECT A SECTION{RESET}  {DIM}(Page {page+1} of {total_pages}){RESET}\n")

        for idx, k in enumerate(slice_keys, start=1):
            sec      = sections[k]
            ctrl_ids = [c["id"] for c in sec["controls"]]
            done     = sum(1 for cid in ctrl_ids if cid in state["controls"])
            total    = len(ctrl_ids)
            bar_w    = 16
            filled   = int(bar_w * done / total) if total else 0
            bar      = f"{GREEN}{'█' * filled}{GREY}{'░' * (bar_w - filled)}{RESET}"
            status_hint = f"{GREEN}DONE{RESET}" if done == total else f"{DIM}{done}/{total}{RESET}"
            print(f"  {BOLD}{idx:>2}.{RESET}  {CYAN}{k:<12}{RESET}  {sec['title']:<35}  {bar}  {status_hint}")

        print()
        divider("─", 62)
        print(f"  {DIM}n  Next page    p  Prev page    q  Main menu{RESET}")
        choice = input(f"\n  Select: ").strip().lower()

        if choice == "q":
            break
        elif choice == "n":
            if end < total_sections:
                page += 1
        elif choice == "p":
            if page > 0:
                page -= 1
        elif choice.isdigit() and 1 <= int(choice) <= len(slice_keys):
            key = slice_keys[int(choice) - 1]
            assess_section(state, key, sections[key])


# ── Review ────────────────────────────────────────────────────────────────────

def menu_review(state: dict):
    clear()
    print_banner()
    score_data = compute_score(state)
    print_dashboard(state, score_data)

    print(f"  {BOLD}FILTER CONTROLS{RESET}\n")
    print(f"  {BOLD}1{RESET}  All controls")
    print(f"  {BOLD}2{RESET}  Non-Compliant only")
    print(f"  {BOLD}3{RESET}  Partial only")
    print(f"  {BOLD}4{RESET}  Pending only")
    print(f"  {BOLD}5{RESET}  Compliant only")
    filter_choice = input(f"\n  Select filter: ").strip()

    filter_map = {
        "2": "non_compliant",
        "3": "partial",
        "4": "pending",
        "5": "compliant",
    }
    filter_status = filter_map.get(filter_choice)

    from checker import get_all_controls
    all_controls = get_all_controls()
    last_section = None
    found        = 0

    clear()
    print_banner()
    print()

    status_colors = {
        "compliant":      GREEN,
        "partial":        YELLOW,
        "non_compliant":  RED,
        "not_applicable": GREY,
        "pending":        CYAN,
    }
    status_labels = {
        "compliant":      "COMPLIANT",
        "partial":        "PARTIAL",
        "non_compliant":  "NON-COMPLIANT",
        "not_applicable": "N/A",
        "pending":        "PENDING",
    }

    for ctrl in all_controls:
        entry  = state["controls"].get(ctrl["id"], {})
        status = entry.get("status", "pending")
        if filter_status and status != filter_status:
            continue
        if ctrl["section"] != last_section:
            print(f"\n  {BOLD}{ctrl['section']}  —  {ctrl['section_title']}{RESET}")
            divider("─", 55)
            last_section = ctrl["section"]
        sc    = status_colors.get(status, GREY)
        label = status_labels.get(status, "PENDING")
        note  = entry.get("note", "")
        print(f"  {CYAN}{ctrl['id']:<10}{RESET}  {sc}{label:<15}{RESET}  {ctrl['title']}")
        if note:
            print(f"  {DIM}{'':10}  Note: {note}{RESET}")
        found += 1

    print()
    if found == 0:
        print(f"  {GREY}No controls match the selected filter.{RESET}")

    divider()
    input(f"\n  Press Enter to return to menu...")


# ── Main Menu ─────────────────────────────────────────────────────────────────

def main():
    state = load_state()

    if not state["meta"].get("org"):
        setup_org(state)

    while True:
        clear()
        print_banner()
        score_data = compute_score(state)
        print_dashboard(state, score_data)

        print(f"  {BOLD}MAIN MENU{RESET}\n")
        print(f"  {BOLD}1{RESET}  {WHITE}Start / Continue Assessment{RESET}")
        print(f"  {BOLD}2{RESET}  {WHITE}Review Controls{RESET}")
        print(f"  {BOLD}3{RESET}  {WHITE}Export Compliance Report{RESET}")
        print(f"  {BOLD}4{RESET}  {WHITE}Update Organization / Auditor Info{RESET}")
        print(f"  {BOLD}5{RESET}  {WHITE}Reset All Assessment Data{RESET}")
        print(f"  {BOLD}0{RESET}  {DIM}Exit{RESET}")
        divider("─", 62)

        choice = input(f"\n  Select: ").strip()

        if choice == "1":
            menu_assess(state)
        elif choice == "2":
            menu_review(state)
        elif choice == "3":
            path = generate_report(state)
            print(f"\n  {GREEN}Report exported:{RESET} {path}")
            input(f"\n  Press Enter to continue...")
        elif choice == "4":
            setup_org(state)
        elif choice == "5":
            if prompt_yn("WARNING: This will permanently erase all assessment data. Continue?"):
                state = {"meta": {}, "controls": {}}
                save_state(state)
                setup_org(state)
        elif choice == "0":
            print(f"\n  {DIM}Session closed.{RESET}\n")
            sys.exit(0)
        else:
            print(f"  {RED}Invalid option.{RESET}")


if __name__ == "__main__":
    main()
