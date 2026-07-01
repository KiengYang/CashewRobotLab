---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Frame and Chassis Design

## Purpose
Define the first chassis concept for a stable 4-wheel mecanum robot base using aluminum plate and/or aluminum profile.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[Control and Stability]]

## Key Design Decisions
- Use aluminum plate/profile for modular fabrication.
- Place battery low and near the center to improve stability.
- Reserve central/top mounting area for Jetson Orin Nano, STM32, power distribution, and sensors.
- Reserve front or central space for future cashew collection mechanism.
- Start with chassis length target of 500-600 mm.
- Start with chassis width target of 400-500 mm.
- Start with wheelbase target of 350-450 mm.
- Start with track width target of 300-400 mm.
- Use 3030 aluminum profile if mass approaches 30 kg.
- Use 3-5 mm aluminum plate for the base prototype.

## Engineering Assumptions
- Phase 1 chassis is optimized for smooth-floor testing.
- Future orchard operation may require protection plates, higher ground clearance, larger wheels, or a different drive system.
- Chassis dimensions are starting targets from [[Engineering Review Decisions]], not final CAD dimensions.
- The frame should reserve sensor mounts for front RGB/RGB-D camera, low/downward camera, 2D LiDAR, IMU near center of mass, and emergency stop.

## Chassis Layout Considerations
- Wheelbase and track width.
- Motor and belt clearance.
- Battery access.
- Electronics protection.
- Sensor height and field of view.
- Future collection mechanism load path.
- Two-bearing wheel shaft support at each wheel module.
- Access for belt tension adjustment.

## Calculations Needed
- Frame deflection under 30 kg estimated mass.
- Fastener shear and pull-out checks.
- Center of mass estimate.
- Tip-over angle estimate.
- Mounting plate thickness check.
- Vibration and resonance checks: TODO if needed.
- Packaging check for 20T/30T pulley concept.
- Clearance check for sensor mounts and future collection mechanism.

## TODOs for Missing Data
- TODO: Confirm whether 3030 aluminum profile is needed based on final mass.
- TODO: Confirm whether 3 mm, 4 mm, or 5 mm aluminum plate is best for the prototype.
- TODO: Finalize robot footprint after CAD layout.
- TODO: Define ground clearance.
- TODO: Decide whether electronics are enclosed.
- TODO: Create CAD model.
- TODO: Confirm wheelbase and track width after wheel/motor/belt packaging.

## Phase 1 Output / Deliverables
- [ ] Chassis sketch.
- [ ] CAD assembly draft.
- [ ] Mounting hole plan.
- [ ] Mass distribution estimate.
- [ ] Fabrication checklist.
