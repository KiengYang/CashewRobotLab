---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Motor Selection - DJI RoboMaster M3508

## Purpose
Document the assumed use of DJI RoboMaster M3508 motors and identify the calculations and verifications needed before final selection.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Math Model and State Space]]

## Key Design Decisions
- Use four DJI RoboMaster M3508 motors, one per wheel.
- Use belt drive to adapt motor speed/torque to the 100 mm mecanum wheels.
- Keep the M3508 as the provisional motor choice for Phase 1.
- Use reviewed M3508 values from [[Engineering Review Decisions]] as starting values for calculations.
- Use a 24 V class power system unless later controller verification requires a change.

## Engineering Assumptions
- The M3508 motors can provide enough torque for a 20-30 kg indoor mecanum platform after suitable gearing.
- Motor controllers compatible with M3508 motors will be available.
- Thermal behavior under sustained load must be checked experimentally.
- The motor choice is provisional until the motor controller, current limit, thermal behavior, and test results are confirmed.

## Reviewed M3508 Starting Values
- Rated voltage: 24 V
- No-load speed: 482 rpm
- Max continuous torque: 3 N*m
- Max rotational speed at 3 N*m: 469 rpm
- Motor weight: 365 g
- Output shaft diameter: 10 mm

## Manufacturer Specs Still To Verify
- TODO: Rated current and peak current.
- TODO: Recommended motor controller.
- TODO: Encoder/interface details.
- TODO: Thermal limits and duty cycle.
- TODO: Mounting pattern and mechanical envelope.
- TODO: Official source/document link for the reviewed values.

## Calculations Needed
- Required wheel torque for 20 kg, 25 kg, and 30 kg.
- Motor torque at 1:1 belt ratio.
- Motor torque at 1.5:1 belt ratio.
- Wheel RPM for target speed at 1:1 and 1.5:1.
- Motor RPM at selected belt ratio.
- Current draw estimate during acceleration and steady motion.
- Thermal margin for repeated starts/stops.
- Motor temperature trend during early tests.

## TODOs for Missing Data
- TODO: Link official DJI RoboMaster M3508 datasheet/manual or reviewed engineering source.
- TODO: Verify motor controller and communication protocol.
- TODO: Verify whether current limiting can be configured safely.
- TODO: Test one motor with load before final chassis integration.
- TODO: Decide whether 1:1 or 1.5:1 belt ratio is preferred after calculation.

## Phase 1 Output / Deliverables
- [ ] Verified motor spec table.
- [ ] Torque-speed calculation.
- [ ] Belt ratio recommendation: compare 1:1 and 1.5:1.
- [ ] Motor controller wiring and safety notes.
