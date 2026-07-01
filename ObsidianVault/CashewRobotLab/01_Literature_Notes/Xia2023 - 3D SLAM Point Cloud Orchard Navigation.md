---
type: literature
status: reading
authors: [Ye Xia, Xiaohui Lei, Jian Pan, Luwei Chen, Zhen Zhang, Xiaolan Lyu]
year: 2023
title: Research on orchard navigation method based on fusion of 3D SLAM and point cloud positioning
venue: Frontiers in Plant Science
doi: 10.3389/fpls.2023.1207742
url: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1207742/full
tags: [literature, cashew-robot, orchard-navigation, slam, lidar, sensor-fusion]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: orchard mobile robot
environment: trellis orchard
sensors: [3D LiDAR, RTK, TODO verify complete sensor list]
methods: [3D SLAM, point cloud positioning, NDT, vector map, path tracking]
limitations: manual vector map planning may limit transfer to less structured orchards
relevance_to_cashew_robot: supports orchard localization and SLAM design choices
citation_todo: verify full onboard sensor list
---

# Research on orchard navigation method based on fusion of 3D SLAM and point cloud positioning

#cashew-robot

## Paper Metadata
- **Title:** Research on orchard navigation method based on fusion of 3D SLAM and point cloud positioning
- **Authors:** Ye Xia, Xiaohui Lei, Jian Pan, Luwei Chen, Zhen Zhang, Xiaolan Lyu
- **Year:** 2023
- **Venue:** Frontiers in Plant Science
- **DOI:** 10.3389/fpls.2023.1207742
- **URL:** https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1207742/full

## Main Research Area
[[SLAM and Navigation]] for orchard robots using 3D point clouds.

## Robot Type
Orchard mobile robot / autonomous orchard vehicle.

## Environment
Trellis orchard; related to [[Unstructured Orchard Environment]] but more structured than many cashew orchards.

## Sensors
- 3D LiDAR
- RTK
- TODO: Verify complete sensor list from full text.

## Method
The paper combines 3D SLAM, point-cloud filtering, NDT matching, RTK information, manually planned vector maps, and path tracking for orchard navigation.

## Limitation
The navigation approach depends on structured orchard geometry and manually planned vector maps; transfer to irregular cashew orchards requires validation.

## Relevance To My Project
Useful for comparing map-based orchard navigation strategies before choosing the cashew robot navigation stack.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[SLAM and Navigation]]
- [[ROS2 Simulation]]

## Citation TODO
- TODO: Verify hardware platform and complete sensor details.
