#!/usr/bin/env python3
"""
Salesforce Agentforce & Data Cloud — Interactive Prospecting Agent

A CLI tool for Salesforce specialists to quickly access target accounts,
messaging playbooks, persona-based talk tracks, and outreach templates.
"""

import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ─── Data Loading ───────────────────────────────────────────────────────────

def load_json(filename):
    path = os.path.join(SCRIPT_DIR, filename)
    with open(path, "r") as f:
        return json.load(f)


def load_accounts():
    return load_json("accounts/target_accounts.json")


def load_personas():
    return load_json("accounts/persona_map.json")


# ─── Display Helpers ────────────────────────────────────────────────────────

BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"
RESET = "\033[0m"


def header(text):
    print(f"\n{BOLD}{CYAN}{'═' * 60}{RESET}")
    print(f"{BOLD}{CYAN}  {text}{RESET}")
    print(f"{BOLD}{CYAN}{'═' * 60}{RESET}\n")


def subheader(text):
    print(f"\n{BOLD}{GREEN}▸ {text}{RESET}")
    print(f"{GREEN}{'─' * 50}{RESET}")


def highlight(label, value):
    print(f"  {BOLD}{label}:{RESET} {value}")


def warn(text):
    print(f"{YELLOW}  ⚠ {text}{RESET}")


def bullet(text):
    print(f"  • {text}")


# ─── Core Features ──────────────────────────────────────────────────────────

def show_all_accounts(data):
    """Display all target accounts by tier."""
    header("TARGET ACCOUNTS — PRIORITIZED LIST")

    for tier_key, tier_label in [
        ("tier_1_accounts", "TIER 1 — TOP PRIORITY"),
        ("tier_2_accounts", "TIER 2 — HIGH PRIORITY"),
        ("tier_3_emerging_accounts", "TIER 3 — EMERGING"),
    ]:
        subheader(tier_label)
        accounts = data.get(tier_key, [])
        for i, acct in enumerate(accounts, 1):
            name = acct["company"]
            industry = acct.get("industry", "N/A")
            score = acct.get("priority_score", "—")
            print(f"  {BOLD}{i:2d}. {name}{RESET}  {DIM}({industry}) — Score: {score}{RESET}")
        print()


def show_account_detail(data, query):
    """Show full detail for a specific account."""
    all_accounts = (
        data.get("tier_1_accounts", [])
        + data.get("tier_2_accounts", [])
        + data.get("tier_3_emerging_accounts", [])
    )

    query_lower = query.lower().strip()
    matches = [a for a in all_accounts if query_lower in a["company"].lower()]

    if not matches:
        print(f"\n{RED}  No account found matching '{query}'. Try a partial name.{RESET}")
        return

    for acct in matches:
        header(f"ACCOUNT BRIEF — {acct['company'].upper()}")
        highlight("Company", acct["company"])
        highlight("Industry", acct.get("industry", "N/A"))
        if "employees" in acct:
            highlight("Employees", acct["employees"])
        if "revenue" in acct:
            highlight("Revenue", acct["revenue"])
        highlight("Priority Score", acct.get("priority_score", "—"))

        if "existing_salesforce" in acct:
            highlight("Existing Salesforce", acct["existing_salesforce"])

        if "why_agentforce" in acct:
            subheader("Why Agentforce")
            print(f"  {acct['why_agentforce']}")

        if "why_data_cloud" in acct:
            subheader("Why Data Cloud")
            print(f"  {acct['why_data_cloud']}")

        if "why_fit" in acct:
            subheader("Why This Account Fits")
            print(f"  {acct['why_fit']}")

        if "key_personas" in acct:
            subheader("Key Personas to Target")
            for p in acct["key_personas"]:
                bullet(p)

        if "trigger_events" in acct:
            subheader("Trigger Events")
            for t in acct["trigger_events"]:
                bullet(t)

        print()


