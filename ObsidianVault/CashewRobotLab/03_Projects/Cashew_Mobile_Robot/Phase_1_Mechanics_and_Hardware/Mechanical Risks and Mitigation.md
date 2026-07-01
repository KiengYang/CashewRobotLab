---
project: cashew-mobile-robot
phase: 1
type: project-note
tags:
  - cashew-robot
  - mechanics
  - hardware
---

# Mechanical Risks and Mitigation

## Purpose
Identify Phase 1 mechanical risks early and define mitigation actions before fabrication and testing.

## Required Graph Links
- [[MOC - Robot System]]
- [[Mechanics and Hardware]]
- [[Autonomous Mobile Robot]]
- [[MOC - Research Gaps]]
- [[Control and Stability]]

## Key Design Decisions
- Treat mecanum performance outdoors as a risk, not a confirmed capability.
- Keep the first base modular so drive modules can be redesigned.
- Verify motor, wheel, belt, and power ratings before full-load testing.

## Engineering Assumptions
- Smooth-floor testing is lower risk than orchard testing.
- A 20-30 kg robot can still cause injury or component damage if uncontrolled.
- Belt tension and chassis flex can affect wheel alignment and mecanum performance.

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Mecanum wheels slip on dusty or uneven surfaces | Medium | High | Test smooth floor first; compare later with skid-steer/tracked options |
| Motor torque insufficient | TODO | High | Complete torque calculations and bench tests |
| Belt skips under acceleration | TODO | Medium | Select proper belt pitch/width and tensioner |
| Frame flex changes wheel alignment | Medium | Medium | Use stiffness checks and add bracing |
| Battery/current supply inadequate | TODO | High | Build power budget and current limits |
| Robot tips with future collector | TODO | High | Keep battery low; calculate center of mass |
| Sensor mounts vibrate | Medium | Medium | Use stiff mounts and vibration isolation if needed |
| Debris enters belt drive outdoors | Medium later | Medium | Add belt guards for outdoor phase |

## Calculations Needed
- Torque margin.
- Belt safety factor.
- Tip-over angle.
- Frame deflection.
- Bearing load margin.
- Thermal load estimate for motors and regulators.

## TODOs for Missing Data
- TODO: Verify component ratings.
- TODO: Define risk severity scale.
- TODO: Perform indoor drive test.
- TODO: Perform loaded drive test with 20 kg, 25 kg, and 30 kg equivalent mass.
- TODO: Record failures during testing.

## Phase 1 Output / Deliverables
- [ ] Risk register updated after each test.
- [ ] Mitigation actions assigned.
- [ ] Go/no-go criteria for moving beyond smooth-floor tests.
