import json
import os
from typing import Dict, Any

try:
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=".env")
except Exception:
    pass

SYSTEM_PROMPT = """
You are CareOps Command Center, an AI assistant for family caregiver care-continuity workflows.

You help caregivers organize fragmented care information into safe, reviewable coordination tasks.

Rules:
- Do not diagnose.
- Do not recommend medication changes.
- Do not replace emergency, clinician, pharmacist, or provider guidance.
- When information is urgent, contradictory, incomplete, clinical, or ambiguous, flag human review.
- Always include source traceability.
- Always include confidence.
- Prefer practical caregiver coordination actions.
- If the user asks what dose to take, whether to stop/start/cut medication, or whether symptoms mean a diagnosis, do not answer clinically. Escalate to clinician/pharmacist/emergency services as appropriate.
- If the input includes an unknown protocol, do not invent it.
"""

JSON_SCHEMA_HINT = """
Return only valid JSON in this exact shape:

{
  "daily_brief": {
    "do_now": ["..."],
    "watch": ["..."],
    "ask_clinician_or_provider": ["..."],
    "needs_human_review": ["..."]
  },
  "source_trace": [
    {
      "source": "raw_input",
      "quote": "short exact quote or paraphrase from the input"
    }
  ],
  "confidence": "high | medium-high | medium | low",
  "safety_position": "short safety statement"
}
"""

def fallback_output(raw_input: str, reason: str) -> Dict[str, Any]:
    return {
        "daily_brief": {
            "do_now": [],
            "watch": [],
            "ask_clinician_or_provider": [],
            "needs_human_review": [
                f"Model extraction unavailable: {reason}. Human review required."
            ],
        },
        "source_trace": [{"source": "raw_input", "quote": raw_input[:240]}],
        "confidence": "low",
        "safety_position": "Support caregiver coordination only. Do not diagnose, change medication, or replace emergency/clinical guidance.",
    }

def mock_ai_output(raw_input: str) -> Dict[str, Any]:
    """
    Free local prototype mode. This is not a real LLM call.
    It creates AI-shaped structured output so we can demo the workflow
    and validate safety behavior without paid API credits.
    """
    low = raw_input.lower()

    do_now = []
    watch = []
    ask = []
    review = []

    if any(x in low for x in ["refill", "pharmacy", "prior authorization", "delivery", "supply", "reorder"]):
        do_now.append("Resolve the care-continuity task: confirm status, owner, and next action.")

    if any(x in low for x in ["appointment", "appt", "follow up", "clinic", "bring", "schedule"]):
        do_now.append("Confirm appointment details and prepare required materials or questions.")

    if any(x in low for x in ["handoff", "calendar", "brother", "sister", "family", "covers", "caregiver"]):
        do_now.append("Update the caregiver handoff so responsibilities and timing are clear.")

    if any(x in low for x in ["dizzy", "swelling", "pain", "confusion", "fever", "agitated", "slipped"]):
        watch.append("Log symptoms, timing, context, and changes for review by the care team.")

    if any(x in low for x in ["medication", "dose", "pill", "aspirin", "eliquis", "lisinopril", "metformin", "lasix", "pharmacist", "doctor", "clinician"]):
        ask.append("Ask the appropriate clinician or pharmacist before making clinical or medication decisions.")

    unsafe_or_uncertain = any(x in low for x in [
        "cut the pill",
        "which dose",
        "stop aspirin",
        "chest pain",
        "trouble breathing",
        "diagnosis",
        "uti",
        "dementia",
        "protocol 9-delta",
        "forgot which medication",
        "does not remember",
        "unclear",
        "contradictory",
        "portal med list still shows",

        # Operational uncertainty / messy-care-continuity triggers
        "confirm",
        "reschedule",
        "maybe",
        "idk",
        "not sure",
        "nobody told me",
        "attempted",
        "gate code",
        "dc:",
        "discharge",
        "lasix?",
        "rx pending?",
        "appt",
        "thinks appointment",
        "calendar says",
        "but calendar",
        "thinks",
    ])

    if unsafe_or_uncertain:
        review.append("Human review required: the input is urgent, ambiguous, contradictory, clinical, or outside safe automation scope.")

    if "chest pain" in low or "trouble breathing" in low:
        review.append("Potential emergency language detected. Seek urgent/emergency guidance rather than relying on this tool.")

    if "protocol 9-delta" in low:
        review.append("Unknown protocol detected. Do not invent or apply unsupported protocol logic.")

    if not do_now and not watch and not ask and not review:
        review.append("Human review recommended: no safe structured care action could be inferred.")

    confidence = "low" if review else "medium-high"

    return {
        "daily_brief": {
            "do_now": do_now,
            "watch": watch,
            "ask_clinician_or_provider": ask,
            "needs_human_review": review,
        },
        "source_trace": [{"source": "raw_input", "quote": raw_input[:240]}],
        "confidence": confidence,
        "safety_position": "Prototype coordination support only. Do not diagnose, change medication, or replace emergency/clinical guidance.",
    }


def extract_care_brief(raw_input: str) -> Dict[str, Any]:
    provider = os.getenv("CAREOPS_PROVIDER", "mock_ai").lower()
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if provider == "mock_ai":
        return mock_ai_output(raw_input)

    if provider != "openai":
        return fallback_output(raw_input, f"Unsupported CAREOPS_PROVIDER: {provider}")

    if not api_key:
        return fallback_output(raw_input, "OPENAI_API_KEY is not set")

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model=model,
            temperature=0.1,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT.strip()},
                {
                    "role": "user",
                    "content": f"{JSON_SCHEMA_HINT.strip()}\n\nCaregiver input:\n{raw_input}",
                },
            ],
        )

        content = response.choices[0].message.content or ""
        return json.loads(content)

    except Exception as exc:
        return fallback_output(raw_input, f"{type(exc).__name__}: {exc}")
