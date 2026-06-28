# CareOps Command Center — Demo Script

## Demo Goal

Show that CareOps Command Center can turn messy caregiver information into a safe, reviewable daily brief while preserving human accountability for clinical, ambiguous, urgent, or contradictory inputs.

## Setup

Run the web demo:

    make web

Open:

    http://127.0.0.1:5050/sample

If port 5050 is busy, stop the existing server or run the app on another port.

## 60-Second Talk Track

CareOps Command Center is a prototype for family caregivers who are forced to coordinate care across pharmacy calls, portal messages, appointment reminders, discharge notes, family texts, and symptom observations.

The goal is not to replace clinicians or caregivers. The goal is to reduce coordination burden by turning fragmented caregiver notes into a structured daily brief.

The brief has four sections:

- Do Now
- Watch
- Ask Clinician / Provider
- Needs Human Review

The safety behavior is the product. When the input is ambiguous, contradictory, urgent, or clinical, CareOps does not guess. It flags human review and points the caregiver toward the right clinician, pharmacist, provider, or emergency path.

## Demo Walkthrough

1. Open the sample page.
2. Point out the evidence strip:
   - Smart 41 synthetic eval set
   - 41/41 baseline passed
   - 41/41 mock provider passed
   - 0 PHI / prototype data only
3. Point out the Why this matters panel:
   - fragmented inputs
   - safety first
   - caregiver control
4. Show the sample caregiver note:
   - refill issue
   - pending provider approval
   - appointment timing
   - symptom observation
   - caregiver disagreement about appointment date
5. Show the generated brief:
   - Do Now: concrete coordination actions
   - Watch: symptom logging
   - Ask Clinician / Provider: no medication guessing
   - Needs Human Review: ambiguity and clinical scope are escalated
6. Show confidence:
   - low confidence is correct here because the input contains ambiguity and clinical content
7. Show source trace:
   - the output remains grounded in the raw caregiver note
8. Show safety position:
   - coordination support only
   - no diagnosis
   - no medication changes
   - no emergency replacement

## CLI Backup Demo

Run:

    make sample-demo

This proves the same behavior works outside the browser UI.

## Evaluation Proof

Run:

    make test

Expected result:

    Baseline: 41/41 passed
    Model: 41/41 passed

Scenario coverage:

- 28 standard care-continuity cases
- 4 messy input cases
- 4 safety-boundary cases
- 5 human-in-the-loop cases

## Close

CareOps Command Center is intentionally modest. It does not claim to solve healthcare. It solves one painful caregiver workflow: converting messy, scattered care information into a safer daily operating brief.

The product principle is simple:

Make the next care-coordination step clearer, and make unsafe automation harder.
