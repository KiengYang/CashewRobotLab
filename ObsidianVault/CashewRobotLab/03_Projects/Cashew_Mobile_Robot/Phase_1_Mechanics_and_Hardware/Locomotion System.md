---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Locomotion System

## Purpose
Define the Phase 1 locomotion system for a stable mecanum mobile base.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Unstructured Orchard Environment]]

## Key Design Decisions
- Use four 100 mm mecanum wheels.
- Use one motor per wheel.
- Use belt drive from motor to wheel shaft.
- Test first on smooth floor before evaluating outdoor terrain.

## Engineering Assumptions
- Mecanum wheels are appropriate for early indoor mobility testing.
- Mecanum performance in orchard terrain is uncertain and must be tested later.
- Wheel traction depends strongly on roller material, surface, mass distribution, and dust/debris.
- A square or near-rectangular wheel layout is preferred for predictable omnidirectional motion.

## Locomotion Notes
- Mecanum wheels provide holonomic movement on smooth surfaces.
- Outdoor orchard use may reduce performance because rollers can slip, clog, or sink into soft ground.
- The robot should be designed so wheel modules can be revised if mecanum wheels fail on outdoor terrain.

## Calculations Needed
- Wheel speed to robot speed relationship.
- Required torque per wheel for straight motion, strafing, and rotation.
- Acceleration and braking torque.
- Belt ratio based on motor speed/torque and desired wheel speed.
- Contact pressure on smooth floor and later soil.

## Decision: First-Sim Locomotion — 2026-07-01
**Decision:** Build the first ROS2/Gazebo simulation ([[ROS2 Simulation]]) with a Husky-style 4-wheel skid-steer base (regular wheels, `diff_drive_controller`) instead of the mecanum plan above.
**Rationale:** The actual 3D CAD in hand (`CAD/source/robot-cashew.step`) is a skid-steer/Husky-wheel design, not mecanum; sidesteps the still-open "how to simulate mecanum rollers in Gazebo" question below; `diff_drive_controller` is well-supported and is literally what Clearpath's real Husky uses.
**Alternatives considered:** Mecanum via `mecanum_drive_controller` (also installed, available later) — deferred since it doesn't match the current CAD.
**Consequences:** Partially answers the "compare mecanum with skid-steer... for orchard phase" TODO below with a working baseline; the mecanum URDF/controller path is not deleted, just unused for now. `properties.xacro` in `cashew_robot_description` reuses this note's chassis/wheel dimension assumptions.

## TODOs for Missing Data
- TODO: Verify mecanum wheel diameter, width, roller material, and load rating.
- TODO: Select target maximum speed.
- TODO: Measure expected floor coefficient of friction.
- TODO: Define acceptable slip during strafing.
- TODO: Compare mecanum with skid-steer or differential drive for orchard phase (first-sim skid-steer baseline built; outdoor/orchard-terrain comparison still open).

## Phase 1 Output / Deliverables
- [ ] Locomotion concept diagram.
- [ ] Wheelbase and track width estimate.
- [ ] Torque and speed calculation sheet.
- [ ] Indoor motion test plan.
