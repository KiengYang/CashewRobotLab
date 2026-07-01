---
tags: [hardware, software, manipulation]
---

# Pickup Mechanism

## Goal
Reliably pick up fallen cashew nuts of varying size, shape, and orientation from the ground without damaging them, at a viable cycle time for field operation.

## Candidate Designs
- Suction-based end effector
- Mechanical gripper/scoop
- Brush + conveyor intake
- Vacuum + roller combination

## Control
- Perception-guided targeting (position from [[Perception System]])
- Closed-loop pickup verification (confirm nut captured before moving on)

## Simulation & Prototyping
- PyBullet for rapid mechanism testing (grasp/scoop dynamics)
- Physical prototype testing logged via [[Hardware Test Report Template]]

## Metrics
- Pickup success rate by nut size/orientation class
- Cycle time per pickup
- Damage rate (nuts cracked/crushed)

## Open Questions
- Effector wear/maintenance in dusty orchard conditions
- Handling nuts partially buried in leaf litter

## Related
- [[CAD Design]]
- [[Separation Mechanism]]
