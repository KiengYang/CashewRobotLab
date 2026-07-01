---
tags: [dashboard]
---

# Thesis Dashboard

## Master Page
[[Thesis Master Page]]

## Core Topic Notes
- [[Research Questions]]
- [[System Architecture]]
- [[CAD Design]]
- [[Perception System]]
- [[Navigation System]]
- [[Pickup Mechanism]]
- [[Separation Mechanism]]
- [[Embedded System]]
- [[Supervised Autonomy]]
- [[Risks and Mitigations]]

## Chapter Notes
```dataview
LIST
FROM "01-Thesis" OR "16-Archive"
WHERE contains(tags, "thesis-writing")
```

## Recent Decisions
```dataview
TABLE file.mtime as "Date"
FROM "13-Decisions"
SORT file.mtime DESC
LIMIT 10
```

## Milestone Status
See table in [[Thesis Master Page]].
