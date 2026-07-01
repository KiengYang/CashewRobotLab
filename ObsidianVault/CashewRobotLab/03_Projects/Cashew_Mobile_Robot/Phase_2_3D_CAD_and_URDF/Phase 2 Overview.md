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

# Phase 2 Overview

## Purpose
Plan the 3D CAD and URDF/Xacro workflow for the indoor 4-wheel mecanum prototype, using Phase 1 Mechanics & Hardware decisions as input.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Engineering Review Decisions]]
- [[Phase 1 Overview]]
- [[Frame and Chassis Design]]
- [[Mecanum Wheel Design]]
- [[Shaft Bearing and Belt Drive]]
- [[Sensor Mounting Plan]]

## Design Decisions
- Model a 4-wheel mecanum indoor prototype.
- Use 100 mm mecanum wheels.
- Include DJI RoboMaster M3508 motor placeholders using verified starting values where relevant.
- Model belt drive concept with 20T motor pulley and 30T wheel pulley as first layout.
- Include independent wheel shafts with two bearings per wheel.
- Use target chassis envelope: length 500-600 mm, width 400-500 mm.
- Use target wheelbase 350-450 mm and track width 300-400 mm.
- Reserve space for future collection mechanism.

## Dimensions To Define
- Final chassis length, width, and height.
- Wheel center positions.
- Wheelbase and track width.
- Wheel module dimensions.
- Motor mount and belt center distance.
- Bearing mount spacing.
- Electronics board sizes and mounting holes.
- Sensor mount positions.
- Future collection interface envelope.

## CAD Modeling Notes
- Build the CAD as a clean assembly with named components.
- Keep base plate, profiles, wheel modules, electronics mounts, and sensor mounts as separate parts.
- Use parameters for wheel diameter, wheelbase, track width, plate thickness, and pulley tooth counts.
- Model simplified geometry first; add detail only where useful for fit, mass, or mounting.

## URDF/Xacro Relevance
- CAD components should map cleanly into URDF links.
- Moving parts need clear joint axes.
- Visual geometry can be detailed; collision geometry should be simplified.
- Mass/inertia values remain TODO until measured or calculated.

## TODOs for Missing Dimensions
- TODO: Confirm exact mecanum wheel dimensions and hub geometry.
- TODO: Confirm exact M3508 CAD envelope and mounting pattern.
- TODO: Select final chassis dimensions inside target range.
- TODO: Select belt pitch, pulley dimensions, and center distance.
- TODO: Select bearing model and shaft diameter.
- TODO: Select sensor models.

## Phase 2 Output / Deliverables
- [ ] Fusion 360 assembly plan.
- [ ] CAD parts list.
- [ ] Robot dimension plan.
- [ ] URDF/Xacro link/joint structure.
- [ ] CAD-to-URDF export checklist.
- [ ] Phase 2 review checklist.
