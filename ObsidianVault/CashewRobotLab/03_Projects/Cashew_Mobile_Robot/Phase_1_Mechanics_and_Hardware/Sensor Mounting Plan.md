---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Sensor Mounting Plan

## Purpose
Plan mechanical mounting locations for Phase 1 and future sensors without blocking the collection mechanism or maintenance access.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[SLAM and Navigation]]
- [[ROS2 Simulation]]

## Key Design Decisions
- Keep sensor mounts modular and adjustable.
- Mount compute and control electronics separately from vibration-heavy wheel modules.
- Reserve front-facing sensor space for navigation and future cashew detection.
- Keep low-level safety sensors and emergency stop accessible.

## Candidate Sensors
- IMU: TODO select.
- Wheel encoders: TODO verify motor encoder availability.
- RGB camera: TODO select.
- RGB-D camera: TODO select.
- 2D LiDAR or 3D LiDAR: TODO select.
- Battery voltage/current monitor: TODO select.
- Emergency stop: TODO select.

## Engineering Assumptions
- Phase 1 may start with basic odometry and manual control.
- Sensor locations must consider field of view, vibration, dust, cable routing, and collision risk.
- Future orchard perception may need higher mounting than smooth-floor testing.

## Calculations Needed
- Sensor field-of-view coverage.
- Camera height and angle for fallen cashew detection.
- LiDAR height and blind spot estimate.
- Cable length and routing.
- Vibration isolation requirements.
- Mount stiffness and deflection.

## TODOs for Missing Data
- TODO: Choose initial sensor suite.
- TODO: Verify Jetson Orin Nano camera interfaces.
- TODO: Verify LiDAR power and data interface.
- TODO: Define sensor coordinate frames for later URDF.
- TODO: Add mounting points in CAD.

## Phase 1 Output / Deliverables
- [ ] Sensor mounting diagram.
- [ ] Sensor interface table.
- [ ] Cable routing plan.
- [ ] Preliminary TF frame list for later [[ROS2 Simulation]].
