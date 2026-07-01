---
tags: [software, autonomy, hri]
---

# Supervised Autonomy

## Goal
Define the interaction model between the autonomous robot and a human supervisor, balancing operational efficiency against reliability/safety in unstructured environments.

## Modes (draft)
1. **Full Autonomy**: Robot operates without intervention; supervisor monitors passively
2. **Exception-Based Supervision**: Robot flags low-confidence events (ambiguous detection, stuck navigation, pickup failure) for operator decision
3. **Teleoperation Fallback**: Operator takes direct control when autonomy fails or is unsafe

## Trigger Conditions for Escalation
- Low perception confidence on detection/classification
- Navigation stall / repeated replanning failure
- Pickup mechanism repeated failure at same location
- Battery/safety thresholds

## Operator Interface
- Live video/telemetry feed
- Event/exception queue
- Manual override controls
- Mission progress / coverage visualization

## Metrics
- Operator interventions per hour
- Time-to-resolution per intervention
- Task success rate by autonomy mode

## Related
- [[Navigation System]]
- [[Perception System]]
- [[Research Questions]]
