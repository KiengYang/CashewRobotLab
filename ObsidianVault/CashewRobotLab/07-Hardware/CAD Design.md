---
tags: [hardware, cad]
---

# CAD Design

## Current State
3D CAD model already exists (see [[CAD]] folder in project root: `Research/CashewRobotLab/CAD/`).

## Contents to Track
- CAD source files (native format, e.g. SolidWorks/Fusion360/FreeCAD) — store in `CAD/source/`
- Exported STEP/STL for fabrication and simulation — store in `CAD/exports/`
- Bill of Materials (BOM)
- Drawings / manufacturing notes

## Subsystems
- Chassis & drivetrain
- Suspension / terrain adaptation (if unstructured terrain requires it)
- Pickup mechanism housing — see [[Pickup Mechanism]]
- Separation mechanism housing — see [[Separation Mechanism]]
- Sensor mounts (camera, LiDAR, IMU, GPS)
- Electronics enclosure — see [[Embedded System]]

## Versioning
- Use descriptive filenames with version suffix or Git LFS for large binary CAD files
- Log major design revisions in [[13-Decisions]]

## Open Items
- [ ] Confirm ground clearance sufficient for orchard debris/terrain
- [ ] Validate pickup mechanism reach vs. chassis height
- [ ] Weight distribution / center of mass check for slope stability
