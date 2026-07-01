---
type: literature
status: reading
authors: [Khalid El Amraoui, Mohamed El Ansari, Mouataz Lghoul, Mustapha El Alaoui, Abdelkrim Abanay, Bouazza Jabri, Lhoussaine Masmoudi, Jose Valente de Oliveira]
year: 2024
title: Embedding a Real-Time Strawberry Detection Model into a Pesticide-Spraying Mobile Robot for Greenhouse Operation
venue: Applied Sciences
doi: 10.3390/app14167195
url: https://www.mdpi.com/2076-3417/14/16/7195
tags: [literature, cashew-robot, yolo, embedded-ai, mobile-robot, perception]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: small pesticide-spraying mobile robot
environment: strawberry greenhouse
sensors: [ZED stereo camera, omnidirectional camera, Hokuyo 2D LiDAR]
methods: [YOLOv3, ONNX, NVIDIA Jetson TX2, embedded real-time detection]
limitations: greenhouse spraying differs from fallen cashew collection and separation
relevance_to_cashew_robot: edge perception deployment for small agricultural robots
citation_todo: verify whether YOLOv3 or other YOLO variants should be cited for the final method summary
---

# Embedding a Real-Time Strawberry Detection Model into a Pesticide-Spraying Mobile Robot for Greenhouse Operation

#cashew-robot

## Paper Metadata
- **Title:** Embedding a Real-Time Strawberry Detection Model into a Pesticide-Spraying Mobile Robot for Greenhouse Operation
- **Authors:** Khalid El Amraoui, Mohamed El Ansari, Mouataz Lghoul, Mustapha El Alaoui, Abdelkrim Abanay, Bouazza Jabri, Lhoussaine Masmoudi, Jose Valente de Oliveira
- **Year:** 2024
- **Venue:** Applied Sciences
- **DOI:** 10.3390/app14167195
- **URL:** https://www.mdpi.com/2076-3417/14/16/7195

## Main Research Area
Embedded perception for agricultural [[Autonomous Mobile Robot]] systems.

## Robot Type
Small pesticide-spraying mobile robot.

## Environment
Strawberry greenhouse.

## Sensors
- ZED stereo camera
- Omnidirectional camera
- Hokuyo URG-04LX-UG01 2D LiDAR

## Method
YOLO-based real-time strawberry plant detection, implemented on the AgriEco robot with ONNX acceleration and NVIDIA Jetson TX2 hardware.

## Limitation
The task is greenhouse spraying, not collection or separation. The target class and environment differ from fallen cashew orchard conditions.

## Relevance To My Project
Useful for edge deployment of real-time perception on a small agricultural robot and for thinking about embedded compute limits.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[MOC - Robot System]]
- [[Autonomous Mobile Robot]]
- [[Fallen Cashew Nut Collection]]
- [[ROS2 Simulation]]

## Citation TODO
- TODO: Verify final model version and hardware configuration before using in perception design.
