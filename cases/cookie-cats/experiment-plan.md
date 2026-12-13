# Experiment plan: moving the Cookie Cats gate from level 30 to level 40

*This is the plan as it should have been written before launch. The data is a public experiment from the mobile game Cookie Cats (Tactile Entertainment, published through DataCamp), so the plan was written with the dataset already public. The metrics and decision rule follow standard practice for a gating change rather than the results.*

| | |
| --- | --- |
| Context | In Cookie Cats, players hit a "gate" and must wait or pay to continue. The gate sits at level 30. |
| Hypothesis | Moving the gate to level 40 lets players get more invested first, so more of them come back. |
| Unit | Player, randomised 50/50 at install |
| Control | `gate_30` |
| Treatment | `gate_40` |

## Metrics

| Role | Metric | Why |
| --- | --- | --- |
| Primary | Day-7 retention | The gate's purpose is long-term engagement; day 1 is mostly before players reach level 30 |
| Secondary | Day-1 retention | Early warning |
| Guardrail | Game rounds in first 14 days (median) | Engagement should not fall |
| Health check | Sample ratio (expected 50/50) | A broken split invalidates everything else |

## Size

Day-7 baseline about 19%. To detect a 1-point change at α = 0.05 and power 0.8 needs about 23,700 players per arm. The test collected about 45,000 per arm, so it can detect changes down to roughly 0.7 points.

## Decision rule

Ship `gate_40` only if day-7 retention is not worse (95% interval above -0.5 points) and the split is healthy. Otherwise keep the gate at level 30.