def show_persona_talk_track(personas, query):
    """Show messaging by persona."""
    query_lower = query.lower().strip()
    found = False

    for key, persona in personas["personas"].items():
        titles = [t.lower() for t in persona["title_variants"]]
        if any(query_lower in t for t in titles) or query_lower in key.replace("_", " "):
            found = True
            header(f"PERSONA TALK TRACK — {persona['title_variants'][0].upper()}")

            highlight("Title Variants", ", ".join(persona["title_variants"]))

            subheader("Their Priorities")
            for p in persona["priorities"]:
                bullet(p)

            subheader("Agentforce Message")
            print(f"  \"{persona['agentforce_message']}\"")

            subheader("Data Cloud Message")
            print(f"  \"{persona['data_cloud_message']}\"")

            subheader("Pain Points")
            for p in persona["pain_points"]:
                bullet(p)

            subheader("Metrics They Care About")
            for m in persona["metrics_they_care_about"]:
                bullet(m)

            print()

    if not found:
        print(f"\n{RED}  No persona found matching '{query}'.{RESET}")
        print(f"  Available: CIO, CDO, VP CX, VP Digital, CFO/COO\n")


def show_quick_pitch(product):
    """Show quick elevator pitches."""
    product_lower = product.lower().strip()

    if "agent" in product_lower:
        header("AGENTFORCE — QUICK PITCH")
        print(f"""  {BOLD}30-Second Elevator Pitch:{RESET}

  "Agentforce is Salesforce's autonomous AI agent platform that resolves
  customer and employee requests without human intervention — grounded in
  your trusted CRM data, with built-in guardrails, and deployed on the
  platform your teams already know. Companies are seeing 40-60% of service
  interactions fully automated while actually improving CSAT."

  {BOLD}Key Stats:{RESET}
  • 50-70% autonomous resolution rate
  • 40-60% reduction in cost-per-interaction
  • 4-6 week deployment timeline
  • 90%+ accuracy grounded in customer data
  • 3-5x ROI in first year
""")

    elif "data" in product_lower:
        header("DATA CLOUD — QUICK PITCH")
        print(f"""  {BOLD}30-Second Elevator Pitch:{RESET}

  "Salesforce Data Cloud unifies all your customer data — from any source,
  in real time — into a single, actionable customer profile. It powers
  personalization, automation, analytics, and Agentforce, all without moving
  data out of your existing infrastructure via zero-copy architecture."

  {BOLD}Key Stats:{RESET}
  • 30% increase in marketing ROI
  • 25% improvement in cross-sell / upsell
  • 40% reduction in data integration costs
  • Sub-second real-time profile updates
  • 50%+ improvement in identity resolution
""")

    elif "combined" in product_lower or "both" in product_lower:
        header("COMBINED PITCH — AGENTFORCE + DATA CLOUD")
        print(f"""  {BOLD}The Flywheel Story:{RESET}

  "Two trends we see everywhere: customer data is more fragmented than
  ever, and everyone wants AI agents but the data foundation isn't there.
  These aren't separate problems — they're the same problem.

  Data Cloud unifies your customer data into a real-time profile.
  Agentforce uses that profile to power autonomous AI agents that actually
  resolve customer issues. Together, they create a flywheel: better data →
  smarter agents → better experiences → richer data."

  {BOLD}Without Data Cloud{RESET}  → Agentforce has limited context
  {BOLD}Without Agentforce{RESET} → Data Cloud insights sit in dashboards
  {BOLD}Together{RESET}            → Autonomous, personalized experiences at scale
""")
    else:
        print(f"\n  Options: {BOLD}agentforce{RESET}, {BOLD}data cloud{RESET}, or {BOLD}combined{RESET}\n")


