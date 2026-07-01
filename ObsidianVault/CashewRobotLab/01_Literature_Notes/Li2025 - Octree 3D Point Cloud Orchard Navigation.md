---
type: literature
status: reading
authors: [Hailong Li, Kai Huang, Yuanhao Sun, Xiaohui Lei, Quanchun Yuan, Jinqi Zhang, Xiaolan Lv]
year: 2025
title: An autonomous navigation method for orchard mobile robots based on octree 3D point cloud optimization
venue: Frontiers in Plant Science
doi: 10.3389/fpls.2024.1510683
url: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2024.1510683/full
tags: [literature, cashew-robot, autonomous-mobile-robot, orchard-navigation, lidar, path-planning]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: orchard mobile robot
environment: pear orchard
sensors: [3D LiDAR, RTK-GNSS]
methods: [octree point cloud optimization, improved RRT*, pure pursuit]
limitations: transfer to cashew orchards is untested
relevance_to_cashew_robot: 3D LiDAR mapping and path planning for orchard navigation
citation_todo: verify full paper before manuscript citation
---

# An autonomous navigation method for orchard mobile robots based on octree 3D point cloud optimization

#cashew-robot

## Paper Metadata
- **Title:** An autonomous navigation method for orchard mobile robots based on octree 3D point cloud optimization
- **Authors:** Hailong Li, Kai Huang, Yuanhao Sun, Xiaohui Lei, Quanchun Yuan, Jinqi Zhang, Xiaolan Lv
- **Year:** 2025
- **Venue:** Frontiers in Plant Science
- **DOI:** 10.3389/fpls.2024.1510683
- **URL:** https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2024.1510683/full

## Main Research Area
[[SLAM and Navigation]] for [[Autonomous Mobile Robot]] operation in orchard environments.

## Robot Type
Orchard mobile robot platform.

## Environment
Pear orchard; relevant to [[Unstructured Orchard Environment]] but not directly tested in cashew orchards.

## Sensors
- 3D LiDAR
- RTK-GNSS

## Method
The paper proposes octree-based optimization of 3D orchard point clouds and uses octree nodes for improved RRT* path planning, with pure pursuit used for path tracking.

## Limitation
The reported validation is orchard-specific. Transfer to fallen cashew collection conditions with leaf litter, soil, and irregular tree spacing is TODO.

## Relevance To My Project
Useful for designing LiDAR-based navigation and point-cloud simplification for the supervised cashew collection robot.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[SLAM and Navigation]]
- [[ROS2 Simulation]]

## Citation TODO
- TODO: Check full text before using detailed performance values in a manuscript.
