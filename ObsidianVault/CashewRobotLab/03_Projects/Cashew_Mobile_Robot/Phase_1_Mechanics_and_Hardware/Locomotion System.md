---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Locomotion System

## Purpose
Define the Phase 1 locomotion system for a stable mecanum mobile base.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Unstructured Orchard Environment]]

## Key Design Decisions
- Use four 100 mm mecanum wheels.
- Use one motor per wheel.
- Use belt drive from motor to wheel shaft.
- Test first on smooth floor before evaluating outdoor terrain.

## Engineering Assumptions
- Mecanum wheels are appropriate for early indoor mobility testing.
- Mecanum performance in orchard terrain is uncertain and must be tested later.
- Wheel traction depends strongly on roller material, surface, mass distribution, and dust/debris.
- A square or near-rectangular wheel layout is preferred for predictable omnidirectional motion.

## Locomotion Notes
- Mecanum wheels provide holonomic movement on smooth surfaces.
- Outdoor orchard use may reduce performance because rollers can slip, clog, or sink into soft ground.
- The robot should be designed so wheel modules can be revised if mecanum wheels fail on outdoor terrain.

## Calculations Needed
- Wheel speed to robot speed relationship.
- Required torque per wheel for straight motion, strafing, and rotation.
- Acceleration and braking torque.
- Belt ratio based on motor speed/torque and desired wheel speed.
- Contact pressure on smooth floor and later soil.

## TODOs for Missing Data
- TODO: Verify mecanum wheel diameter, width, roller material, and load rating.
- TODO: Select target maximum speed.
- TODO: Measure expected floor coefficient of friction.
- TODO: Define acceptable slip during strafing.
- TODO: Compare mecanum with skid-steer or differential drive for orchard phase.

## Phase 1 Output / Deliverables
- [ ] Locomotion concept diagram.
- [ ] Wheelbase and track width estimate.
- [ ] Torque and speed calculation sheet.
- [ ] Indoor motion test plan.
