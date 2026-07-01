---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Power System

## Purpose
Define the Phase 1 power architecture for motors, compute, control electronics, and sensors.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]
- [[Control and Stability]]

## Key Design Decisions
- Power the Jetson Orin Nano, STM32, motor controllers, and sensors from a shared battery system with regulated rails.
- Include fuse protection and emergency stop planning.
- Keep final battery voltage and capacity as TODO until motor/controller requirements are verified.

## Engineering Assumptions
- Motors will dominate peak current demand.
- Jetson Orin Nano requires a stable regulated supply.
- STM32 and sensors require lower-voltage regulated rails.
- Electrical noise from motors may affect sensors and compute if grounding and power routing are poor.

## Candidate Power Rails
- Main battery voltage: TODO.
- Motor controller input: TODO.
- Jetson Orin Nano input rail: TODO verify.
- STM32 input rail: TODO.
- Sensor rail: TODO.
- Emergency stop circuit: TODO.

## Calculations Needed
- Motor peak current estimate.
- Motor continuous current estimate.
- Compute and sensor power budget.
- Battery capacity for desired runtime.
- Fuse sizing.
- Wire gauge selection.
- Regulator thermal dissipation.

## TODOs for Missing Data
- TODO: Verify M3508 controller voltage/current requirements.
- TODO: Verify Jetson Orin Nano input power requirements.
- TODO: Select battery chemistry.
- TODO: Select battery voltage and capacity.
- TODO: Define target runtime.
- TODO: Design safe charging and storage process.

## Phase 1 Output / Deliverables
- [ ] Power budget table.
- [ ] Battery selection notes.
- [ ] Power distribution diagram.
- [ ] Fuse and emergency stop concept.
- [ ] Wiring safety checklist.
