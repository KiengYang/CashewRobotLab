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

- Large binary CAD files should use Git LFS (`git lfs track "*.step" "*.stl" "*.sldprt" ...`).
- Log major design revisions in `ObsidianVault/CashewRobotLab/13-Decisions/`, linked from `07-Hardware/CAD Design.md`.
- Exported STL meshes used in Gazebo/PyBullet simulation should be referenced (not duplicated) from `../Simulations/`.
