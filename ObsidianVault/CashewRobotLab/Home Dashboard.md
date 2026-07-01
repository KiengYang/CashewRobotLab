---
tags: [dashboard]
---

# Home Dashboard

Welcome to the CashewRobotLab research vault.

> Dashboards here use [Dataview](https://github.com/blacksmithgu/obsidian-dataview) queries. Install the Dataview community plugin for live tables; otherwise use the manual links below.

## Quick Links
- [[Thesis Master Page]]
- [[Thesis Dashboard]]
- [[Experiment Dashboard]]
- [[Dataset Dashboard]]
- [[Publication Dashboard]]
- [[Tasks Dashboard]]

## Vault Map
| Folder | Purpose |
|---|---|
| [[00-Inbox]] | Unsorted capture, quick notes |
| 01-Thesis | Thesis master page, research questions |
| 02-Projects | Sub-project tracking |
| 03-Knowledge | General reference / concept notes |
| 04-Papers | Literature review notes |
| 05-Experiments | Experiment logs and plans |
| 06-Datasets | Dataset collection notes |
| 07-Hardware | CAD, mechanical design notes |
| 08-Software | Architecture, perception, navigation, mechanisms, autonomy |
| 09-Simulation | Gazebo/PyBullet scenario notes |
| 10-Publications | Publication plans and drafts |
| 11-Meetings | Meeting notes |
| 12-Daily Notes | Daily log |
| 13-Decisions | Decision log, risks |
| 14-Lab Notebook | Freeform lab notebook entries |
| 15-Templates | Note templates |
| 16-Archive | Deprecated/superseded notes |

## Recent Notes
```dataview
TABLE file.mtime as "Modified"
FROM ""
SORT file.mtime DESC
LIMIT 10
```

## Open Tasks Across Vault
```dataview
TASK
FROM ""
WHERE !completed
LIMIT 20
```
