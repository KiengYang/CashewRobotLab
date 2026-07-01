---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Robot Architecture

## Purpose
Define the top-level hardware architecture for the Phase 1 mobile base and leave clear interfaces for later perception, collection, separation, and autonomy work.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]
- [[Control and Stability]]

## Key Design Decisions
- Use a modular architecture: base, power, compute, low-level control, sensing, and future collection mechanism.
- Use Jetson Orin Nano for high-level computation.
- Use STM32 for low-level motor and sensor interface tasks.
- Use belt-driven mecanum wheels for compact motor placement and ratio tuning.

## Proposed Subsystems
- Mobile base: 4 mecanum wheels, frame, motor mounts, shafts, bearings, belts.
- Drive system: 4 DJI RoboMaster M3508 motors, motor drivers/controllers, belt transmission.
- Power system: battery, fuse, power distribution, regulators, emergency stop.
- Compute: Jetson Orin Nano.
- Low-level control: STM32.
- Sensors: TODO camera, LiDAR, IMU, encoders, emergency stop, battery monitor.
- Future collection module: TODO pickup, conveyor, bin, separation stage.

## Engineering Assumptions
- The initial system does not need to collect cashews yet.
- The base must reserve mechanical volume and electrical power for future collection hardware.
- Communication between Jetson and STM32 will be defined later.
- Motor controller details depend on verified DJI ecosystem hardware.

## Calculations Needed
- Power budget for compute, control, motors, and sensors.
- Communication latency requirements.
- Motor command update frequency.
- Mounting envelope for future collection mechanism.
- Weight distribution with battery and future payload.

## TODOs for Missing Data
- TODO: Confirm motor driver/controller model for M3508 motors.
- TODO: Confirm Jetson Orin Nano power input requirements.
- TODO: Select battery voltage after verifying motor and controller requirements.
- TODO: Define communication protocol between Jetson and STM32.
- TODO: Define sensor suite for Phase 1.

## Phase 1 Output / Deliverables
- [ ] Block diagram of robot hardware architecture.
- [ ] Subsystem interface table.
- [ ] Initial wiring and power distribution concept.
- [ ] Reserved mounting zones for future collection system.
