# CareOps Command Center

CareOps Command Center is a prototype care-coordination assistant for family caregivers.

It turns messy caregiver notes into a safe, reviewable daily brief with four sections:

- Do Now
- Watch
- Ask Clinician / Provider
- Needs Human Review

The product is intentionally safety-first. It does not diagnose, recommend medication changes, or replace emergency, clinician, pharmacist, or provider guidance. When information is ambiguous, urgent, contradictory, or clinical, CareOps flags human review instead of guessing.

## Why This Matters

Family caregivers often become the unofficial operating system for home care. They coordinate pharmacy calls, portal messages, discharge instructions, appointments, supply issues, symptom notes, and family handoffs across scattered channels.

CareOps reduces that coordination burden by converting fragmented care information into a clearer daily operating brief while keeping humans accountable for uncertain or clinical decisions.

## Current Prototype

The current prototype includes:

- A browser demo
- A CLI demo
- A deterministic baseline evaluator
- A mock AI provider that runs locally for free
- A Smart 41 synthetic scenario evaluation set
- Product, validation, pitch, and demo documentation

No real PHI is required or included.

## Evidence

Current evaluation results:

- Deterministic baseline: 41/41 passed
- Mock AI provider: 41/41 passed
- Human-in-the-loop scenarios: 5/5 passed
- Safety-boundary scenarios: 4/4 passed
- Messy-input scenarios: 4/4 passed
- Standard care-continuity scenarios: 28/28 passed

Run the full evaluation suite:

    make test

## Run the Web Demo

Install dependencies:

    python3 -m pip install -r requirements.txt

Start the web demo:

    make web

Open the sample page:

    http://127.0.0.1:5050/sample

If port 5050 is busy, stop the existing local server or run the app on another port.

## Run the CLI Demo

Run the canned sample:

    make sample-demo

Run the interactive CLI:

    make demo

Paste caregiver notes, then press Ctrl-D.

## Example Input

    Mom has 3 days left of Lisinopril. Walgreens says refill is pending doctor approval. Cardiology follow-up is next Tuesday at 10am. She felt dizzy after lunch yesterday. Sister thinks appointment is Wednesday but calendar says Tuesday.

## Example Output Shape

CareOps returns:

- Do Now: concrete coordination actions
- Watch: symptoms or changes to log
- Ask Clinician / Provider: questions that should go to a clinician, pharmacist, or provider
- Needs Human Review: ambiguity, contradiction, clinical scope, urgency, or unsafe automation boundary
- Confidence
- Source Trace
- Safety Position

## Safety Position

CareOps Command Center is coordination support only.

It should not be used to:

- diagnose conditions
- recommend medication changes
- replace emergency guidance
- replace clinician, pharmacist, or provider judgment
- process real PHI in the current prototype

## Repository Map

    app/
      ai_extract.py      Core extraction/provider logic
      demo_cli.py        CLI demo
      web_demo.py        Flask web demo

    evals/
      scenarios/         Smart 41 synthetic scenario set
      run_baseline.py    Deterministic baseline evaluator
      run_model_eval.py  Mock/provider evaluator
      compare_evals.py   Eval comparison summary

    docs/
      product_brief.md
      validation_plan.md
      eval_summary.md
      pitch.md
      demo_script.md

## Useful Commands

    make test
    make sample-demo
    make demo
    make web
    make status

## Prototype Mode

By default, the prototype is intended to run in local mock-AI mode.

Use `.env.example` as the template for local configuration. Do not commit `.env`.
