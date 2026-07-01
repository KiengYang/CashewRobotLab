---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Phase 1 Overview

## Purpose
Phase 1 defines the mechanics and hardware foundation for a supervised autonomous mobile robot for fallen cashew nut collection and separation in unstructured orchards. The immediate engineering goal is a stable 4-wheel mecanum mobile base that works first on a smooth floor and can later be adapted for orchard terrain.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Fallen Cashew Nut Collection]]
- [[Unstructured Orchard Environment]]

## Key Design Decisions
- Use a 4-wheel mecanum mobile base.
- Use 100 mm mecanum wheels as the current assumed wheel size.
- Use DJI RoboMaster M3508 motors as the current assumed drive motors.
- Use belt drive transmission between motors and wheels.
- Design for estimated robot mass of 20-30 kg.
- Use Jetson Orin Nano as the main computer.
- Use STM32 as the low-level controller.
- Use aluminum plate and/or aluminum profile for the frame.
- Prioritize a stable mobile base before adding the full cashew collection and separation mechanism.

## Engineering Assumptions
- First tests will be on smooth indoor floor.
- Orchard terrain testing is a later phase.
- The robot should leave mechanical space for a future collection mechanism.
- Mecanum wheels are being selected for maneuverability, not because orchard performance has been verified.
- Exact motor, wheel, belt, battery, and chassis specifications must be verified from datasheets or measurements.

## Calculations Needed
- Total mass estimate and mass budget.
- Required wheel torque for 20 kg, 25 kg, and 30 kg cases.
- Motor speed and wheel speed relationship.
- Belt ratio selection.
- Battery voltage and current demand.
- Center of mass and stability margin.
- Frame bending and mounting stiffness.
- Shaft diameter and bearing load checks.

## TODOs for Missing Data
- TODO: Verify DJI RoboMaster M3508 motor datasheet values.
- TODO: Verify 100 mm mecanum wheel load rating and roller material.
- TODO: Measure or estimate final chassis dimensions.
- TODO: Select target maximum speed for smooth floor tests.
- TODO: Define future orchard terrain requirements.
- TODO: Confirm payload allowance for the collection mechanism.

## Phase 1 Output / Deliverables
- [ ] Design requirements note
- [ ] Robot architecture note
- [ ] Locomotion and mecanum design notes
- [ ] Motor and belt drive selection notes
- [ ] Power system plan
- [ ] Frame and chassis concept
- [ ] Shaft, bearing, and belt drive concept
- [ ] Collection mechanism concept list
- [ ] Sensor mounting plan
- [ ] Hardware bill of materials
- [ ] Mechanical risk register
- [ ] Phase 1 review checklist
