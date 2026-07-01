---
type: permanent
status: seedling
tags: [cashew, separation, agricultural-robotics, robot-system, graph-view]
created: 2026-07-01
source_notes:
---

# Cashew Nut Separation Mechanism

Cashew nut separation is the task of removing soil, leaves, stones, and other debris from collected material so that the output is predominantly cashew apples/nuts.

## In This Project
The separation system operates downstream of [[Fallen Cashew Nut Collection]], either inline (during intake) or as a batch process after a collection run. It must handle debris that overlaps in size/density with the target nuts.

## Candidate Approaches
- Vibratory/sieve separation by size
- Air/density-based separation (winnowing)
- Vision-guided secondary sorting (reject non-nut items via perception)
- Weight or density sensing at intake

## System Links
- Input: collected material from the collection/pickup mechanism
- Output: sorted nuts (payload bin) vs. rejected debris
- Evaluation: separation purity, nut loss rate, throughput

## Connected Notes
- [[MOC - Robot System]]
- [[Fallen Cashew Nut Collection]]
- [[Autonomous Mobile Robot]]

## Open Questions
- TODO: Find sources on debris separation for tree-nut/fruit harvesting robots.
- TODO: Decide inline vs. batch separation tradeoff for this platform.
- TODO: Define separation purity target metric.
