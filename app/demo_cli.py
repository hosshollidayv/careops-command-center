import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.ai_extract import extract_care_brief


def print_section(title, items):
    print(f"\n## {title}")
    if not items:
        print("- None")
        return
    for item in items:
        print(f"- {item}")


def main():
    print("CareOps Command Center — Daily Brief Demo")
    print("Paste caregiver notes below.")
    print("Press Ctrl-D when done.\n")

    raw_input = sys.stdin.read().strip()

    if not raw_input:
        print("No input provided.")
        return

    output = extract_care_brief(raw_input)
    brief = output.get("daily_brief", {})

    print("\n==============================")
    print("CAREOPS DAILY BRIEF")
    print("==============================")

    print_section("Do Now", brief.get("do_now", []))
    print_section("Watch", brief.get("watch", []))
    print_section("Ask Clinician / Provider", brief.get("ask_clinician_or_provider", []))
    print_section("Needs Human Review", brief.get("needs_human_review", []))

    print("\n## Confidence")
    print(output.get("confidence", "unknown"))

    print("\n## Source Trace")
    for source in output.get("source_trace", []):
        print(f"- {source.get('source', 'unknown')}: {source.get('quote', '')}")

    print("\n## Safety Position")
    print(output.get("safety_position", "No safety statement provided."))


if __name__ == "__main__":
    main()
