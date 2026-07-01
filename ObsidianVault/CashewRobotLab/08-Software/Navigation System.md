---
tags: [software, navigation, ros2]
---

# Navigation System

## Goal
Enable the robot to traverse unstructured orchard terrain, cover the operational area efficiently, and avoid obstacles (trees, roots, debris, people) while supporting supervised intervention.

## Stack (planned)
- ROS2 Nav2 as baseline navigation framework
- SLAM (e.g., slam_toolbox or RTAB-Map) for mapping if GPS is unreliable under canopy
- GPS/RTK fusion where available in open orchard areas
- Costmap layers tuned for unstructured/soft terrain (mud, fallen branches)

## Coverage Planning
- Boustrophedon or similar coverage path planning for systematic orchard traversal
- Reactive replanning around dynamic obstacles

## Localization
- Sensor fusion: wheel odometry + IMU + GPS (+ visual odometry if canopy blocks GPS)

## Terrain Considerations
- Slopes, uneven ground, debris piles
- Traction control / stall detection for drivetrain

## Open Questions
- GPS reliability under tree canopy
- Coverage completeness vs. battery/time budget
- Handling of dynamic obstacles (workers, animals)

## Related
- [[Perception System]] (obstacle/terrain classification)
- [[Supervised Autonomy]] (operator takeover on navigation failure)
