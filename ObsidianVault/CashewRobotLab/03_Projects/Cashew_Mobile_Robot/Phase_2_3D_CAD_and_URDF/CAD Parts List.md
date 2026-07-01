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

# CAD Parts List

## Purpose
List the CAD parts and assemblies needed for the Phase 2 Fusion 360 model.

## Required Graph Links
- [[MOC - Robot System]]
- [[3D CAD and URDF]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[ROS2 Simulation]]

## Related Phase 1 Notes
- [[Hardware Bill of Materials]]
- [[Engineering Review Decisions]]
- [[Robot Architecture]]

## Design Decisions
- Use separate CAD components for parts that may change independently.
- Use simplified purchased-part models when exact CAD files are unavailable.
- Track whether each CAD part is final, placeholder, or TODO.

## Dimensions To Define
- All purchased component dimensions.
- All custom plate and bracket dimensions.
- Fastener sizes.
- Hole patterns.
- Clearance envelopes.

## CAD Modeling Notes
| CAD item | Type | Status | Notes |
|---|---|---|---|
| Main base plate | Custom | TODO | 3-5 mm aluminum plate |
| Aluminum frame rails | Custom/purchased | TODO | 3030 if mass approaches 30 kg |
| Wheel module plate | Custom | TODO | One per wheel |
| 100 mm mecanum wheel | Purchased | TODO | Need exact supplier model |
| M3508 motor | Purchased | TODO | Need CAD envelope/mounting pattern |
| 20T motor pulley | Purchased | TODO | Need pitch/bore |
| 30T wheel pulley | Purchased | TODO | Need pitch/bore |
| Belt | Purchased | TODO | Need pitch/width/length |
| Wheel shaft | Custom | TODO | Need diameter/material |
| Bearings | Purchased | TODO | Two per wheel |
| Jetson mount | Custom | TODO | Board/enclosure dimensions needed |
| STM32 mount | Custom | TODO | Board model needed |
| Battery mount | Custom | TODO | Battery model needed |
| Sensor brackets | Custom | TODO | Sensor models needed |
| Collector interface | Custom | TODO | Placeholder only |

## URDF/Xacro Relevance
- Parts list should map to visual mesh exports and simplified collision geometry.
- Purchased components may be exported as visual meshes but simplified in collision.
- Custom parts should have known origins and units.

## TODOs for Missing Dimensions
- TODO: Add exact part numbers.
- TODO: Add supplier CAD files or measurements.
- TODO: Add mass values for inertial modeling.
- TODO: Add export filenames for URDF meshes.

## Phase 2 Output / Deliverables
- [ ] CAD parts list complete.
- [ ] Placeholder vs final CAD status marked.
- [ ] Mesh export list prepared.
- [ ] URDF link mapping started.
