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

# Fusion 360 Modeling Checklist

## Purpose
Provide a step-by-step checklist for creating the Phase 2 CAD assembly in Fusion 360.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Engineering Review Decisions]]
- [[Frame and Chassis Design]]
- [[Shaft Bearing and Belt Drive]]

## Design Decisions
- Build top-down with parameters.
- Keep assembly hierarchy clean.
- Use placeholder components where exact models are unknown.
- Prepare export-friendly simplified parts for URDF.

## Dimensions To Define
- CAD parameter names and values.
- Component origins.
- Wheel center coordinates.
- Sensor frame origins.
- Mounting hole patterns.
- Clearance offsets.

## CAD Modeling Notes
- [ ] Set units to millimeters.
- [ ] Define parameters: chassis_length, chassis_width, wheelbase, track_width, wheel_diameter, plate_thickness.
- [ ] Create base coordinate system with X forward, Y left, Z up.
- [ ] Model chassis plate and frame rails.
- [ ] Place four wheel center reference points.
- [ ] Model/import mecanum wheel placeholders.
- [ ] Model/import M3508 motor placeholders.
- [ ] Add pulleys and belt placeholders.
- [ ] Add shaft and bearing mounts.
- [ ] Add electronics placeholders.
- [ ] Add sensor brackets and placeholder sensors.
- [ ] Add future collection mechanism interface.
- [ ] Check collisions and maintenance clearances.
- [ ] Export simplified visual meshes for URDF.

## URDF/Xacro Relevance
- Consistent coordinate frames reduce URDF cleanup.
- Each moving part should have a clear joint origin.
- Meshes should be exported with correct scale and orientation.

## TODOs for Missing Dimensions
- TODO: Enter final parameter values.
- TODO: Import or model exact purchased components.
- TODO: Decide mesh export format.
- TODO: Decide which parts should be merged for URDF visual geometry.

## Phase 2 Output / Deliverables
- [ ] Fusion 360 parameter table.
- [ ] Clean assembly tree.
- [ ] CAD screenshot/export set.
- [ ] URDF-ready simplified mesh set.
