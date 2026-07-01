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

# Motor Belt Drive CAD Plan

## Purpose
Plan CAD layout for the M3508 motor, 20T/30T pulley concept, belt path, and tensioning mechanism.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Motor Selection - DJI RoboMaster M3508]]
- [[Shaft Bearing and Belt Drive]]
- [[Engineering Review Decisions]]

## Design Decisions
- Use DJI RoboMaster M3508 motor as provisional drive motor.
- Use belt drive from motor to independently supported wheel shaft.
- Compare 1:1 and 1.5:1 ratios.
- Start with 20T motor pulley and 30T wheel pulley for 1.5:1 concept.

## Dimensions To Define
- Motor body envelope.
- Motor mounting hole pattern.
- Motor shaft diameter: 10 mm reviewed value.
- Pulley outer diameters.
- Pulley bore sizes.
- Belt pitch, width, and length.
- Center distance between motor shaft and wheel shaft.
- Belt tension adjustment slot length.
- Belt guard clearance.

## CAD Modeling Notes
- Use simplified cylinders for pulleys until final pulley model is selected.
- Create adjustable motor mount slots.
- Check belt line alignment between pulleys.
- Leave tool access for motor mounting screws and belt tension adjustment.
- Model belt as simplified path or placeholder solid.

## URDF/Xacro Relevance
- Belt and pulleys may be visual-only geometry in URDF.
- Motor can be visual-only unless motor mass is included in inertial model.
- Wheel joint remains the primary moving joint for simulation.

## TODOs for Missing Dimensions
- TODO: Select belt pitch and width.
- TODO: Select exact 20T and 30T pulley models.
- TODO: Verify pulley bore and adapter needs for 10 mm motor shaft.
- TODO: Confirm motor mount dimensions.
- TODO: Confirm belt center distance after wheel module layout.

## Phase 2 Output / Deliverables
- [ ] Motor/pulley/belt CAD layout.
- [ ] Belt tensioning slot concept.
- [ ] Drive module clearance check.
- [ ] URDF visual simplification note.
