---
tags: [software, architecture]
---

# System Architecture

## Overview
High-level description of how mechanical, electrical, and software subsystems compose into the full robot system.

## Layers
1. **Hardware Layer**: Chassis, drivetrain, pickup mechanism, separation mechanism, sensors, actuators — see [[CAD Design]]
2. **Embedded/Firmware Layer**: Low-level motor control, sensor drivers — see [[Embedded System]]
3. **ROS2 Middleware Layer**: Nodes, topics, services, actions connecting perception, navigation, and control
4. **Perception Layer**: Detection/segmentation of nuts vs. debris — see [[Perception System]]
5. **Navigation Layer**: Localization, mapping, path planning — see [[Navigation System]]
6. **Manipulation Layer**: Pickup control — see [[Pickup Mechanism]]
7. **Separation Layer**: Post-pickup sorting — see [[Separation Mechanism]]
8. **Autonomy/Supervision Layer**: Mode arbitration between autonomous and human-supervised control — see [[Supervised Autonomy]]

## ROS2 Node Graph (draft)
```
[camera_driver] -> [nut_detector] -> [task_planner] -> [nav_controller] -> [motor_driver]
                                            |
                                            v
                                   [pickup_controller] -> [separation_controller]
                                            |
                                            v
                                   [supervisor_interface] <-> [operator_UI]
```

## Simulation Strategy
- Gazebo for full robot + orchard environment simulation (physics, sensor sim)
- PyBullet for rapid manipulation/pickup mechanism prototyping
- See [[09-Simulation]] folder for scenario notes

## Data Flow
Document topic names, message types, and rates here as the ROS2 workspace ([[ROS2_WS]]) matures.

## Open Design Questions
- Onboard vs. offboard compute split
- Communication link for supervision (Wi-Fi, cellular, radio)
- Power budget across subsystems
