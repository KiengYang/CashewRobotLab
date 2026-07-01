---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Design Requirements

## Purpose
Define the first-pass mechanical and hardware requirements for the Phase 1 mobile base.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[Fallen Cashew Nut Collection]]

## Key Design Decisions
- Build a 4-wheel mecanum prototype for smooth floor validation.
- Keep the platform modular so a future cashew collection mechanism can be mounted.
- Use aluminum plate/profile to simplify fabrication and iteration.
- Use Jetson Orin Nano and STM32 as the assumed compute/control split.

## Engineering Assumptions
- Estimated full robot mass target: 20-30 kg.
- Initial terrain: smooth floor.
- Later terrain: orchard/unstructured ground with soil, leaves, small obstacles, and uneven patches.
- The base must be stable before perception, collection, or separation hardware is added.

## Functional Requirements
- Move forward/backward, strafe, rotate, and combine planar motions.
- Carry onboard computer, low-level controller, motor drivers, battery, sensors, and future collector payload.
- Provide mounting points for sensors and collection mechanism.
- Support safe emergency stop and manual override in later integration.

## Performance Requirements
- Target speed: TODO.
- Target acceleration: TODO.
- Minimum operating time: TODO.
- Maximum payload for future collection mechanism: TODO.
- Maximum slope for later orchard operation: TODO.
- Minimum ground clearance for later orchard operation: TODO.

## Mechanical Requirements
- Chassis must resist bending under expected static and dynamic loads.
- Wheel mounts must maintain alignment under belt tension.
- Motor mounts must allow belt tension adjustment.
- Battery and electronics must be protected from vibration and debris.

## Calculations Needed
- Mass budget by subsystem.
- Torque required per wheel.
- Battery current estimate.
- Belt tension and shaft load.
- Static stability margin.
- Frame deflection under load.

## TODOs for Missing Data
- TODO: Define robot footprint length and width.
- TODO: Define target payload mass.
- TODO: Verify wheel load rating.
- TODO: Verify motor driver current rating.
- TODO: Define desired runtime.
- TODO: Define initial indoor test course.

## Phase 1 Output / Deliverables
- [ ] Requirements table with target, minimum, and TODO fields.
- [ ] Mass budget.
- [ ] Initial acceptance criteria for smooth floor driving.
