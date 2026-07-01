---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Phase 1 Review Checklist

## Purpose
Provide a review checklist for deciding whether the Mechanics & Hardware phase is ready for CAD/URDF, simulation, and prototype build.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]
- [[Control and Stability]]

## Key Design Decisions To Confirm
- [x] 4-wheel mecanum base is the chosen indoor Phase 1 platform only.
- [ ] 100 mm mecanum wheels are verified or replaced.
- [x] DJI RoboMaster M3508 is the provisional motor choice.
- [x] Reviewed M3508 starting values are recorded in [[Engineering Review Decisions]].
- [ ] Belt drive ratio is finalized after comparing 1:1 and 1.5:1.
- [x] First belt concept is 20T motor pulley and 30T wheel pulley.
- [x] Independent wheel shaft support with two bearings per wheel is selected.
- [x] Starting chassis target dimensions are recorded.
- [x] Use 3030 aluminum profile if mass approaches 30 kg.
- [x] Use 3-5 mm aluminum plate for the base prototype.
- [ ] Battery capacity is selected.
- [x] Use 24 V class battery system.
- [x] Sensor mounting zones are reserved.
- [ ] Future collection mechanism space is reserved.

## Engineering Assumptions To Review
- [ ] Robot mass estimate remains 20-30 kg.
- [ ] Smooth-floor testing is the first validation environment.
- [x] Orchard terrain is not promised until tested.
- [x] Mecanum wheel limitations are documented.
- [ ] Exact specs are sourced from datasheets or marked TODO.

## Calculations Needed Before Build
- [ ] Motor torque calculation.
- [ ] Wheel speed calculation.
- [ ] Belt ratio calculation for 1:1 and 1.5:1.
- [ ] Battery current and runtime estimate.
- [ ] Frame stiffness estimate.
- [ ] Shaft and bearing load check.
- [ ] Static stability estimate.
- [ ] Mass budget.
- [ ] Wheel load calculation for 20 kg, 25 kg, and 30 kg.
- [ ] Motor temperature test plan.
- [ ] Odometry drift test plan.

## TODOs for Missing Data
- TODO: Link official source/document for reviewed M3508 values.
- TODO: Verify remaining manufacturer specifications.
- TODO: Complete BOM with supplier links.
- TODO: Create CAD model.
- TODO: Define pass/fail criteria for indoor acceptance tests.
- TODO: Define safety procedure for first power-on.
- TODO: Decide whether to create a separate [[Mechanics and Hardware]] permanent note.
- TODO: Select exact battery capacity.
- TODO: Select belt pitch, belt width, and pulley supplier.

## Early Tests To Include
- [ ] Straight-line motion
- [ ] Strafing
- [ ] Rotation
- [ ] Diagonal motion
- [ ] Payload test
- [ ] Slip test
- [ ] Motor temperature test
- [ ] Odometry drift test

## Phase 1 Output / Deliverables
- [ ] Phase 1 notes complete.
- [ ] Requirements approved.
- [ ] Architecture approved.
- [ ] BOM draft complete.
- [ ] Risk register complete.
- [ ] Calculations complete or explicitly marked TODO.
- [ ] Ready to begin [[3D CAD and URDF]].
