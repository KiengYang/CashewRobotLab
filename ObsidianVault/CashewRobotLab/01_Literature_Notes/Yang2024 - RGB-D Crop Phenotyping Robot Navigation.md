---
type: literature
status: reading
authors: [Meng Yang, Chenglong Huang, Zhengda Li, Yang Shao, Jinzhan Yuan, Wanneng Yang, Peng Song]
year: 2024
title: Autonomous navigation method based on RGB-D camera for a crop phenotyping robot
venue: Journal of Field Robotics
doi: 10.1002/rob.22379
url: https://onlinelibrary.wiley.com/doi/10.1002/rob.22379
tags: [literature, cashew-robot, rgb-d, semantic-segmentation, navigation, agricultural-robot]
project: cashew-mobile-robot
created: 2026-06-23
robot_type: crop phenotyping mobile robot
environment: field crop rows
sensors: [RGB-D camera]
methods: [PP-LiteSeg, semantic segmentation, fuzzy control, row transition]
limitations: phenotyping row navigation is not fallen crop collection
relevance_to_cashew_robot: useful for RGB-D row navigation and target approach ideas
citation_todo: verify full paper details through Wiley access
---

# Autonomous navigation method based on RGB-D camera for a crop phenotyping robot

#cashew-robot

## Paper Metadata
- **Title:** Autonomous navigation method based on RGB-D camera for a crop phenotyping robot
- **Authors:** Meng Yang, Chenglong Huang, Zhengda Li, Yang Shao, Jinzhan Yuan, Wanneng Yang, Peng Song
- **Year:** 2024
- **Venue:** Journal of Field Robotics
- **DOI:** 10.1002/rob.22379
- **URL:** https://onlinelibrary.wiley.com/doi/10.1002/rob.22379

## Main Research Area
RGB-D perception for [[SLAM and Navigation]].

## Robot Type
Crop phenotyping mobile robot.

## Environment
Field crop rows; TODO: verify crop type and site conditions from full text.

## Sensors
- RGB-D camera

## Method
The paper uses PP-LiteSeg semantic segmentation on RGB-D data, extracts navigation feature points, computes angle and lateral deviations, and uses fuzzy control for row navigation and row transition.

## Limitation
The task is phenotyping navigation rather than fallen fruit/nut collection or separation.

## Relevance To My Project
Useful for RGB-D row-following and possible approach behavior for scanning cashew orchard ground.

## Connected Notes
- [[MOC - Papers]]
- [[MOC - Methods]]
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[SLAM and Navigation]]
- [[Control and Stability]]

## Citation TODO
- TODO: Verify experimental setup and robot platform details from full text.
