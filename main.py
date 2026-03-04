#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║      ISO 27001:2022 Compliance Checker                          ║
║      by Md Rahat Rahman Akas                                    ║
║      ISO 27001 Lead Auditor | GRC & SOC Operations             ║
╚══════════════════════════════════════════════════════════════════╝

Usage:
    python main.py

Navigate menus to assess, review, and export your ISO 27001 gap analysis.
"""

import sys
import os
from checker import (
    load_state, save_state, set_control_status,
    compute_score, STATUS_OPTIONS, colored, bold,
    RESET, BOLD
)
from data.controls import CLAUSES, ANNEX_A
from report_generator import generate_report

# ─── Helpers ────────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def print_banner():
    print(f"""{BOLD}
╔══════════════════════════════════════════════════════════════════╗
║         ISO 27001:2022  COMPLIANCE CHECKER  v1.0               ║
║         Md Rahat Rahman Akas · Lead Auditor · GRC & SOC        ║
╚══════════════════════════════════════════════════════════════════╝{RESET}""")


def print_score_bar(score_data: dict):
    pct   = score_data["score"]
    comp  = score_data["completion_pct"]
    bar_w = 40
    filled = int(bar_w * pct / 100)
    bar   = "█" * filled + "░" * (bar_w - filled)

    color = "\033[92m" if pct >= 75 else ("\033[93m" if pct >= 40 else "\033[91m")
    print(f"\n  Compliance Score  : {color}{bar}{RESET}  {color}{pct}%{RESET}")
    print(f"  Assessment Cover  : {comp}% complete  "
          f"({score_data['total'] - score_data['counts']['pending']}/{score_data['total']} controls)\n")
    c = score_data["counts"]
    print(f"  {colored('✅ Compliant','compliant')} {c['compliant']}   "
          f"{colored('⚠️  Partial','partial')} {c['partial']}   "
          f"{colored('❌ Non-Compliant','non_compliant')} {c['non_compliant']}   "
          f"{colored('➖ N/A','not_applicable')} {c['not_applicable']}   "
          f"{colored('🔵 Pending','pending')} {c['pending']}")


def prompt_yn(msg: str) -> bool:
    return input(f"\n  {msg} [y/n]: ").strip().lower() == "y"


# ─── Setup ──────────────────────────────────────────────────────────────────

def setup_org(state: dict):
    clear(); print_banner()
    print(f"\n  {bold('First-Time Setup')}\n  {'─'*50}")
    state["meta"]["org"]      = input("  Organization name  : ").strip()
    state["meta"]["auditor"]  = input("  Auditor name       : ").strip()
    from datetime import datetime
    state["meta"]["started"]  = datetime.now().strftime("%Y-%m-%d")
    save_state(state)
    print(f"\n  {colored('✅ Profile saved!', 'compliant')}")
    input("\n  Press Enter to continue...")


# ─── Assessment ─────────────────────────────────────────────────────────────

def assess_section(state: dict, section_key: str, section_data: dict):
    controls = section_data["controls"]
    i = 0
    while i < len(controls):
        ctrl   = controls[i]
        entry  = state["controls"].get(ctrl["id"], {})
        clear()
        print_banner()
        progress = f"Control {i+1}/{len(controls)} · {section_key}: {section_data['title']}"
        print(f"\n  {bold(progress)}")
        print(f"  {'─'*60}")
        print(f"\n  {bold(ctrl['id'])}  {ctrl['title']}")
        if "description" in ctrl:
            print(f"\n  {ctrl['description']}\n")
        current = entry.get("status", "pending")
        print(f"  Current status: {colored(current.upper(), current)}")
        print(f"\n  {'─'*40}")
        for key, (val, label) in STATUS_OPTIONS.items():
            print(f"    {key}. {label}")
        print(f"    s. Skip    b. Back    q. Quit to menu")

        choice = input("\n  Select: ").strip().lower()

        if choice in STATUS_OPTIONS:
            status = STATUS_OPTIONS[choice][0]
            note   = input("  Add a note (optional, press Enter to skip): ").strip()
            set_control_status(state, ctrl["id"], status, note)
            save_state(state)
            print(f"\n  {colored('Saved ✓', 'compliant')}")
            i += 1
        elif choice == "b":
            if i > 0:
                i -= 1
        elif choice == "s":
            i += 1
        elif choice == "q":
            break
        else:
            print("  Invalid choice — try again.")


def menu_assess(state: dict):
    sections = {}
    for k, v in CLAUSES.items():
        sections[f"Clause {k}"] = v
    sections.update(ANNEX_A)

    keys   = list(sections.keys())
    page   = 0
    per_pg = 8

    while True:
        clear(); print_banner()
        score_data = compute_score(state)
        print_score_bar(score_data)
        total_sections = len(keys)
        start = page * per_pg
        end   = min(start + per_pg, total_sections)
        slice_keys = keys[start:end]

        print(f"\n  {bold('SELECT A SECTION TO ASSESS')}  (page {page+1}/{-(-total_sections//per_pg)})")
        print(f"  {'─'*55}")
        for idx, k in enumerate(slice_keys, start=1):
            sec   = sections[k]
            ctrl_ids = [c["id"] for c in sec["controls"]]
            done  = sum(1 for cid in ctrl_ids if cid in state["controls"])
            total = len(ctrl_ids)
            bar   = ("█" * done + "░" * (total - done))[:20]
            print(f"    {idx:>2}. {k:<12}  {sec['title']:<38}  {bar}  {done}/{total}")

        print(f"\n    n. Next page    p. Prev page    q. Back to main menu")
        choice = input("\n  Select section number: ").strip().lower()

        if choice == "q":
            break
        elif choice == "n":
            if end < total_sections: page += 1
        elif choice == "p":
            if page > 0: page -= 1
        elif choice.isdigit() and 1 <= int(choice) <= len(slice_keys):
            key = slice_keys[int(choice) - 1]
            assess_section(state, key, sections[key])


# ─── Review ─────────────────────────────────────────────────────────────────

def menu_review(state: dict):
    clear(); print_banner()
    score_data = compute_score(state)
    print_score_bar(score_data)

    filter_choice = input("\n  Filter: [1] All  [2] Non-Compliant  [3] Partial  [4] Pending  → ").strip()
    filter_map = {"2": "non_compliant", "3": "partial", "4": "pending"}
    filter_status = filter_map.get(filter_choice)

    from checker import get_all_controls
    all_controls = get_all_controls()
    last_section = None
    found = 0

    for ctrl in all_controls:
        entry  = state["controls"].get(ctrl["id"], {})
        status = entry.get("status", "pending")
        if filter_status and status != filter_status:
            continue
        if ctrl["section"] != last_section:
            print(f"\n  {bold(ctrl['section'] + ' — ' + ctrl['section_title'])}")
            print(f"  {'─'*55}")
            last_section = ctrl["section"]
        note = entry.get("note", "")
        note_str = f"  ↳ {note}" if note else ""
        print(f"    {ctrl['id']:<10}  {colored(status.upper()[:3], status):<20}  {ctrl['title']}")
        if note_str:
            print(f"               {note_str}")
        found += 1

    if found == 0:
        print(f"\n  {colored('No controls match this filter.', 'not_applicable')}")

    input("\n  Press Enter to return to menu...")


# ─── Main Menu ───────────────────────────────────────────────────────────────

def main():
    state = load_state()

    # First run setup
    if not state["meta"].get("org"):
        setup_org(state)

    while True:
        clear(); print_banner()
        score_data = compute_score(state)
        print_score_bar(score_data)
        print(f"  Organisation: {bold(state['meta'].get('org',''))}   "
              f"Auditor: {bold(state['meta'].get('auditor',''))}")
        print(f"\n  {'─'*55}")
        print(f"    {bold('1.')} 📋  Start / Continue Assessment")
        print(f"    {bold('2.')} 🔍  Review Controls")
        print(f"    {bold('3.')} 📄  Export Compliance Report")
        print(f"    {bold('4.')} ⚙️   Update Organisation / Auditor Info")
        print(f"    {bold('5.')} 🗑️   Reset All Data")
        print(f"    {bold('0.')} 🚪  Exit")
        print(f"  {'─'*55}")

        choice = input("\n  Select an option: ").strip()

        if choice == "1":
            menu_assess(state)
        elif choice == "2":
            menu_review(state)
        elif choice == "3":
            path = generate_report(state)
            print(f"\n  {colored('✅ Report saved to: ' + path, 'compliant')}")
            input("  Press Enter to continue...")
        elif choice == "4":
            setup_org(state)
        elif choice == "5":
            if prompt_yn("⚠️  This will erase all progress. Are you sure?"):
                state = {"meta": {}, "controls": {}}
                save_state(state)
                setup_org(state)
        elif choice == "0":
            print(f"\n  {bold('Goodbye! Stay secure. 🔐')}\n")
            sys.exit(0)
        else:
            print("  Invalid option. Try again.")


if __name__ == "__main__":
    main()
