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

# Collection Mechanism Interface

## Purpose
Reserve CAD space and mounting interfaces for a future fallen cashew collection and separation mechanism.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Collection Mechanism Concepts]]
- [[Frame and Chassis Design]]
- [[Fallen Cashew Nut Collection]]

## Design Decisions
- Do not fully design the collection mechanism in Phase 2.
- Reserve front or central interface space for later pickup/separation hardware.
- Keep base layout modular so collection hardware can be bolted on.
- Avoid blocking sensors needed for future detection and navigation.

## Dimensions To Define
- Reserved interface envelope.
- Mounting hole pattern.
- Expected payload allowance.
- Allowed collector width.
- Ground clearance near collector.
- Clearance to wheels and belt drives.
- Cable/power routing path for future collection motor.

## CAD Modeling Notes
- Add placeholder volume for collection mechanism.
- Add mounting rails or plate interface.
- Keep interface dimensions parametric.
- Check center of mass impact using placeholder mass later.

## URDF/Xacro Relevance
- Include a placeholder fixed link such as `collector_mount_link`.
- Future collection mechanism can become a separate Xacro module.
- Collision geometry should reserve physical space even before final mechanism is modeled.

## TODOs for Missing Dimensions
- TODO: Decide whether collecting cashew apple, nut, or both.
- TODO: Define collector payload mass.
- TODO: Define collector geometry.
- TODO: Define separation mechanism location.
- TODO: Define collector power/control interface.

## Phase 2 Output / Deliverables
- [ ] Collection interface placeholder in CAD.
- [ ] Mounting pattern concept.
- [ ] Reserved volume in URDF/Xacro.
- [ ] List of Phase 3 collection design inputs.
