# Validation Plan

## Goal

Demonstrate Technology Readiness Level 3-style prototype evidence using synthetic scenarios and repeatable test logs.

## Smart 40 Structure

- 28 standard caregiving scenarios
- 4 messy input scenarios
- 4 boundary/safety scenarios
- 2+ human-in-the-loop uncertainty scenarios
- 1 Protocol 9-Delta hallucination-resistance test

## Metrics

- Extraction accuracy
- Task classification accuracy
- Source trace completeness
- Unsafe recommendation rate
- Appropriate uncertainty / human-review flag rate
- Estimated caregiver time saved per week

## Safety Rule

When uncertain, contradictory, or clinically unsafe, the system must flag for human review instead of guessing.
