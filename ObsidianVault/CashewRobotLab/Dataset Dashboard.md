---
tags: [dashboard]
---

# Dataset Dashboard

## All Dataset Notes
```dataview
TABLE file.mtime as "Last Updated"
FROM "06-Datasets"
WHERE file.name != "Dataset Collection Template"
SORT file.mtime DESC
```

## Dataset Storage
Physical dataset files live under `Datasets/` at the project root (outside the vault), organized by dataset name and version. See `Datasets/README.md`.

## New Dataset Session
Duplicate [[Dataset Collection Template]] into `06-Datasets/`, or run `Scripts/create_dataset_session.sh <name>`.
