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

# Mecanum Wheel Placement

## Purpose
Plan wheel placement, orientation, and CAD/URDF reference frames for the 4-wheel mecanum base.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Mecanum Wheel Design]]
- [[Locomotion System]]
- [[Engineering Review Decisions]]

## Design Decisions
- Use four 100 mm mecanum wheels.
- Keep mecanum drive for indoor Phase 2 CAD/URDF prototype.
- Treat orchard terrain performance as unverified.
- Place wheels symmetrically about the robot center.

## Dimensions To Define
- Wheel center X/Y positions.
- Wheel hub width and roller clearance.
- Wheel shaft height from ground.
- Wheel module mounting plate location.
- Clearance between wheel and chassis plate/profile.

## CAD Modeling Notes
- Use simplified wheel geometry for first assembly.
- Add roller orientation visual indicators so assembly orientation is clear.
- Mirror wheel modules carefully.
- Check that wheels do not collide with chassis, belts, or future collector mounts.

## URDF/Xacro Relevance
- Each wheel needs a separate link and continuous joint.
- Joint axes must match the physical wheel axle direction.
- Mecanum contact behavior may require simulation plugin or simplified wheel behavior later.
- Wheel positions should be Xacro parameters.

## TODOs for Missing Dimensions
- TODO: Verify exact wheel width and hub dimensions.
- TODO: Verify wheel CAD model or create simplified wheel.
- TODO: Confirm wheel orientation convention.
- TODO: Finalize wheel center coordinates.
- TODO: Decide how mecanum rollers will be represented in simulation.

## Phase 2 Output / Deliverables
- [ ] Wheel placement diagram.
- [ ] Wheel orientation diagram.
- [ ] CAD wheel module positions.
- [ ] URDF wheel link/joint plan.
