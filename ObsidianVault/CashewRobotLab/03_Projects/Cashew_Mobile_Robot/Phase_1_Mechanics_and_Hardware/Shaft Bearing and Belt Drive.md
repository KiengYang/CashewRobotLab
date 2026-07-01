---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Shaft Bearing and Belt Drive

## Purpose
Define the initial belt-drive, shaft, and bearing concept for transferring motor power to each mecanum wheel.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[Control and Stability]]
- [[Math Model and State Space]]

## Key Design Decisions
- Use belt drive between each M3508 motor and mecanum wheel shaft.
- Use supported wheel shafts rather than relying on motor bearings.
- Include belt tension adjustment in the motor mount or idler layout.
- Start with 1:1 or 1.5:1 belt ratio.
- Preferred first belt concept: 20T motor pulley and 30T wheel pulley.
- Use independent wheel shaft support with two bearings per wheel.

## Engineering Assumptions
- Belt drive allows ratio tuning and flexible motor placement.
- Belt tension adds radial load to shafts and bearings.
- Dust and debris protection will become more important in orchard testing.
- A 1.5:1 belt ratio increases wheel torque and reduces wheel speed relative to motor speed.
- The 20T/30T pulley concept is a starting layout and must be checked for center distance, belt wrap, belt width, and chassis packaging.

## Belt Drive Parameters To Select
- Belt type: TODO.
- Belt pitch: TODO.
- Pulley tooth counts: start with 20T motor pulley and 30T wheel pulley; TODO verify final.
- Belt width: TODO.
- Center distance: TODO.
- Tensioning method: TODO.
- Guard/cover design: TODO.
- Wheel shaft bearing arrangement: two bearings per wheel.

## Calculations Needed
- Belt ratio based on required wheel torque and speed; compare 1:1 and 1.5:1.
- Belt tension from transmitted torque.
- Shaft bending from wheel load and belt tension.
- Bearing radial load.
- Key/set screw/clamp hub torque capacity.
- Belt tooth shear or allowable torque: TODO verify from belt supplier.
- Wheel speed and wheel torque using M3508 reviewed values from [[Engineering Review Decisions]].

## TODOs for Missing Data
- TODO: Verify motor shaft interface.
- TODO: Verify wheel hub interface.
- TODO: Select shaft diameter.
- TODO: Select bearing type and size.
- TODO: Select pulley and belt supplier.
- TODO: Confirm belt drive can fit within chassis envelope.
- TODO: Select belt pitch and belt width.
- TODO: Verify pulley bore for 10 mm motor output shaft or required adapter.

## Phase 1 Output / Deliverables
- [ ] Belt ratio calculation for 1:1 and 1.5:1.
- [ ] Shaft and bearing selection table.
- [ ] Wheel module cross-section sketch.
- [ ] Belt tensioning plan.
- [ ] Maintenance and guard plan.
