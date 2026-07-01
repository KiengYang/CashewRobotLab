---
type: moc
status: active
tags: [moc, papers, literature, graph-view, cashew-robot]
created: 2026-06-23
---

# MOC - Papers

This map is the paper hub for the cashew mobile robot research system. Use it to connect each literature note to topics, methods, robot components, environments, and research gaps.

## Main Paper Collections
- [[Paper Search - Cashew Mobile Robot]]
- [[Literature Review Matrix]]
- [[Research Roadmap]]
- [[Research Questions and Gaps]]

## Core Topic Links
- [[Autonomous Mobile Robot]]
- [[Unstructured Orchard Environment]]
- [[Fallen Cashew Nut Collection]]
- [[ROS2 Simulation]]
- [[SLAM and Navigation]]
- [[Math Model and State Space]]
- [[Control and Stability]]

## Paper-To-Topic Linking Pattern
Each literature note should link to at least one note in each useful category:

- Research area: [[Autonomous Mobile Robot]], [[Fallen Cashew Nut Collection]]
- Environment: [[Unstructured Orchard Environment]]
- Method: [[ROS2 Simulation]], [[SLAM and Navigation]], [[Math Model and State Space]], [[Control and Stability]]
- System component: [[MOC - Robot System]]
- Gap: [[MOC - Research Gaps]]

## Dataview Paper Table

```dataview
TABLE
  title AS "Title",
  authors AS "Authors",
  year AS "Year",
  venue AS "Venue",
  doi AS "DOI",
  robot_type AS "Robot Type",
  environment AS "Environment",
  sensors AS "Sensors",
  methods AS "Methods",
  limitations AS "Limitations",
  relevance_to_cashew_robot AS "Relevance"
FROM "01_Literature_Notes"
WHERE type = "literature"
SORT year DESC, file.name ASC
```

## Papers By Roadmap Stage

### Mechanics & Hardware
- TODO: Link papers about mobile bases, wheel selection, crawler/skid-steer systems, collection mechanisms, and separation mechanisms.

### 3D CAD / URDF
- TODO: Link papers or documentation notes on CAD-to-URDF workflows and robot description modeling.

### Math Model / State-Space
- TODO: Link papers on mobile robot kinematics, dynamics, state-space modeling, and rough-terrain modeling.

### ROS2 / Simulation
- TODO: Link ROS2, Gazebo, Nav2, and agricultural simulation papers or official documentation notes.

### SLAM & Navigation
- TODO: Link orchard navigation, LiDAR SLAM, RGB-D navigation, row following, and path-planning papers.

### Control & Stability
- TODO: Link papers about control, stability, slip, slope, payload changes, and field robot safety.

### Testing & Evaluation
- TODO: Link papers with evaluation metrics, field-test protocols, collection-rate metrics, separation quality metrics, and operator intervention metrics.

## Citation Safety
- Do not cite a paper from this MOC alone.
- Convert each source lead into a full note using [[paper-summary-agent]].
- Audit metadata using [[citation-checker-agent]].
- Use `TODO` for missing or uncertain details.
