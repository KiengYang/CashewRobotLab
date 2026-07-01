---
project: cashew-mobile-robot
phase: 2
type: project-note
tags:
  - cashew-robot
  - cad
  - urdf
  - robot-design
---

# Phase 2 Review Checklist

## Purpose
Check whether Phase 2 CAD/URDF planning is ready for actual Fusion 360 modeling and later ROS2 simulation.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Engineering Review Decisions]]
- [[Phase 1 Review Checklist]]
- [[Phase 1 Codex Review Report]]

## Design Decisions To Confirm
- [ ] 4-wheel mecanum indoor prototype remains the Phase 2 CAD target.
- [ ] 100 mm mecanum wheel model is selected or placeholder is acceptable.
- [ ] M3508 motor CAD envelope is selected or placeholder is acceptable.
- [ ] 20T/30T pulley concept is packaged in CAD.
- [ ] Two-bearing wheel shaft support is modeled.
- [ ] Chassis dimensions are selected within target ranges.
- [ ] 3030 profile decision is confirmed if mass approaches 30 kg.
- [ ] 3-5 mm plate thickness is selected.
- [ ] Electronics and battery placeholders are placed.
- [ ] Sensor mounts are reserved.
- [ ] Future collection interface is reserved.

## Dimensions To Define
- [ ] Chassis length.
- [ ] Chassis width.
- [ ] Wheelbase.
- [ ] Track width.
- [ ] Base plate thickness.
- [ ] Wheel module dimensions.
- [ ] Motor mount dimensions.
- [ ] Belt center distance.
- [ ] Bearing mount dimensions.
- [ ] Sensor offsets.
- [ ] Collector interface envelope.

## CAD Modeling Notes
- [ ] Fusion 360 parameter table created.
- [ ] Assembly hierarchy is clean.
- [ ] Purchased parts are placeholders or verified CAD models.
- [ ] Clearances checked.
- [ ] Maintenance access checked.
- [ ] Sensor field of view checked.
- [ ] Future collector interface not blocked.

## URDF/Xacro Relevance
- [ ] Link/joint table drafted.
- [ ] Xacro property list drafted.
- [ ] Wheel joint origins defined.
- [ ] Sensor fixed joints defined.
- [ ] Collision geometry plan drafted.
- [ ] Mesh export plan drafted.
- [ ] Inertia values marked TODO until verified.

## TODOs for Missing Dimensions
- TODO: Fill final dimensions after CAD packaging.
- TODO: Verify purchased part dimensions.
- TODO: Select exact sensors and battery.
- TODO: Calculate or measure mass and inertia.
- TODO: Decide mecanum simulation approach.
- TODO: Validate exported URDF in ROS2.

## Phase 2 Output / Deliverables
- [ ] Phase 2 planning notes complete.
- [ ] CAD model ready to build in Fusion 360.
- [ ] URDF/Xacro structure ready to implement.
- [ ] Missing dimensions clearly marked TODO.
- [ ] Ready for Phase 2 engineering review.
