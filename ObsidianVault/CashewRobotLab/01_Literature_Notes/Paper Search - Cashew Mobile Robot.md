---
type: literature-search
status: source-leads
tags: [literature-search, robotics, agriculture, cashew, autonomous-mobile-robot, orchard-navigation, perception]
project: [[Project - Cashew Mobile Robot]]
created: 2026-06-23
search_date: 2026-06-23
---

# Paper Search - Cashew Mobile Robot

Research topic: Supervised Autonomous Mobile Robot for Fallen Cashew Nut Collection and Separation in Unstructured Orchards.

Search focus: agricultural autonomous mobile robots, unstructured orchard navigation, fruit/nut collection robots, ROS/Gazebo or simulation, mecanum/skid-steer/crawler/mobile platforms, and RGB-D/LiDAR/YOLO perception.

Citation caution: These are source leads, not full literature notes. Do not cite them in a manuscript until each source is converted into a full note using [[paper-summary-agent]] and checked with [[citation-checker-agent]].

## 1. An autonomous navigation method for orchard mobile robots based on octree 3D point cloud optimization

- **Authors:** Hailong Li, Kai Huang, Yuanhao Sun, Xiaohui Lei, Quanchun Yuan, Jinqi Zhang, Xiaolan Lv
- **Year:** 2025
- **DOI or URL:** https://doi.org/10.3389/fpls.2024.1510683
- **Robot type:** Orchard mobile robot platform
- **Sensors:** 3D LiDAR, RTK-GNSS
- **Method:** Octree-based 3D point-cloud optimization, improved RRT* path planning, pure-pursuit path tracking.
- **Limitation:** The authors report orchard-specific results; transfer to cashew orchards with leaf litter, fallen fruit/nuts, and different tree spacing still needs testing.
- **Relevance to my project:** Strong source for [[Research Roadmap#5. SLAM & Navigation]] and [[Research Roadmap#7. Testing & Evaluation]] because it addresses 3D LiDAR navigation in complex orchard environments.

## 2. Research on orchard navigation method based on fusion of 3D SLAM and point cloud positioning

- **Authors:** Ye Xia, Xiaohui Lei, Jian Pan, Luwei Chen, Zhen Zhang, Xiaolan Lyu
- **Year:** 2023
- **DOI or URL:** https://doi.org/10.3389/fpls.2023.1207742
- **Robot type:** Orchard mobile robot / autonomous orchard vehicle
- **Sensors:** 3D LiDAR, RTK, point-cloud map; TODO: verify complete onboard sensor list from full text.
- **Method:** 3D LiDAR SLAM, point-cloud filtering, NDT point-cloud matching, RTK fusion, manually planned vector map, path tracking.
- **Limitation:** Designed for trellis orchard navigation; manual vector-map planning may limit autonomy in less structured cashew orchards.
- **Relevance to my project:** Useful for orchard localization under canopy conditions and for comparing SLAM/map-based navigation approaches.

## 3. Improving path planning for mobile robots in complex orchard environments: the continuous bidirectional Quick-RRT* algorithm

- **Authors:** Lu Ye, Jun Li, Peng Li
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.3389/fpls.2024.1337638
- **Robot type:** Orchard mobile robot, path-planning study
- **Sensors:** TODO: verify whether hardware sensors were used or whether this is primarily algorithmic/simulation.
- **Method:** Continuous bidirectional Quick-RRT* path-planning algorithm for complex orchard environments.
- **Limitation:** The paper targets path-planning efficiency; full integration with perception, collection, and supervised autonomy needs separate evidence.
- **Relevance to my project:** Useful for [[Research Roadmap#5. SLAM & Navigation]] when designing obstacle-aware paths between orchard rows and collection points.

## 4. Research on autonomous navigation system of greenhouse electric crawler tractor based on LiDAR

- **Authors:** Huiping Guo, Yi Li, Hao Wang, Tingwei Wang, Linrui Rong, Haoyu Wang, Zihao Wang, Chensi Wang, Jiao Zhang, Yaobin Huo, Shaomeng Guo
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.3389/fpls.2024.1377269
- **Robot type:** Electric crawler tractor / agricultural mobile platform
- **Sensors:** LiDAR, IMU, wheel-speed sensor
- **Method:** ROS-based navigation software, Gmapping, AMCL, EKF sensor fusion, A* global planning, DWA local planning.
- **Limitation:** Greenhouse environment is more constrained than an open cashew orchard; crawler platform may not match the final robot base.
- **Relevance to my project:** Good reference for crawler/skid-style agricultural mobility, ROS navigation architecture, and LiDAR-based autonomous navigation.

## 5. LIDAR-based autonomous navigation method for an agricultural mobile robot in strawberry greenhouse: AgriEco Robot

- **Authors:** Abdelkrim Abanay, Lhoussaine Masmoudi, Mohamed El Ansari, Javier Gonzalez-Jimenez, Francisco-Angel Moreno
- **Year:** 2022
- **DOI or URL:** https://doi.org/10.3934/electreng.2022019
- **Robot type:** Four-wheel-drive agricultural mobile robot
- **Sensors:** 2D LiDAR; embedded perception sensors
- **Method:** 2D point-cloud processing to estimate heading and lateral offset between crop rows; motion controller for row guidance and automatic row switching.
- **Limitation:** Tested in strawberry greenhouse rows; outdoor orchard terrain, fallen cashew targets, and debris are not directly covered.
- **Relevance to my project:** Useful baseline for low-cost LiDAR row navigation and supervised agricultural robot operation.

## 6. Autonomous navigation method based on RGB-D camera for a crop phenotyping robot

- **Authors:** Meng Yang, Chenglong Huang, Zhengda Li, Yang Shao, Jinzhan Yuan, Wanneng Yang, Peng Song
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.1002/rob.22379
- **Robot type:** Crop phenotyping mobile robot
- **Sensors:** RGB-D camera
- **Method:** PP-LiteSeg semantic segmentation, RGB-D feature point extraction, angle/lateral deviation calculation, fuzzy control, end-of-row recognition and row transition.
- **Limitation:** Focuses on crop-row navigation for phenotyping; not on fruit/nut collection or separation.
- **Relevance to my project:** Strong source for RGB-D navigation perception and row-following logic that could be adapted for orchard scanning and collection routes.

## 7. Oil Palm Loose Fruit Detection Using YOLOv4 for an Autonomous Mobile Robot Collector

- **Authors:** Ahmed Fareed Japar, Hafiz Rashidi Ramli, Nor Mohd Haziq Norsahperi, Wan Zuha Wan Hasan
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.1109/ACCESS.2024.3446890
- **Robot type:** Autonomous mobile robot collector, perception component
- **Sensors:** RGB camera / image data; TODO: verify exact camera and robot hardware from full text.
- **Method:** YOLOv4-based loose oil-palm fruit detection for a mobile robot collector.
- **Limitation:** Focuses on oil-palm loose fruit detection; physical collection, cashew-specific appearance, and mixed orchard debris require separate validation.
- **Relevance to my project:** Highly relevant perception analogue for detecting fallen agricultural produce on the ground before collection.

## 8. A small autonomous field robot for strawberry harvesting

- **Authors:** Luis Tituaña, Akram Gholami, Zixuan He, Yunjun Xu, Manoj Karkee, Reza Ehsani
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.1016/j.atech.2024.100454
- **Robot type:** Small autonomous field harvesting robot
- **Sensors:** TODO: verify exact sensors from full text; source metadata indicates YOLOv4 and manipulator-related harvesting.
- **Method:** Autonomous field robot for strawberry harvesting; TODO: summarize exact navigation, detection, and manipulation pipeline from full paper.
- **Limitation:** Strawberry harvesting differs from fallen cashew collection and separation; relevance is mainly system integration and small field-robot design.
- **Relevance to my project:** Useful for integrated field-robot architecture, harvesting workflow, and low-scale autonomous agricultural robot design.

## 9. Modular autonomous strawberry picking robotic system

- **Authors:** Soran Parsa, Bappaditya Debnath, Muhammad Arshad Khan, Amir Ghalamzan E.
- **Year:** 2024 publication details; DOI page first appeared online in 2023. TODO: verify preferred citation year from publisher export.
- **DOI or URL:** https://doi.org/10.1002/rob.22229
- **Robot type:** Modular autonomous strawberry picking robot
- **Sensors:** TODO: verify exact sensors from full text.
- **Method:** Modular robotic system for autonomous strawberry picking with field testing.
- **Limitation:** Picking fruit from plants is mechanically different from collecting fallen cashews; use mainly for autonomy architecture, modularity, and evaluation design.
- **Relevance to my project:** Good source for modular agricultural robot system design and field evaluation concepts.

## 10. Embedding a Real-Time Strawberry Detection Model into a Pesticide-Spraying Mobile Robot for Greenhouse Operation

- **Authors:** Khalid El Amraoui, Mohamed El Ansari, Mouataz Lghoul, Mustapha El Alaoui, Abdelkrim Abanay, Bouazza Jabri, Lhoussaine Masmoudi, Jose Valente de Oliveira
- **Year:** 2024
- **DOI or URL:** https://doi.org/10.3390/app14167195
- **Robot type:** Small pesticide-spraying mobile robot
- **Sensors:** Camera/image input; TODO: verify exact camera and embedded GPU hardware from full text.
- **Method:** Embedded YOLO-based real-time strawberry/plant detection with ONNX acceleration on a mobile robot.
- **Limitation:** Greenhouse spraying task, not collection or separation; detection target and environment differ from fallen cashew orchard conditions.
- **Relevance to my project:** Useful for edge deployment of real-time YOLO perception on a small agricultural mobile robot.

## Additional Relevant Review Sources

These are not counted in the 10-paper list above, but they are useful background sources for later synthesis:

- Yépez-Ponce et al. (2023), `Mobile robotics in smart farming: current trends and applications`, https://doi.org/10.3389/frai.2023.1213330
- Liu et al. (2024), `Research progress and prospect of key technologies of fruit target recognition for robotic fruit picking`, https://doi.org/10.3389/fpls.2024.1423338
- Tan et al. (2025), `A Review of Research on Fruit and Vegetable Picking Robots Based on Deep Learning`, https://doi.org/10.3390/s25123677

## Next Steps

- [ ] Convert each source into a full literature note in `01_Literature_Notes/`.
- [ ] Use [[citation-checker-agent]] to verify author order, publication year, DOI, and venue.
- [ ] Add verified rows to [[Literature Review Matrix]].
- [ ] Search specifically for cashew harvesting, cashew apple/nut separation, and smallholder orchard mechanization sources.
- [ ] Search specifically for ROS 2 / Gazebo agricultural mobile robot simulation papers; current search found more ROS/Gazebo tutorials and general simulation sources than strong cashew-relevant papers.
