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

# URDF Xacro Structure Plan

## Purpose
Plan the ROS2 URDF/Xacro file structure that will represent the CAD model in simulation.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Robot Architecture]]
- [[Sensor Mounting Plan]]
- [[Engineering Review Decisions]]

## Design Decisions
- Use Xacro properties for dimensions and wheel positions.
- Keep base, wheels, sensors, and future collector mount modular.
- Use simplified collision geometry.
- Use visual meshes from CAD where useful.

## Dimensions To Define
- Xacro properties for chassis length/width/height.
- Wheel radius and wheel width.
- Wheelbase and track width.
- Sensor offsets.
- Base collision dimensions.
- Mass and inertia values: TODO.

## CAD Modeling Notes
- CAD link origins should match the intended URDF origins.
- Export meshes from a consistent coordinate system.
- Simplify geometry before export if mesh complexity is too high.

## URDF/Xacro Relevance
Candidate file structure:

- `robot.urdf.xacro`
- `materials.xacro`
- `properties.xacro`
- `base.xacro`
- `wheels.xacro`
- `sensors.xacro`
- `transmissions.xacro`
- `gazebo_plugins.xacro`
- `collector_mount.xacro`

Candidate links:

- `base_link`
- `chassis_link`
- `front_left_wheel_link`
- `front_right_wheel_link`
- `rear_left_wheel_link`
- `rear_right_wheel_link`
- `camera_front_link`
- `camera_down_link`
- `lidar_link`
- `imu_link`
- `collector_mount_link`

## TODOs for Missing Dimensions
- TODO: Define exact wheel joint origins.
- TODO: Define exact sensor frame offsets.
- TODO: Define inertial values.
- TODO: Decide mecanum wheel simulation approach.
- TODO: Decide Gazebo plugins after ROS2 simulation planning.

## Phase 2 Output / Deliverables
- [ ] URDF/Xacro file tree.
- [ ] Link and joint table.
- [ ] Xacro property table.
- [ ] Mesh and collision mapping table.
