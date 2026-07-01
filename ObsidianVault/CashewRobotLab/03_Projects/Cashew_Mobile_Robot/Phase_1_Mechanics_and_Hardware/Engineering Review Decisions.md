---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
  - engineering-review
---

# Engineering Review Decisions

## Purpose
Record the reviewed starting decisions for Phase 1 Mechanics & Hardware before moving toward detailed calculations, CAD, and URDF planning.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Math Model and State Space]]

## Reviewed Starting Decisions

1. Keep the 4-wheel mecanum base for the indoor Phase 1 prototype only.
2. Treat orchard/unstructured terrain performance as unverified.
3. Use DJI RoboMaster M3508 as the provisional motor choice.
4. Use these verified M3508 values:
   - Rated voltage: 24 V
   - No-load speed: 482 rpm
   - Max continuous torque: 3 N*m
   - Max rotational speed at 3 N*m: 469 rpm
   - Motor weight: 365 g
   - Output shaft diameter: 10 mm
5. Start with a 1:1 or 1.5:1 belt ratio.
6. Preferred first belt concept: 20T motor pulley and 30T wheel pulley.
7. Use independent wheel shaft support with two bearings per wheel.
8. Start chassis target:
   - Length: 500-600 mm
   - Width: 400-500 mm
   - Wheelbase: 350-450 mm
   - Track width: 300-400 mm
9. Use 3030 aluminum profile if mass approaches 30 kg.
10. Use 3-5 mm aluminum plate for the base prototype.
11. Use a 24 V class battery system.
12. Reserve sensor mounts for:
   - Front RGB/RGB-D camera
   - Low/downward camera
   - 2D LiDAR
   - IMU near center of mass
   - Emergency stop
13. Add early tests:
   - Straight-line motion
   - Strafing
   - Rotation
   - Diagonal motion
   - Payload test
   - Slip test
   - Motor temperature test
   - Odometry drift test

## Engineering Assumptions
- The reviewed M3508 values are treated as verified starting values for Phase 1 calculations.
- Mecanum wheels are still considered an indoor prototype choice, not a confirmed orchard-terrain choice.
- The 1.5:1 belt ratio using 20T/30T pulleys is a starting concept, not final until torque, speed, belt load, and packaging are checked.
- Chassis dimensions are starting targets and may change after CAD packaging.
- Battery capacity remains TODO even though a 24 V class system is selected.

## Calculations Needed
- Wheel speed and robot speed for 1:1 and 1.5:1 belt ratios.
- Wheel torque at 1:1 and 1.5:1 belt ratios.
- Static wheel load for 20 kg, 25 kg, and 30 kg cases.
- Shaft load and bearing load with two-bearing support.
- Belt tension for 20T/30T pulley concept.
- Battery current and runtime estimate for the 24 V class system.
- Center of gravity and stability margin with target chassis dimensions.

## TODOs for Missing Data
- TODO: Verify source/document used for the reviewed M3508 values and link it here.
- TODO: Select exact 100 mm mecanum wheel supplier and confirm load rating.
- TODO: Select belt pitch, belt width, belt length, and pulley bore.
- TODO: Select bearing type and shaft material.
- TODO: Select exact battery chemistry and capacity.
- TODO: Confirm exact chassis layout in CAD.
- TODO: Define pass/fail criteria for each early test.

## Phase 1 Output / Deliverables
- [ ] Update motor selection note with reviewed M3508 values.
- [ ] Update belt drive note with 1:1 and 1.5:1 options.
- [ ] Update chassis note with target dimensions and material choices.
- [ ] Update mecanum note with indoor-only decision and early tests.
- [ ] Update review checklist with reviewed decisions.
