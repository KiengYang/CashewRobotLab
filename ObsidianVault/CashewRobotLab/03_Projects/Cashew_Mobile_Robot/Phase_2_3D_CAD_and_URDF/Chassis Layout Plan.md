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

# Chassis Layout Plan

## Purpose
Plan the physical layout of the chassis, wheel modules, electronics, battery, and future collection interface.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Frame and Chassis Design]]
- [[Robot Architecture]]
- [[Power System]]
- [[Collection Mechanism Concepts]]

## Design Decisions
- Use aluminum frame/profile plus aluminum plate.
- Use 3030 aluminum profile if mass approaches 30 kg.
- Use 3-5 mm aluminum plate for the prototype base.
- Place battery low and near the center.
- Reserve front or central mounting interface for future collection mechanism.

## Dimensions To Define
- Profile rail lengths.
- Plate outline.
- Plate thickness.
- Mounting hole spacing.
- Battery box/envelope.
- Electronics bay footprint.
- Future collection mechanism reserved envelope.
- Clearance for wheels, pulleys, belts, and belt guards.

## CAD Modeling Notes
- Begin with a rectangular frame layout.
- Add modular wheel module mounting plates.
- Add battery and electronics as simplified placeholder boxes.
- Include removable top plate or access region if needed.
- Leave enough clearance to install belts and adjust tension.

## URDF/Xacro Relevance
- Main chassis becomes `base_link` visual and collision geometry.
- Electronics and battery may be visual geometry only unless mass distribution is modeled.
- Future collection interface can be represented as a placeholder link or mounting frame.

## TODOs for Missing Dimensions
- TODO: Finalize plate thickness.
- TODO: Select exact aluminum profile size.
- TODO: Define battery dimensions.
- TODO: Define electronics enclosure dimensions.
- TODO: Define collection interface mounting pattern.

## Phase 2 Output / Deliverables
- [ ] Chassis layout sketch.
- [ ] CAD chassis assembly.
- [ ] Mounting pattern plan.
- [ ] URDF simplified chassis collision dimensions.
