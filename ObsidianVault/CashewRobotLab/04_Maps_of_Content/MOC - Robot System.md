---
type: moc
status: active
tags: [moc, robot-system, hardware, software, graph-view, cashew-robot]
created: 2026-06-23
---

# MOC - Robot System

This map connects the physical and software subsystems of the supervised autonomous cashew collection robot.

## System Goal
Design a supervised autonomous mobile robot for [[Fallen Cashew Nut Collection]] and separation in an [[Unstructured Orchard Environment]].

## Robot Components

### Mobile Base
- Differential drive
- Skid-steer drive
- Mecanum drive
- Tracked or crawler base
- TODO: Link evidence comparing these base types for orchard terrain.

### Collection System
- Ground-level collector
- Intake mechanism
- Debris rejection
- Payload bin
- Linked note: [[Fallen Cashew Nut Collection]]

### Separation System
- Cashew apple/nut separation
- Soil, leaf, stone, and debris separation
- Quality inspection
- Linked note: [[Cashew Nut Separation Mechanism]]

### Perception System
- RGB camera
- RGB-D camera
- 2D LiDAR
- 3D LiDAR
- IMU
- Wheel odometry
- RTK-GNSS, if available
- Linked note: [[Perception System]]

### Autonomy and Software
- [[ROS2 Simulation]]
- [[SLAM and Navigation]]
- [[Control and Stability]]
- Human supervision and override
- Logging and evaluation

### Modeling and Evaluation
- [[Math Model and State Space]]
- Stability model
- Collection success metrics
- Separation quality metrics
- Operator intervention frequency

## Connected Hubs
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[MOC - Research Gaps]]
- [[Research Roadmap]]
- [[Project - Cashew Mobile Robot]]

## Graph View Use
Use this note as the central system hub. Each paper note should link to the component it informs, such as mobile base, perception, collection, separation, navigation, simulation, or control.
