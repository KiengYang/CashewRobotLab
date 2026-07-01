---
tags: [hardware, embedded, electronics]
---

# Embedded System

## Goal
Define the onboard compute, sensing, actuation, and power architecture that meets real-time, cost, and field-durability constraints.

## Compute Candidates
- Single-board computer (e.g., Jetson-class for onboard inference) for perception/navigation
- Microcontroller (e.g., STM32/ESP32) for low-level motor and sensor I/O
- Split architecture: SBC for high-level autonomy, MCU for real-time actuator control

## Sensors
- RGB / depth camera
- IMU
- Wheel encoders
- GPS/RTK module
- Battery/current monitoring

## Actuators
- Drive motors + motor controllers
- Pickup mechanism actuators
- Separation mechanism actuators

## Communication
- Onboard: ROS2 over Ethernet/USB or serial link (MCU <-> SBC)
- Offboard (supervision): Wi-Fi / cellular / radio telemetry link — see [[Supervised Autonomy]]

## Power Budget
Track estimated vs. measured power draw per subsystem; update as hardware is selected.

## Open Questions
- Battery capacity vs. operational duration target
- Thermal management for compute under field sun exposure
- IP rating / weatherproofing needs

## Related
- [[CAD Design]]
- [[System Architecture]]
