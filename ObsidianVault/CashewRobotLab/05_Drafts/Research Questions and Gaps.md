---
type: draft
status: seedling
tags: [research-questions, research-gaps, robotics, agriculture, cashew]
created: 2026-06-23
---

# Research Questions and Gaps

Project: [[Project - Cashew Mobile Robot]]

This draft collects possible research questions and gaps for a supervised autonomous mobile robot for fallen cashew nut collection and separation in unstructured orchards. Claims here are provisional until supported by verified sources in [[Literature Review Matrix]].

## Central Research Problem
Fallen cashew collection in unstructured orchards may require a robot that combines rough-terrain mobility, perception, collection, separation, navigation, and human supervision. The open research challenge is how to design and evaluate this system as an integrated mobile robot rather than as isolated mechanical, perception, or control modules.

TODO: Verify this problem framing with sources on cashew harvesting, agricultural mobile robots, and orchard automation.

## Main Research Question
How can a supervised autonomous mobile robot be designed, modeled, simulated, and evaluated for fallen cashew nut collection and separation in unstructured orchard environments?

## Sub-Questions by Roadmap

### 1. Mechanics & Hardware
- What mobile base design is most suitable for unstructured orchard terrain during fallen cashew collection?
- How should the collection mechanism reduce soil, leaf, and debris intake while recovering fallen cashews?
- How can the separation mechanism distinguish useful cashew material from leaves, soil, stones, or damaged fruit?
- What mechanical trade-offs exist between cost, mobility, collection efficiency, and maintainability?

Potential gap:
- TODO: Verify whether existing agricultural collection robots focus less on fallen cashew nuts specifically than on other fruit, nuts, or row crops.

### 2. 3D CAD / URDF
- How can a CAD model be simplified into a URDF/Xacro model while preserving the geometry, mass, inertia, and sensor placement needed for useful simulation?
- Which robot components require detailed collision geometry for navigation and collection simulation?
- What level of mechanical detail is enough for early ROS 2 and Gazebo tests?

Potential gap:
- TODO: Find sources that discuss the gap between CAD-level design and simulation-ready URDF models for agricultural robots.

### 3. Math Model / State-Space
- What state variables are needed to model the robot's motion, stability, and payload changes during collection?
- How should the model represent wheel slip, rough terrain, slope, and changing center of mass?
- Can a simplified state-space model support controller design before full field testing?

Potential gap:
- TODO: Verify whether common mobile robot models are insufficient for uneven orchard terrain and changing payload conditions.

### 4. ROS 2 / Simulation
- How can ROS 2 and Gazebo be used to evaluate navigation, perception, and collection behavior before building the full robot?
- What simulated orchard features are necessary: terrain roughness, trees, lighting, fallen cashews, obstacles, and debris?
- How should simulation logs connect to field evaluation metrics?

Potential gap:
- TODO: Identify whether existing agricultural robot simulations include realistic fallen crop collection and separation tasks.

### 5. SLAM & Navigation
- Which navigation strategy is appropriate for supervised operation in orchard rows: SLAM, waypoint navigation, row-following, local obstacle avoidance, or a hybrid approach?
- How can the robot recover when localization fails under vegetation, repeated tree patterns, shadows, or sensor occlusion?
- What operator supervision interface is needed for safe intervention?

Potential gap:
- TODO: Verify limitations of existing SLAM/navigation approaches in orchards and GPS-limited environments.

### 6. Control & Stability
- Which control approach gives stable motion on uneven terrain while keeping the collection mechanism aligned with target cashews?
- How should speed, acceleration, slope, and turning limits be constrained for safety?
- How does changing payload affect stability, traction, and path tracking?

Potential gap:
- TODO: Find sources on stability and control of small agricultural robots under variable payload and rough-terrain conditions.

### 7. Testing & Evaluation
- What metrics best evaluate a cashew collection robot: collection rate, separation quality, navigation success, intervention frequency, energy use, safety, or cost?
- How should simulation tests be validated against field tests?
- What benchmark scenarios should be used for unstructured orchards?

Potential gap:
- TODO: Verify whether standard evaluation metrics exist for integrated collection-and-separation agricultural robots.

## Candidate Contributions
- A roadmap-driven design framework for a supervised autonomous cashew collection robot.
- A CAD-to-URDF-to-ROS 2 simulation workflow for early testing.
- A state-space model connecting locomotion, payload, and stability.
- A field evaluation protocol for collection, separation, navigation, and operator intervention.
- A gap-focused literature review connecting agricultural robotics, mobile robot control, and cashew post-harvest handling.

TODO: Each candidate contribution must be checked against prior work before being stated as novel.

## Notes to Support Later Writing
- Use [[Literature Review Matrix]] to avoid unsupported claims.
- Convert strong claims into TODOs until sources are verified.
- Separate author claims from personal interpretation in each literature note.
- Link mature ideas into permanent notes such as [[Supervised autonomy]], [[Orchard terrain requirements]], and [[Cashew nut separation mechanism]].
