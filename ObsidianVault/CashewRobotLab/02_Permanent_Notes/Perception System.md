---
type: permanent
status: seedling
tags: [perception, computer-vision, cashew-robot, robot-system, graph-view]
created: 2026-07-01
source_notes:
---

# Perception System

Perception is the subsystem responsible for detecting and localizing fallen cashew apples/nuts against debris (leaves, twigs, soil, stones) in orchard imagery, robust to variable outdoor lighting.

## In This Project
Perception output feeds both [[SLAM and Navigation]] (obstacle/terrain context) and [[Fallen Cashew Nut Collection]] (pickup targeting).

## Candidate Approaches
- Object detection (YOLO family, RT-DETR) fine-tuned on orchard-collected data
- Instance/semantic segmentation for nut vs. debris pixel classification
- Classical CV (color/shape filtering) as a lightweight fallback or pre-filter

## Sensors
- RGB camera
- RGB-D / stereo (for localization + pickup targeting)
- Possibly multispectral/NIR if visual discrimination proves insufficient

## Connected Notes
- [[MOC - Robot System]]
- [[Fallen Cashew Nut Collection]]
- [[SLAM and Navigation]]
- [[Autonomous Mobile Robot]]

## Open Questions
- TODO: Link papers on YOLO/CV-based fruit and nut detection (see [[Japar2024 - YOLOv4 Oil Palm Loose Fruit Detection]]).
- TODO: Decide on-device vs. edge-server inference tradeoff for target embedded hardware.
- TODO: Define dataset collection plan for orchard-specific training data.