def show_objection_response(query):
    """Quick objection lookup."""
    objections = {
        "chatbot": (
            "We already have a chatbot",
            "Your current solution likely deflects 10-15% of issues. Agentforce RESOLVES 50-70%. "
            "It doesn't just answer questions — it takes action: process returns, update accounts, "
            "schedule appointments. Would a side-by-side comparison be valuable?"
        ),
        "building": (
            "We're building our own AI",
            "Many customers started there. Building a customer-facing AI agent requires the model (you have it), "
            "the customer data (in Salesforce), and the trust layer (guardrails + compliance). Agentforce brings "
            "all three together natively. Custom builds typically take 6-12 months for a fraction of the functionality."
        ),
        "risky": (
            "AI is too risky",
            "That's exactly why we built the Einstein Trust Layer. Every response is grounded in YOUR verified data — "
            "not the open internet. PII masking, toxicity filtering, complete audit trails, and human escalation "
            "are all built in. You define what the agent can and cannot do."
        ),
        "budget": (
            "No budget",
            "What's your current cost-per-interaction? Most enterprises are at $8-15. Agentforce handles those "
            "same interactions for a fraction. Full ROI typically in 6-9 months. Can we build a business case "
            "with your actual numbers?"
        ),
        "warehouse": (
            "We have a data warehouse already",
            "Data Cloud works WITH your warehouse, not against it. Zero-copy architecture connects to Snowflake, "
            "Databricks, BigQuery natively — your data stays where it is. Think of Data Cloud as the activation "
            "layer that turns your warehouse investment into personalized experiences and AI agents."
        ),
        "cdp": (
            "We tried a CDP before",
            "Most CDPs failed because they were bolted onto the CRM as a separate marketing tool. Data Cloud is "
            "NATIVE to Salesforce — the unified profile is available in Service, Sales, Marketing, and Agentforce. "
            "It's connective tissue, not another silo."
        ),
        "quality": (
            "Our data quality is too poor",
            "That's actually the perfect reason to start. Data Cloud includes identity resolution, harmonization, "
            "and quality tools built in. It doesn't need perfect data — it makes your data better. Most customers "
            "see meaningful improvements within 60 days."
        ),
        "expensive": (
            "Salesforce is too expensive",
            "Let's flip the lens: what's the cost of every human-handled interaction that could be autonomous? "
            "Every misdirected campaign? Every churned customer you didn't see coming? Customers typically find "
            "3-5x ROI when we build the case with real numbers. 30 minutes to explore?"
        ),
    }

    query_lower = query.lower().strip()
    found = False

    for key, (objection, response) in objections.items():
        if query_lower in key or key in query_lower:
            found = True
            subheader(f"Objection: \"{objection}\"")
            print(f"\n  {BOLD}Response:{RESET}")
            print(f"  {response}\n")

    if not found:
        print(f"\n  {BOLD}Available objection keywords:{RESET}")
        for key, (objection, _) in objections.items():
            print(f"    {BOLD}{key:12s}{RESET} → \"{objection}\"")
        print()


def generate_prep_sheet(data, personas, query):
    """Generate a pre-call prep sheet for an account."""
    all_accounts = (
        data.get("tier_1_accounts", [])
        + data.get("tier_2_accounts", [])
        + data.get("tier_3_emerging_accounts", [])
    )

    query_lower = query.lower().strip()
    matches = [a for a in all_accounts if query_lower in a["company"].lower()]

    if not matches:
        print(f"\n{RED}  No account found matching '{query}'.{RESET}")
        return

    acct = matches[0]
    header(f"PRE-CALL PREP SHEET — {acct['company'].upper()}")

    print(f"  {BOLD}{'─' * 50}{RESET}")
    highlight("Account", acct["company"])
    highlight("Industry", acct.get("industry", "N/A"))
    highlight("Priority Score", acct.get("priority_score", "—"))
    if "existing_salesforce" in acct:
        highlight("Current Salesforce", acct["existing_salesforce"])
    print(f"  {BOLD}{'─' * 50}{RESET}")

    if "trigger_events" in acct:
        subheader("TRIGGER EVENTS (conversation openers)")
        for t in acct["trigger_events"]:
            bullet(t)

    subheader("AGENTFORCE ANGLE")
    if "why_agentforce" in acct:
        print(f"  {acct['why_agentforce']}")
    elif "why_fit" in acct:
        print(f"  {acct['why_fit']}")

    subheader("DATA CLOUD ANGLE")
    if "why_data_cloud" in acct:
        print(f"  {acct['why_data_cloud']}")

    if "key_personas" in acct:
        subheader("WHO TO CALL & WHAT TO SAY")
        for persona_title in acct["key_personas"]:
            print(f"\n  {BOLD}{persona_title}{RESET}")
            # Try to match persona
            for key, persona in personas["personas"].items():
                titles_lower = [t.lower() for t in persona["title_variants"]]
                if any(persona_title.lower() in t or t in persona_title.lower() for t in titles_lower):
                    print(f"    Agentforce msg: \"{persona['agentforce_message'][:120]}...\"")
                    print(f"    Pain points: {', '.join(persona['pain_points'][:2])}")
                    break

    subheader("DISCOVERY QUESTIONS TO ASK")
    bullet("How are customer service interactions handled today?")
    bullet("How many systems contain customer data?")
    bullet("What's your current cost-per-interaction?")
    bullet("What % of inquiries are resolved without a human?")
    bullet("Where does AI / service automation sit on your priority list?")

    subheader("POTENTIAL OBJECTIONS TO PREPARE FOR")
    if "Healthcare" in acct.get("industry", ""):
        bullet("\"AI is too risky for healthcare\" → Trust Layer + HIPAA compliance")
        bullet("\"Our data quality is poor\" → Data Cloud improves data quality")
    elif "Financial" in acct.get("industry", ""):
        bullet("\"Regulatory risk\" → Einstein Trust Layer + audit trails")
        bullet("\"We're building our own\" → Time-to-value comparison")
    elif "Retail" in acct.get("industry", ""):
        bullet("\"We have a chatbot\" → Resolution vs deflection comparison")
        bullet("\"We have a CDP\" → Native Salesforce advantage")
    else:
        bullet("\"We have a chatbot\" → Resolution vs deflection")
        bullet("\"No budget\" → ROI business case")
        bullet("\"Building our own\" → Time-to-value")

    print()


