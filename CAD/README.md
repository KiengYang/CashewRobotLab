# CAD

CAD source files, exports, and manufacturing documentation for the robot.

## Suggested Layout

```
CAD/
├── source/     # Native CAD files (SolidWorks/Fusion360/FreeCAD/etc.)
├── exports/    # STEP/STL/DXF exports for fabrication and simulation
├── drawings/   # 2D manufacturing drawings
└── BOM.md      # Bill of materials
```

## Conventions

- `source/*.step`, `*.stp`, `*.sldprt`, `*.sldasm`, `*.f3d` are tracked via Git LFS (see repo-root `.gitattributes`).
- Current source: `source/robot-cashew.step`.
- Log major design revisions in the relevant Phase note under `ObsidianVault/CashewRobotLab/03_Projects/Cashew_Mobile_Robot/Phase_2_3D_CAD_and_URDF/`.
- Exported STL meshes used in Gazebo/PyBullet simulation should be referenced (not duplicated) from `../Simulations/`.
