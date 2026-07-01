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

# CAD Design Requirements

## Purpose
Define what the Phase 2 CAD model must support for fabrication planning, fit checking, and later URDF/Xacro creation.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Design Requirements]]
- [[Robot Architecture]]
- [[Engineering Review Decisions]]
- [[Hardware Bill of Materials]]

## Design Decisions
- CAD must represent the indoor mecanum prototype, not the final orchard robot.
- Use aluminum frame/profile and aluminum plate as the base structure.
- Reserve modular mounting for future collection mechanism.
- Keep design editable with parameters and simple part hierarchy.

## Dimensions To Define
- Base plate dimensions and thickness.
- Frame/profile lengths.
- Hole pattern and slot spacing.
- Wheel module mounting position.
- Motor mounting pattern.
- Electronics mounting hole pattern.
- Sensor bracket dimensions.
- Clearance for belts, pulleys, wiring, and maintenance access.

## CAD Modeling Notes
- Use Fusion 360 parameters for major dimensions.
- Name components consistently for later export.
- Avoid merging all hardware into one body.
- Model fasteners only where they affect clearance.
- Keep simplified versions of complex parts for URDF export.

## URDF/Xacro Relevance
- CAD organization should anticipate `base_link`, wheel links, motor visual links, sensor links, and future collector interface links.
- Link origins should be easy to locate from CAD reference planes.
- Collision geometry should use boxes/cylinders where possible.

## TODOs for Missing Dimensions
- TODO: Confirm final chassis envelope.
- TODO: Confirm profile size and plate thickness.
- TODO: Confirm wheel/motor/pulley/bearing exact CAD models or measured dimensions.
- TODO: Confirm electronics board dimensions.
- TODO: Confirm sensor models and mount dimensions.

## Phase 2 Output / Deliverables
- [ ] CAD requirements table.
- [ ] Parameter list.
- [ ] Assembly naming convention.
- [ ] CAD constraints and clearance checklist.