# ─── Main Menu ──────────────────────────────────────────────────────────────

def show_menu():
    header("SALESFORCE PROSPECTING AGENT — Agentforce & Data Cloud")
    print(f"  {BOLD}1{RESET}  View all target accounts")
    print(f"  {BOLD}2{RESET}  Account deep dive          {DIM}(search by name){RESET}")
    print(f"  {BOLD}3{RESET}  Persona talk track          {DIM}(CIO, CDO, VP CX, etc.){RESET}")
    print(f"  {BOLD}4{RESET}  Quick pitch                 {DIM}(agentforce / data cloud / combined){RESET}")
    print(f"  {BOLD}5{RESET}  Objection handler           {DIM}(chatbot, budget, risky, etc.){RESET}")
    print(f"  {BOLD}6{RESET}  Pre-call prep sheet         {DIM}(full account prep){RESET}")
    print(f"  {BOLD}q{RESET}  Quit")
    print()


def main():
    data = load_accounts()
    personas = load_personas()

    show_menu()

    while True:
        try:
            choice = input(f"{CYAN}▸ Choose an option (1-6, q): {RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{DIM}Goodbye!{RESET}")
            break

        if choice == "1":
            show_all_accounts(data)

        elif choice == "2":
            query = input(f"  {CYAN}Account name (partial OK): {RESET}").strip()
            if query:
                show_account_detail(data, query)

        elif choice == "3":
            query = input(f"  {CYAN}Persona (e.g. CIO, CDO, VP CX, CFO): {RESET}").strip()
            if query:
                show_persona_talk_track(personas, query)

        elif choice == "4":
            query = input(f"  {CYAN}Product (agentforce / data cloud / combined): {RESET}").strip()
            if query:
                show_quick_pitch(query)

        elif choice == "5":
            query = input(f"  {CYAN}Objection keyword (chatbot, budget, risky, warehouse, cdp, quality, expensive, building): {RESET}").strip()
            if query:
                show_objection_response(query)

        elif choice == "6":
            query = input(f"  {CYAN}Account name (partial OK): {RESET}").strip()
            if query:
                generate_prep_sheet(data, personas, query)

        elif choice.lower() == "q":
            print(f"\n{DIM}Good luck out there! Go close some deals. 🚀{RESET}\n")
            break

        elif choice == "":
            continue

        else:
            print(f"\n{RED}  Invalid option. Choose 1-6 or q.{RESET}\n")

        show_menu()


if __name__ == "__main__":
    main()
