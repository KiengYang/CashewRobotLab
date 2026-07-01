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

# Robot Dimension Plan

## Purpose
Convert reviewed Phase 1 dimension ranges into CAD parameters and URDF reference dimensions.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Engineering Review Decisions]]
- [[Frame and Chassis Design]]
- [[Mecanum Wheel Design]]

## Design Decisions
- Start within the reviewed chassis envelope instead of choosing final dimensions blindly.
- Keep dimensions parametric until packaging is checked.
- Use wheel center positions as primary references for both CAD and URDF.

## Dimensions To Define
| Dimension | Starting range | Final value |
|---|---:|---|
| Chassis length | 500-600 mm | TODO |
| Chassis width | 400-500 mm | TODO |
| Wheelbase | 350-450 mm | TODO |
| Track width | 300-400 mm | TODO |
| Wheel diameter | 100 mm assumed | TODO verify exact |
| Base plate thickness | 3-5 mm | TODO |
| Ground clearance | TODO | TODO |
| Robot height | TODO | TODO |

## CAD Modeling Notes
- Define origin at the center of the robot footprint.
- Use X forward, Y left, Z up for CAD references when possible.
- Place wheel centers symmetrically about the base origin.
- Keep top plate, bottom plate, and profile rails dimension-driven.

## URDF/Xacro Relevance
- URDF `base_link` can use the robot center as a natural origin.
- Wheel joint origins should match CAD wheel center coordinates.
- Track width and wheelbase should become Xacro properties.

## TODOs for Missing Dimensions
- TODO: Choose exact chassis length and width.
- TODO: Choose exact wheelbase and track width after belt/motor packaging.
- TODO: Confirm ground clearance.
- TODO: Confirm final robot height with sensor mast.
- TODO: Decide whether `base_link` origin is at ground projection center or chassis center.

## Phase 2 Output / Deliverables
- [ ] Dimension table with final CAD values.
- [ ] Xacro property list for dimensions.
- [ ] Wheel center coordinate table.
