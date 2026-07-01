---
tags: [software, perception, computer-vision]
---

# Perception System

## Goal
Detect and localize fallen cashew nuts amid debris (leaves, twigs, soil) in unstructured orchard imagery, robust to variable lighting and occlusion.

## Candidate Approaches
- Object detection (YOLO family, RT-DETR) fine-tuned on orchard-collected data
- Instance/semantic segmentation for nut vs. debris pixel classification
- Classical CV (color/shape filtering) as a lightweight fallback or pre-filter

## Sensors
- RGB camera (primary)
- Depth camera / stereo (for localization + pickup targeting)
- Possibly multispectral/NIR if visual discrimination proves insufficient

## Data Pipeline
1. Raw capture → [[06-Datasets]]
2. Annotation (bounding box / segmentation mask)
3. Train/val/test split, versioned — see [[Dataset Collection Template]]
4. Model training & evaluation
5. Deployment to embedded inference (see [[Embedded System]])

## Evaluation Metrics
- Precision / Recall / F1 on nut detection
- mAP (if using standard detection benchmarks)
- Inference latency on target embedded hardware

## Open Questions
- Real orchard lighting variability handling (shadows, overexposure)
- Distinguishing nuts from similarly colored debris/stones
- On-device vs. edge-server inference tradeoffs

## Related
- [[Navigation System]] (perception feeds localization/obstacle data)
- [[Pickup Mechanism]] (perception feeds pickup targeting)
