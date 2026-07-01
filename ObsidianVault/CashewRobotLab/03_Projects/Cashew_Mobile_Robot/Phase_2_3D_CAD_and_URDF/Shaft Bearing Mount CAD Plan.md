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

# Shaft Bearing Mount CAD Plan

## Purpose
Plan the CAD layout for independent wheel shaft support using two bearings per wheel.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Shaft Bearing and Belt Drive]]
- [[Mecanum Wheel Design]]
- [[Engineering Review Decisions]]

## Design Decisions
- Use independent wheel shaft support.
- Use two bearings per wheel.
- Keep shaft support separate from motor bearings.
- Design mounts to resist wheel load and belt tension.

## Dimensions To Define
- Shaft diameter.
- Shaft length.
- Bearing type and size.
- Bearing spacing.
- Bearing block/mount dimensions.
- Wheel hub interface.
- Pulley mounting location on shaft.
- Retaining method for wheel and pulley.

## CAD Modeling Notes
- Model shaft axis and bearing centerline first.
- Add bearing blocks or plates as separate components.
- Keep wheel and pulley positions adjustable until final spacing is known.
- Check clearance between bearing blocks, pulleys, belts, and chassis frame.

## URDF/Xacro Relevance
- Shaft/bearing details can be simplified in URDF.
- Wheel link origin should align with shaft axis.
- Bearing mounts may be part of `base_link` visual/collision geometry.

## TODOs for Missing Dimensions
- TODO: Select bearing model.
- TODO: Select shaft diameter and material.
- TODO: Verify wheel hub mounting method.
- TODO: Verify pulley mounting method.
- TODO: Calculate shaft and bearing loads before final CAD.

## Phase 2 Output / Deliverables
- [ ] Wheel shaft CAD concept.
- [ ] Bearing mount CAD concept.
- [ ] Shaft/pulley/wheel stack-up drawing.
- [ ] URDF simplification decision.
