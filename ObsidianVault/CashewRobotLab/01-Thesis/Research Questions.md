---
tags: [thesis, research-questions]
---

# Research Questions

## Primary Research Question
How can a mobile robot autonomously and reliably detect, collect, and separate fallen cashew nuts from debris in unstructured orchard terrain under supervised autonomy?

## Sub-Questions
1. **Perception**: What sensing modality/model combination best discriminates fallen cashew nuts from leaves, soil, and other debris under variable outdoor lighting?
2. **Navigation**: How should the robot plan coverage paths and handle unstructured, sloped, or obstacle-dense orchard terrain?
3. **Pickup Mechanism**: What end-effector design reliably picks up nuts of varying size/orientation without damage, at acceptable cycle time?
4. **Separation Mechanism**: How can nuts be separated from co-collected debris (leaves, twigs, stones) on-board or post-collection?
5. **Supervised Autonomy**: What level and mode of human supervision (remote monitoring, exception handling, teleoperation fallback) balances autonomy with reliability in this unstructured environment?
6. **Embedded System**: What compute/sensor/actuator architecture meets the power, cost, and real-time constraints of a field-deployable unit?

## Hypotheses
- H1: A vision-based detector fine-tuned on orchard-specific data will outperform generic object detectors for cashew nut/debris discrimination.
- H2: A hybrid coverage + reactive obstacle-avoidance planner will achieve higher area coverage than pure coverage planning in unstructured terrain.
- H3: A supervised-autonomy mode with exception-based human intervention reduces failure rate versus full autonomy without materially increasing operator workload.

## Success Criteria / Metrics
- Detection precision/recall on held-out orchard dataset
- Pickup success rate (%) across nut size/orientation classes
- Separation purity (nuts vs. debris ratio in output bin)
- Coverage efficiency (% area covered per unit time/energy)
- Operator interventions per hour of operation

## Scope & Boundaries
Document what is explicitly out of scope (e.g., tree-mounted harvesting, multi-robot coordination) to keep thesis scope defensible.
