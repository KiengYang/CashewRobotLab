---
tags: [dashboard]
---

# Tasks Dashboard

## All Open Tasks
```dataview
TASK
FROM ""
WHERE !completed
```

## Overdue / Due Soon
Add `due::` fields (e.g. `due:: 2026-07-15`) to task lines to enable filtering with Dataview task queries as the vault grows.

## Action Items from Meetings
```dataview
TABLE file.mtime as "Date"
FROM "11-Meetings"
SORT file.mtime DESC
LIMIT 10
```

## Weekly Progress Reports
```dataview
LIST
FROM ""
WHERE contains(tags, "progress-report") AND file.name != "Weekly Progress Report Template"
SORT file.mtime DESC
```
