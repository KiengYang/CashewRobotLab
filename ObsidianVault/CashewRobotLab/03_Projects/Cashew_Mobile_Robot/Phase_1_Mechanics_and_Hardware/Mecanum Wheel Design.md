---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Mecanum Wheel Design

## Purpose
Document the current mecanum wheel design assumptions and calculations needed for the 100 mm wheel configuration.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Math Model and State Space]]

## Key Design Decisions
- Use four 100 mm mecanum wheels.
- Arrange wheel rollers in the correct mirrored pattern for holonomic motion.
- Use belt-driven wheel shafts rather than direct motor mounting.
- Design wheel modules for serviceability and replacement.
- Keep mecanum drive for indoor Phase 1 prototype only.
- Treat orchard/unstructured terrain performance as unverified.

## Engineering Assumptions
- Wheel diameter: 100 mm assumed.
- Wheel radius: 50 mm assumed.
- Robot mass: 20-30 kg assumed.
- Load distribution is approximately even across four wheels during static smooth-floor testing.
- Dynamic load transfer and future payload shifts are not yet calculated.
- Mecanum wheels are selected for indoor maneuverability, not yet for orchard capability.
- Wheel modules should be designed so the locomotion system can be revised if orchard tests fail.

## Design Checks
- Wheel orientation must be checked before assembly.
- Roller clearance must avoid chassis interference.
- Wheel shaft must resist belt tension and wheel loads.
- Wheel hubs must match shaft/key/set-screw design.

## Calculations Needed
- Static load per wheel:
  - 20 kg case: TODO calculate load per wheel.
  - 25 kg case: TODO calculate load per wheel.
  - 30 kg case: TODO calculate load per wheel.
- Required wheel torque for target acceleration.
- Required wheel RPM for target robot speed.
- Lateral/strafing torque penalty estimate.
- Slip and traction estimate.
- Shaft bending due to wheel load and belt tension.
- Wheel speed and torque for 1:1 and 1.5:1 belt ratio using M3508 values.
- Odometry error and drift estimate from test data.

## Early Mecanum Tests
- Straight-line motion
- Strafing
- Rotation
- Diagonal motion
- Payload test
- Slip test
- Motor temperature test
- Odometry drift test

## TODOs for Missing Data
- TODO: Verify exact wheel dimensions from supplier.
- TODO: Verify wheel load rating.
- TODO: Verify hub bore and mounting pattern.
- TODO: Verify roller material and bearing type.
- TODO: Test wheel performance on smooth floor, dusty floor, and compacted soil.
- TODO: Define pass/fail criteria for each early test.

## Phase 1 Output / Deliverables
- [ ] Wheel orientation diagram.
- [ ] Wheel module concept.
- [ ] Wheel load and torque table.
- [ ] Mecanum test checklist.
