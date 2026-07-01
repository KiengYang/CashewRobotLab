---
tags: [dashboard]
---

# Experiment Dashboard

## Plans
[[Experiment Plans]]

## All Experiment Logs
```dataview
TABLE file.mtime as "Last Updated"
FROM "05-Experiments"
WHERE file.name != "Experiment Plans"
SORT file.mtime DESC
```

## Failure Analyses
```dataview
TABLE severity as "Severity", file.mtime as "Date"
FROM ""
WHERE contains(tags, "failure-analysis") AND file.name != "Failure Analysis Template"
SORT file.mtime DESC
```

## Hardware Test Reports
```dataview
TABLE file.mtime as "Date"
FROM ""
WHERE contains(tags, "hardware-test") AND file.name != "Hardware Test Report Template"
SORT file.mtime DESC
```

## New Experiment
Duplicate [[Experiment Log Template]] into `05-Experiments/`, or run `Scripts/create_experiment.sh <name>`.
