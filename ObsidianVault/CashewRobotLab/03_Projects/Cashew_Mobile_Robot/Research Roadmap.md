---
type: project
status: active
tags: [robotics, agriculture, cashew, autonomous-mobile-robot, ros2]
created: 2026-06-23
---

# Research Roadmap

Project: [[Project - Cashew Mobile Robot]]

Working title: Supervised Autonomous Mobile Robot for Fallen Cashew Nut Collection and Separation in Unstructured Orchards

## Purpose
This roadmap organizes the project from physical robot design toward simulation, navigation, control, and field evaluation. It should be updated as evidence is added through [[Literature Review Matrix]] and [[Research Questions and Gaps]].

## 1. Mechanics & Hardware

### Goal
Define a robot platform that can move through unstructured orchard terrain, collect fallen cashew apples/nuts, and support a separation mechanism.

### Design questions
- What locomotion style is most suitable: [[Differential drive]], [[Skid-steer kinematics]], [[Mecanum wheel kinematics]], tracked drive, or hybrid?
- What ground clearance, wheel diameter, tire type, and chassis layout are needed for soil, leaves, small stones, roots, and slope?
- What payload capacity is required for collected cashew apples/nuts and the separation system?
- How should the collector interface with fallen cashews without excessive soil intake or fruit damage?

### Outputs
- [ ] Terrain and payload requirement table
- [ ] Locomotion comparison table
- [ ] First chassis concept
- [ ] Collection mechanism concept
- [ ] Separation mechanism concept

### Evidence needed
- TODO: Add papers or field reports on orchard terrain mobile robots.
- TODO: Add sources on cashew fruit/nut physical properties and post-harvest handling.
- TODO: Add sources comparing wheel, skid-steer, mecanum, and tracked bases in outdoor terrain.

## 2. 3D CAD / URDF

### Goal
Translate the mechanical concept into a CAD model and then into a simulation-ready robot description.

### Design questions
- Which components need to be modeled accurately for simulation: chassis, wheels, collector, separator, sensors, battery, and payload bin?
- What coordinate frames should be defined for base, wheels, sensors, collector, and center of mass?
- How should mass, inertia, collision geometry, and visual geometry be simplified for ROS 2 and Gazebo?

### Outputs
- [ ] CAD assembly
- [ ] Simplified collision model
- [ ] URDF or Xacro robot description
- [ ] TF frame diagram
- [ ] Sensor placement diagram

### Evidence needed
- TODO: Add sources or tutorials for URDF/Xacro modeling of mobile robots.
- TODO: Add sources on Gazebo-compatible inertial and contact modeling.

## 3. Math Model / State-Space

### Goal
Build a mathematical model that supports motion control, stability analysis, and simulation interpretation.

### Modeling topics
- [[Robot state-space modeling]]
- [[Mobile robot kinematics]]
- [[Wheel-ground interaction]]
- [[Center of mass and stability]]
- [[State estimation]]

### Candidate states
- Position and heading: x, y, yaw
- Body-frame velocities: longitudinal, lateral, yaw rate
- Wheel angular velocities
- Optional terrain/contact terms
- Optional payload mass or bin-fill estimate

### Outputs
- [ ] Kinematic model
- [ ] Dynamic assumptions
- [ ] State-space representation
- [ ] Input and disturbance definitions
- [ ] Stability constraints for slope, turning, and payload changes

### Evidence needed
- TODO: Add sources on state-space modeling for mobile robots.
- TODO: Add sources on outdoor terrain disturbance modeling.
- TODO: Add sources on stability margins for small agricultural robots.

## 4. ROS 2 / Simulation

### Goal
Create a simulation workflow that tests the robot before hardware deployment.

### Simulation questions
- ~~Which ROS 2 distribution and Gazebo version will be used?~~ Decided 2026-07-01: Jazzy + Gazebo Harmonic — see [[ROS2 Simulation]].
- What simulated orchard world is needed: soil, trees, leaves, fallen cashews, slope, obstacles, and lighting? (still open — current world is flat ground + 13 irregularly placed, varied-size tree-trunk cylinders (updated 2026-07-02 from an original perfect 3x3 grid, to unblock SLAM/Nav2 testing and avoid a suspected SLAM aliasing issue); still no soil texture, real tree/canopy models, slope, or fallen-cashew objects)
- What sensor stack is realistic: RGB camera, depth camera, LiDAR, IMU, wheel odometry, GPS, or RTK-GPS? (front + down camera, 2D LiDAR, IMU modeled in the first-sim URDF; GPS/RTK not yet added)
- How will collection and separation be represented in simulation? (not started)

