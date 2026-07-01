---
type: literature
status: reading
authors: [Huiping Guo, Yi Li, Hao Wang, Tingwei Wang, Linrui Rong, Haoyu Wang, Zihao Wang, Chensi Wang, Jiao Zhang, Yaobin Huo, Shaomeng Guo]
year: 2024
title: Research on autonomous navigation system of greenhouse electric crawler tractor based on LiDAR
venue: Frontiers in Plant Science
doi: 10.3389/fpls.2024.1377269
url: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2024.1377269/full
tags: [literature, cashew-robot, crawler-robot, lidar, ros, navigation, agriculture]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: electric crawler tractor
environment: greenhouse
sensors: [LiDAR, IMU, wheel speed sensor]
methods: [ROS, Gmapping, AMCL, EKF, A*, DWA]
limitations: greenhouse setting differs from open cashew orchard terrain
relevance_to_cashew_robot: useful for crawler/skid-style platform navigation and ROS architecture
citation_todo: verify controller and platform details before design citation
---

# Research on autonomous navigation system of greenhouse electric crawler tractor based on LiDAR

#cashew-robot

## Paper Metadata
- **Title:** Research on autonomous navigation system of greenhouse electric crawler tractor based on LiDAR
- **Authors:** Huiping Guo, Yi Li, Hao Wang, Tingwei Wang, Linrui Rong, Haoyu Wang, Zihao Wang, Chensi Wang, Jiao Zhang, Yaobin Huo, Shaomeng Guo
- **Year:** 2024
- **Venue:** Frontiers in Plant Science
- **DOI:** 10.3389/fpls.2024.1377269
- **URL:** https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2024.1377269/full

## Main Research Area
Agricultural mobile robot navigation and [[Control and Stability]].

## Robot Type
Electric crawler tractor.

## Environment
Greenhouse environment; related but not identical to [[Unstructured Orchard Environment]].

## Sensors
- LiDAR
- IMU
- Wheel speed sensor

## Method
ROS-based mapping, localization, and navigation using Gmapping, AMCL, EKF sensor fusion, A* global planning, and DWA local planning.

## Limitation
Greenhouse navigation is more constrained than a cashew orchard. Crawler platform assumptions may not apply if the final robot uses wheels or mecanum drive.

## Relevance To My Project
Useful for evaluating crawler/skid-style mobility and ROS navigation architecture for agricultural environments.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[MOC - Robot System]]
- [[Autonomous Mobile Robot]]
- [[SLAM and Navigation]]
- [[Control and Stability]]

## Citation TODO
- TODO: Verify platform dimensions and control details before using in design comparison.
