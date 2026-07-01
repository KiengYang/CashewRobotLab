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

# Electronics Mounting Layout

## Purpose
Plan CAD placement for Jetson Orin Nano, STM32, motor controllers, power distribution, battery, and wiring access.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Power System]]
- [[Robot Architecture]]
- [[Hardware Bill of Materials]]

## Design Decisions
- Mount battery low and near the center.
- Mount Jetson Orin Nano and STM32 in a protected electronics area.
- Keep motor power wiring away from sensitive sensor wiring where practical.
- Reserve space for 24 V class power system components.

## Dimensions To Define
- Jetson Orin Nano board/enclosure dimensions.
- STM32 board dimensions.
- Motor controller dimensions.
- Battery dimensions.
- Power distribution and fuse dimensions.
- Cable routing channels.
- Standoff heights.
- Electronics enclosure dimensions.

## CAD Modeling Notes
- Use placeholder boxes until exact hardware CAD models are available.
- Add mounting hole patterns when confirmed.
- Leave airflow and connector clearance.
- Add removable access panel if electronics are enclosed.
- Avoid placing electronics where the future collection mechanism needs space.

## URDF/Xacro Relevance
- Electronics can be visual-only geometry.
- Battery mass location may matter for inertial model.
- Main computer and controller links are usually optional unless useful for visualization.

## TODOs for Missing Dimensions
- TODO: Verify Jetson Orin Nano mounting dimensions.
- TODO: Select exact STM32 board.
- TODO: Select motor controller.
- TODO: Select battery model and size.
- TODO: Define wiring and connector clearance.

## Phase 2 Output / Deliverables
- [ ] Electronics layout sketch.
- [ ] CAD electronics placeholders.
- [ ] Battery mounting plan.
- [ ] Wiring clearance plan.
