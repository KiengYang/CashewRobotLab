---
tags: [dashboard]
---

# Publication Dashboard

## Plans
[[Publication Plans]]

## All Publication Notes
```dataview
TABLE status as "Status", target_venue as "Venue"
FROM "10-Publications"
WHERE file.name != "Publication Plans"
```

## Literature Review Notes
```dataview
TABLE file.mtime as "Last Updated"
FROM "04-Papers"
WHERE file.name != "Literature Review Template"
SORT file.mtime DESC
```

## New Publication
Duplicate [[Publication Notes Template]] into `10-Publications/`, or run `Scripts/create_paper.sh <name>`.
