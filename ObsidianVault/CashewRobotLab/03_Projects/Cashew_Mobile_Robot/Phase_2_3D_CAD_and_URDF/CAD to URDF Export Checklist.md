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

# CAD to URDF Export Checklist

## Purpose
Define the checklist for exporting CAD geometry into URDF/Xacro-ready visual and collision assets.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Engineering Review Decisions]]
- [[Robot Architecture]]
- [[Sensor Mounting Plan]]

## Design Decisions
- Export visual geometry separately from simplified collision geometry.
- Keep mesh scale and orientation consistent.
- Use Xacro to define reusable dimensions and link origins.
- Do not export unnecessary tiny fasteners unless needed for visualization.

## Dimensions To Define
- Mesh scale.
- Link origins.
- Joint origins.
- Collision box/cylinder dimensions.
- Sensor offsets.
- Wheel radius/width.
- Inertia values: TODO.

## CAD Modeling Notes
- Create simplified export copies if needed.
- Remove hidden/internal details that do not matter for simulation.
- Name exported files consistently.
- Check that mesh origin and units are correct.
- Keep CAD source and URDF mesh exports organized.

## URDF/Xacro Relevance
- Visual meshes can use detailed CAD.
- Collision geometry should be simplified for simulation stability.
- Inertia should be calculated or measured rather than guessed.
- Sensor frames must match TF conventions.

## TODOs for Missing Dimensions
- TODO: Decide export format: STL, DAE, or other.
- TODO: Define mesh folder structure.
- TODO: Calculate/measure mass and inertia.
- TODO: Validate URDF in ROS2 tools.
- TODO: Validate model in Gazebo after Phase 2 export.

## Phase 2 Output / Deliverables
- [ ] Mesh export checklist.
- [ ] Collision geometry checklist.
- [ ] Link/joint verification checklist.
- [ ] URDF validation checklist.
