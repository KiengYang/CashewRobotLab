---
type: literature
status: reading
authors: [Abdelkrim Abanay, Lhoussaine Masmoudi, Mohamed El Ansari, Javier Gonzalez-Jimenez, Francisco-Angel Moreno]
year: 2022
title: "LIDAR-based autonomous navigation method for an agricultural mobile robot in strawberry greenhouse: AgriEco Robot"
venue: AIMS Electronics and Electrical Engineering
doi: 10.3934/electreng.2022019
url: https://www.aimspress.com/article/doi/10.3934/electreng.2022019?viewType=HTML
tags: [literature, cashew-robot, lidar, ros, agricultural-mobile-robot, navigation]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: four-wheel-drive agricultural mobile robot
environment: strawberry greenhouse
sensors: [2D LiDAR, embedded perception sensors]
methods: [2D point cloud processing, row guidance, motion control, ROS]
limitations: greenhouse row navigation does not cover outdoor cashew orchard conditions
relevance_to_cashew_robot: low-cost LiDAR row navigation baseline
citation_todo: verify robot hardware details before platform comparison
---

# LIDAR-based autonomous navigation method for an agricultural mobile robot in strawberry greenhouse

#cashew-robot

## Paper Metadata
- **Title:** LIDAR-based autonomous navigation method for an agricultural mobile robot in strawberry greenhouse: AgriEco Robot
- **Authors:** Abdelkrim Abanay, Lhoussaine Masmoudi, Mohamed El Ansari, Javier Gonzalez-Jimenez, Francisco-Angel Moreno
- **Year:** 2022
- **Venue:** AIMS Electronics and Electrical Engineering
- **DOI:** 10.3934/electreng.2022019
- **URL:** https://www.aimspress.com/article/doi/10.3934/electreng.2022019?viewType=HTML

## Main Research Area
LiDAR-based [[SLAM and Navigation]] for an agricultural [[Autonomous Mobile Robot]].

## Robot Type
Four-wheel-drive agricultural mobile robot, AgriEco Robot.

## Environment
Strawberry greenhouse.

## Sensors
- 2D LiDAR
- Embedded perception sensors

## Method
The method processes 2D point clouds to estimate robot heading and lateral offset relative to crop rows, then uses a motion controller for autonomous row guidance and row switching.

## Limitation
The paper is focused on greenhouse crop rows and pesticide spraying, not outdoor fallen cashew collection or separation.

## Relevance To My Project
Useful as a baseline for low-cost LiDAR row navigation and supervised agricultural robot movement.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[Autonomous Mobile Robot]]
- [[SLAM and Navigation]]
- [[ROS2 Simulation]]
- [[Control and Stability]]

## Citation TODO
- TODO: Verify full robot platform details before using as hardware evidence.
