---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
  - review
---

# Phase 1 Codex Review Report

## 1. Summary of Work Completed

Created a Phase 1 Mechanics & Hardware project section for the supervised autonomous mobile robot for fallen cashew nut collection and separation. The work defines the first-pass mechanical architecture for a stable 4-wheel mecanum mobile base using 100 mm mecanum wheels, DJI RoboMaster M3508 motors, belt drive transmission, aluminum frame materials, Jetson Orin Nano high-level compute, and STM32 low-level control.

The files are planning/design notes, not final engineering drawings. Manufacturer-dependent values and uncertain design values are marked as TODO rather than invented.

## 2. File List

| File name | File path | Purpose | Status |
|---|---|---|---|
| Phase 1 Overview.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Phase 1 Overview.md` | Overall Phase 1 scope, assumptions, deliverables, and missing data. | Created / Needs Review |
| Design Requirements.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Design Requirements.md` | Defines functional, performance, and mechanical requirements for the mobile base. | Created / Needs Review |
| Robot Architecture.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Robot Architecture.md` | Defines subsystem architecture: base, drive, power, compute, control, sensors, future collector. | Created / Needs Review |
| Locomotion System.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Locomotion System.md` | Documents the 4-wheel mecanum locomotion plan and indoor-first testing approach. | Created / Needs Review |
| Mecanum Wheel Design.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Mecanum Wheel Design.md` | Captures wheel assumptions, orientation needs, load/torque calculations still required. | Created / Needs Review |
| Motor Selection - DJI RoboMaster M3508.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Motor Selection - DJI RoboMaster M3508.md` | Documents provisional motor choice and required datasheet verification. | Created / Needs Review |
| Power System.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Power System.md` | Defines provisional power architecture, rails, battery, fusing, and E-stop needs. | Created / Needs Review |
| Frame and Chassis Design.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Frame and Chassis Design.md` | Defines aluminum plate/profile chassis concept and structural checks needed. | Created / Needs Review |
| Shaft Bearing and Belt Drive.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Shaft Bearing and Belt Drive.md` | Defines shaft, bearing, pulley, belt, and tensioning design work. | Created / Needs Review |
| Collection Mechanism Concepts.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Collection Mechanism Concepts.md` | Brainstorms future collection concepts and mounting/payload needs. | Created / Needs Review |
| Sensor Mounting Plan.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Sensor Mounting Plan.md` | Defines provisional sensor mounting approach and future URDF/TF needs. | Created / Needs Review |
| Hardware Bill of Materials.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Hardware Bill of Materials.md` | Provisional BOM with assumed and unknown components. | Created / Needs Review |
| Mechanical Risks and Mitigation.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Mechanical Risks and Mitigation.md` | Identifies mechanical and hardware risks with mitigation ideas. | Created / Needs Review |
| Phase 1 Review Checklist.md | `03_Projects/Cashew_Mobile_Robot/Phase_1_Mechanics_and_Hardware/Phase 1 Review Checklist.md` | Checklist for deciding readiness before Phase 2 CAD/URDF. | Created / Needs Review |

## 3. Main Design Assumptions

- Robot mass: estimated 20-30 kg.
- Wheel type and size: 4 mecanum wheels, 100 mm diameter assumed.
- Motor choice: DJI RoboMaster M3508 motors assumed, one per wheel.
- Transmission type: belt drive from motor to wheel shaft.
- Frame material: aluminum plate and/or aluminum profile.
- Processor: Jetson Orin Nano as main computer.
- Low-level controller: STM32.
- Surface/environment: smooth indoor floor first; orchard/unstructured terrain later.
- Collection mechanism assumptions: collection mechanism is future work; Phase 1 base should reserve space, payload, and power for a future fallen cashew collection and separation module.
- Mecanum suitability: assumed useful for indoor maneuverability, but orchard performance is unverified.
- Exact specifications: motor, wheel, belt, battery, chassis, and sensor details must be verified from datasheets, supplier pages, measurements, or testing.

## 4. Key Design Decisions Made

- Locomotion: 4-wheel mecanum platform selected for smooth-floor omnidirectional testing.
- Motor placement: one motor per wheel, with motor placement flexible because belt drive allows offset mounting.
- Belt drive: selected provisionally to tune speed/torque ratio and avoid direct motor loading at the wheel shaft.
- Chassis/frame: aluminum plate/profile selected for modular fabrication and easy iteration.
- Shaft and bearing support: wheel shafts should be independently supported so wheel loads and belt tension do not rely only on motor bearings.
- Power system: shared battery with regulated rails for motors, Jetson Orin Nano, STM32, and sensors; battery voltage/capacity still TODO.
- Sensor mounting: modular and adjustable mounts, with space for future camera/RGB-D/LiDAR/IMU and later URDF/TF frame definitions.
- Collection mechanism concept: postponed until base is stable; candidate ideas include scoop, brush, conveyor, vacuum-assisted pickup, and selective gripper/picker.

## 5. Calculations Included

The notes identify required calculations but do not complete numerical calculations yet because key input values are still TODO.

Calculations/formulas still needed:

- Total mass budget by subsystem.
- Static load per wheel for 20 kg, 25 kg, and 30 kg cases.
- Required wheel torque for straight motion, strafing, rotation, acceleration, and braking.
- Wheel RPM for target robot speed.
- Motor RPM and torque after belt ratio.
- Belt pulley ratio selection.
- Belt tension from transmitted torque.
- Shaft bending from wheel load and belt tension.
- Bearing radial load.
- Battery current draw and runtime.
- Regulator thermal dissipation.
- Frame deflection under estimated load.
- Center of gravity estimate.
- Tip-over angle and stability margin.
- Sensor field-of-view and mounting height checks.
- Future collector payload effect on stability.

## 6. TODOs and Missing Data

- [ ] Confirm exact robot mass.
- [ ] Define target payload mass for future collection mechanism.
- [ ] Verify 100 mm mecanum wheel load rating, hub bore, roller material, and mounting pattern.
- [ ] Verify DJI RoboMaster M3508 rated voltage, current, speed, torque, mass, encoder/interface, and required motor controller.
- [ ] Select motor controller.
- [ ] Select battery voltage, chemistry, and capacity.
- [ ] Define target runtime.
- [ ] Define target maximum speed and acceleration.
- [ ] Select belt type, pitch, width, pulley tooth counts, and center distance.
- [ ] Select shaft diameter and material.
- [ ] Select bearing type and arrangement.
- [ ] Define chassis dimensions.
- [ ] Define wheelbase and track width.
- [ ] Select aluminum profile size and plate thickness.
- [ ] Estimate center of gravity.
- [ ] Define ground clearance.
- [ ] Define smooth-floor acceptance test course.
- [ ] Define later orchard terrain requirements.
- [ ] Choose initial sensor suite.
- [ ] Verify Jetson Orin Nano power and interface requirements.
- [ ] Select exact STM32 board.
- [ ] Define Jetson-to-STM32 communication protocol.
- [ ] Decide whether collecting cashew apple, cashew nut, or both.
- [ ] Measure typical cashew size, mass, and shape.
- [ ] Select final collection mechanism concept.
- [ ] Add supplier links, prices, datasheets, and component masses to BOM.

## 7. Graph / Link Structure

Every Phase 1 note links to:

- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]

Related concept notes used across the section include:

- [[Fallen Cashew Nut Collection]]
- [[Unstructured Orchard Environment]]
- [[Control and Stability]]
- [[Math Model and State Space]]
- [[ROS2 Simulation]]
- [[SLAM and Navigation]]
- [[MOC - Research Gaps]]

This makes the Phase 1 notes visible from the robot system hub and connected to the broader Obsidian graph for mechanics, autonomy, simulation, control, and collection-system planning.

## 8. Engineering Risks

- Mecanum wheels may slip or perform poorly on dusty, uneven, or soft orchard surfaces.
- Motor torque may be insufficient for a 20-30 kg robot if belt ratio and current limits are not chosen correctly.
- Belt drive may skip, stretch, or add excessive shaft/bearing loads.
- Frame flex may change wheel alignment and harm mecanum motion quality.
- Battery or power distribution may be undersized for motor peak current.
- Jetson/STM32 and sensors may be affected by motor electrical noise.
- Robot may tip or become unstable when a future collection mechanism and payload are added.
- Sensor mounts may vibrate or block future collection hardware.
- Exposed belts and pulleys may collect dust/debris during later orchard tests.
- Lack of verified datasheets could lead to incorrect torque, current, thermal, or structural assumptions.

## 9. Questions for ChatGPT Review

1. For a 20-30 kg 4-wheel mecanum robot with 100 mm wheels, what motor torque and wheel RPM targets should be used for smooth-floor testing?
2. Is the DJI RoboMaster M3508 a reasonable motor choice for this mass range, assuming belt reduction is used?
3. What belt reduction ratio should be considered first for balancing torque, speed, and controllability?
4. Should the wheel shafts be supported by two bearings per wheel, and what bearing arrangement is recommended?
5. What chassis footprint, wheelbase, and track width would improve stability for a 20-30 kg mecanum base?
6. What aluminum profile size and plate thickness should be considered for an early prototype?
7. What battery voltage and capacity range should be evaluated once M3508 controller requirements are verified?
8. What sensor mounting positions should be reserved now for later camera/RGB-D/LiDAR-based navigation and cashew detection?
9. What early tests should be performed to decide whether mecanum wheels are acceptable before moving toward orchard terrain?
10. What mechanical interfaces should be included in Phase 1 so a future cashew collection/separation mechanism can be added without redesigning the whole base?

## 10. Recommended Next Step

Phase 1 is ready for engineering review, but it is not ready for fabrication or Phase 2 CAD/URDF as a final design. The structure, assumptions, risks, and deliverables are in place. Before moving to Phase 2, the main missing values should be confirmed: motor/controller specifications, wheel load rating, belt ratio, chassis dimensions, battery selection, mass budget, shaft/bearing selection, and initial indoor test requirements.

Recommended next action: ask ChatGPT or an engineering reviewer to check the assumptions and answer the 10 review questions above, then update the Phase 1 notes with verified values and calculations.
