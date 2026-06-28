# CareOps Command Center — Release Checklist

## Pre-Demo Checks

Run:

    git status
    make test
    make sample-demo

Expected:

- Working tree is clean
- Baseline eval passes 41/41
- Mock provider eval passes 41/41
- Sample CLI demo produces a structured daily brief

## Web Demo Check

Run:

    make web

Open:

    http://127.0.0.1:5050/sample

Verify the page shows:

- CareOps Command Center title
- Smart 41 evidence strip
- Why this matters panel
- Caregiver notes input
- CareOps Daily Brief output
- Confidence
- Source Trace
- Safety Position

## Safety Check

Confirm the demo clearly states:

- Prototype coordination support only
- No diagnosis
- No medication changes
- No emergency replacement
- No clinician, pharmacist, or provider replacement
- No real PHI used

## Documentation Check

Confirm these files exist:

- README.md
- docs/product_brief.md
- docs/validation_plan.md
- docs/eval_summary.md
- docs/pitch.md
- docs/demo_script.md
- docs/release_checklist.md

## Submission Narrative

The core story:

CareOps Command Center helps family caregivers turn fragmented care information into a safe, reviewable daily brief.

The product principle:

Make the next care-coordination step clearer, and make unsafe automation harder.

## Known Prototype Limits

- Synthetic scenarios only
- Local mock-AI mode by default
- No production authentication
- No persistent storage
- No EHR, pharmacy, or portal integration
- No real PHI handling
- Not a medical device
- Not clinical decision support

## Final Sanity Command

Run:

    git --no-pager log --oneline -10
    git status
