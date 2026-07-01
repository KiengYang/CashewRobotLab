---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Hardware Bill of Materials

## Purpose
Track Phase 1 hardware components, quantities, status, and missing specifications.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]
- [[Control and Stability]]

## Key Design Decisions
- Treat the BOM as provisional until datasheets and supplier pages are verified.
- Separate required Phase 1 base components from future collection mechanism parts.
- Include TODO where model, quantity, price, or specification is unknown.

## Engineering Assumptions
- Four independent drive modules are required.
- The robot will use Jetson Orin Nano and STM32.
- The frame will use aluminum plate/profile.
- Belt drive hardware is required for each wheel module.

## Phase 1 BOM Table

| Category | Item | Quantity | Status | Notes |
|---|---:|---:|---|---|
| Wheel | 100 mm mecanum wheel | 4 | assumed | TODO: verify load rating and hub |
| Motor | DJI RoboMaster M3508 | 4 | assumed | TODO: verify specs and controller |
| Transmission | Belt | 4 | TODO | TODO: select pitch, width, length |
| Transmission | Motor pulley | 4 | TODO | TODO: select tooth count |
| Transmission | Wheel pulley | 4 | TODO | TODO: select tooth count |
| Shaft | Wheel shaft | 4 | TODO | TODO: select diameter/material |
| Bearing | Shaft bearings | 8 or TODO | TODO | TODO: choose bearing arrangement |
| Frame | Aluminum plate/profile | TODO | assumed | TODO: select sizes |
| Compute | Jetson Orin Nano | 1 | assumed | TODO: verify power and mounting |
| Controller | STM32 board | 1 | assumed | TODO: select exact board |
| Power | Battery | 1 | TODO | TODO: select voltage/capacity |
| Power | Fuse/emergency stop | TODO | TODO | Required for safety |
| Sensor | IMU | 1 | TODO | TODO: select model |
| Sensor | Camera/RGB-D/LiDAR | TODO | TODO | Depends on Phase 1 scope |
| Fasteners | Bolts, nuts, spacers | TODO | TODO | TODO: standardize sizes |

## Calculations Needed
- Total cost.
- Total mass.
- Power budget.
- Spare parts quantity.
- Lead time and supplier availability.

## TODOs for Missing Data
- TODO: Add supplier links.
- TODO: Add unit prices.
- TODO: Add component masses.
- TODO: Add verified datasheet links.
- TODO: Mark purchased/ordered/received status.

## Phase 1 Output / Deliverables
- [ ] Verified BOM table.
- [ ] Cost estimate.
- [ ] Mass estimate.
- [ ] Supplier and datasheet list.
