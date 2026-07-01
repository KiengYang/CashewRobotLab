---
tags: [risk, decisions]
---

# Risks and Mitigations

## Technical Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Perception fails to discriminate nuts from similar-colored debris | Medium | High | Collect diverse dataset early; consider multispectral sensing fallback |
| GPS unreliable under orchard canopy | High | Medium | Rely on SLAM/visual odometry as primary; GPS as supplement |
| Pickup mechanism damages nuts | Medium | Medium | Iterative bench testing before field trials |
| Field trial access limited (orchard availability, weather) | Medium | High | Schedule trials early, have simulation fallback for continued progress |
| Embedded compute insufficient for real-time inference | Low | High | Benchmark candidate hardware early against perception model |

## Schedule Risks
| Risk | Mitigation |
|---|---|
| CAD/mechanism iteration takes longer than planned | Buffer time in milestone schedule; parallelize software work in simulation |
| Thesis writing squeezed at end | Draft chapters incrementally alongside experiments |

## Decision Log
Use this section (or individual notes in [[13-Decisions]]) to record significant design/scope decisions with date, rationale, and alternatives considered.

### Template for a decision entry
```
## [Decision Title] — YYYY-MM-DD
**Decision:**
**Rationale:**
**Alternatives Considered:**
**Consequences:**
```
