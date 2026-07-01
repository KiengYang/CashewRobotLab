---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Collection Mechanism Concepts

## Purpose
Brainstorm future collection mechanism concepts while keeping Phase 1 focused on a stable mobile base.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Fallen Cashew Nut Collection]]
- [[Unstructured Orchard Environment]]

## Key Design Decisions
- Do not build the full collection mechanism until the mobile base is stable.
- Reserve mounting space, payload capacity, and power for future collection hardware.
- Consider collection and separation as linked systems, not isolated modules.

## Candidate Concepts
- Front passive scoop: simple, but may collect soil and leaves.
- Rotating brush collector: can sweep fallen cashews inward, but may damage fruit or collect debris.
- Conveyor intake: controlled collection path, but mechanically larger.
- Vacuum-assisted pickup: possible for small objects, but power and clogging are concerns.
- Gripper/picker: selective, but likely slow for many fallen objects.

## Engineering Assumptions
- Fallen cashews may be mixed with leaves, soil, stones, and other debris.
- The future mechanism should not destabilize the base.
- Collection height and intake geometry depend on field observation.
- Separation may require a later mechanism after pickup.

## Calculations Needed
- Target collection rate.
- Intake width.
- Pickup force/torque.
- Debris load estimate.
- Payload bin volume.
- Added mass and center-of-mass shift.
- Power requirement for active collector.

## TODOs for Missing Data
- TODO: Define whether collecting cashew apple, nut, or both.
- TODO: Measure typical cashew size, mass, and shape.
- TODO: Observe orchard ground conditions.
- TODO: Find literature on fallen fruit/nut collection robots.
- TODO: Define acceptable damage rate.
- TODO: Define separation requirements.

## Phase 1 Output / Deliverables
- [ ] Collection concept comparison table.
- [ ] Reserved chassis mounting zone.
- [ ] Payload and power allowance estimate.
- [ ] List of field measurements needed.
