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

# Sensor Mounting and TF Frames

## Purpose
Plan sensor mounting locations and their corresponding URDF/TF frames.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Sensor Mounting Plan]]
- [[Engineering Review Decisions]]
- [[SLAM and Navigation]]

## Design Decisions
- Reserve mount for front RGB/RGB-D camera.
- Reserve mount for low/downward camera.
- Reserve mount for 2D LiDAR.
- Place IMU near center of mass.
- Include accessible emergency stop mount.

## Dimensions To Define
- Sensor model dimensions.
- Sensor mounting hole patterns.
- Sensor height from ground.
- Sensor pitch/yaw mounting angle.
- Front camera offset from `base_link`.
- Downward camera offset from `base_link`.
- LiDAR height and offset from `base_link`.
- IMU position relative to center of mass.
- E-stop position and clearance.

## CAD Modeling Notes
- Use adjustable brackets where sensor model is not final.
- Keep sensor field of view clear of chassis, wheels, and future collector.
- Add cable routing and strain relief.
- Use CAD reference planes for sensor optical axes.

## URDF/Xacro Relevance
- Create sensor links and fixed joints from `base_link`.
- Candidate frames:
  - `camera_front_link`
  - `camera_front_optical_frame`
  - `camera_down_link`
  - `camera_down_optical_frame`
  - `lidar_link`
  - `imu_link`
  - `estop_link`
- Exact frame positions remain TODO until sensor mounting is finalized.

## TODOs for Missing Dimensions
- TODO: Select front RGB/RGB-D camera.
- TODO: Select low/downward camera.
- TODO: Select 2D LiDAR.
- TODO: Select IMU.
- TODO: Define exact TF offsets.
- TODO: Confirm sensor visibility with collection mechanism interface.

## Phase 2 Output / Deliverables
- [ ] Sensor mount CAD placeholders.
- [ ] TF frame list.
- [ ] Sensor offset table.
- [ ] URDF fixed joint plan.