### Outputs
- [x] ROS 2 workspace structure — `ROS2_WS/src/{cashew_robot_description,cashew_robot_bringup,cashew_robot_gazebo}`
- [ ] Gazebo orchard world — flat ground + placeholder tree-trunk obstacles only so far, not the real orchard world
- [x] Robot spawn and teleoperation — Husky-style skid-steer, `diff_drive_controller`, keyboard teleop via `twist_stamper` (see [[Locomotion System]] decision)
- [x] Sensor plugins — front/down camera, 2D LiDAR, IMU bridged to ROS2 via `ros_gz_bridge`
- [ ] Navigation test launch files — not started (Phase 5)
- [ ] Data logging plan — not started

### Evidence needed
- TODO: Add official ROS 2 and Gazebo documentation links.
- TODO: Add literature notes for simulated agricultural robotics environments.
- TODO: Add examples of ROS 2 mobile robot simulation pipelines.

## 5. SLAM & Navigation

### Goal
Enable supervised autonomous navigation through orchard rows and around obstacles while supporting targeted collection behavior.

### Navigation questions
- Is full SLAM needed, or is row-following plus local obstacle avoidance sufficient?
- ~~How reliable is LiDAR or visual SLAM under orchard shadows, vegetation, and repeated tree structures?~~ First real evidence 2026-07-01: `slam_toolbox` on a *perfectly regular* 3x3 tree grid produced a phantom near-robot obstacle after extended driving, likely perceptual aliasing from the repeating geometry. Switched to an irregular tree layout 2026-07-02 and the specific signature didn't recur.
- How should the operator supervise, override, and recover the robot?
- What navigation behavior is needed for scanning, approaching, collecting, and returning?

### Outputs
- [x] Navigation stack configuration notes — `ROS2_WS/src/cashew_robot_navigation` (slam_toolbox + trimmed Nav2 with `RegulatedPurePursuitController` + `SmacPlanner2D`), see [[SLAM and Navigation]] for the full three-round history (controller swap, reliability hardening, multi-trial batch testing). Quantified baseline: 3/6 (50%) success rate on obstacle-clear goals via the new `multi_goal_test.py` harness, no more cascading-to-zero failures.
- [ ] SLAM method comparison — only slam_toolbox tried so far
- [ ] Orchard route planning strategy
- [ ] Human override and safety behavior
- [~] Failure recovery list — Nav2's built-in recoveries (spin/backup/wait) trigger correctly now, but found a real bug: they can drive the robot into near-permanent wedging against a real obstacle rather than away from it. Not yet fixed — see [[SLAM and Navigation]] "Multi-Trial Test Harness" section.

### Evidence needed
- TODO: Add sources on outdoor SLAM for agricultural environments.
- TODO: Add ROS 2 Nav2 documentation notes.
- TODO: Add sources on supervised autonomy or human-in-the-loop mobile robots.

## 6. Control & Stability

### Goal
Design controllers that produce stable motion on uneven terrain while carrying a changing payload.

### Control questions
- Which controller is appropriate for the base: PID, pure pursuit, model predictive control, or another method?
- How should slip, slope, turning radius, and payload shift be handled?
- What safety limits should constrain velocity, acceleration, and slope traversal?
- How should collection actions synchronize with navigation?

### Outputs
- [ ] Baseline controller
- [ ] Controller tuning plan
- [ ] Stability criteria
- [ ] Safety envelope
- [ ] Simulation tests for slope, obstacle avoidance, and payload changes

### Evidence needed
- TODO: Add sources on control of mobile robots in rough terrain.
- TODO: Add sources on stability analysis for agricultural or service robots.

## 7. Testing & Evaluation

### Goal
Measure whether the robot meets navigation, collection, separation, and supervised-autonomy requirements.

### Evaluation dimensions
- Navigation success rate
- Path tracking error
- Obstacle avoidance success
- Collection success rate
- Separation accuracy or purity
- Fruit/nut damage rate
- Time per area or time per collected mass
- Energy consumption
- Operator intervention frequency
- Safety incidents or near-misses

### Outputs
- [ ] Simulation test plan
- [ ] Field test protocol
- [ ] Evaluation metrics table
- [ ] Dataset/logging format
- [ ] Results table template

### Evidence needed
- TODO: Add sources on evaluation metrics for agricultural mobile robots.
- TODO: Add sources on field testing protocols for autonomous mobile robots.
- TODO: Add local orchard constraints and assumptions from field observation.

## Linked Working Notes
- [[MOC - Autonomous Mobile Robot]]
- [[Literature Review Matrix]]
- [[Research Questions and Gaps]]
- [[ROS 2 simulation workflow]]
- [[SLAM and navigation stack]]
- [[Control and stability]]
