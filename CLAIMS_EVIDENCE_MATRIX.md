# Claims and evidence

| Claim | Evidence |
|---|---|
| Positive integer weights satisfy the root limit and exclude a second visit in each square block | [Core analytic proof](proof/PROBLEM_AND_PROOF.md) |
| Upper Banach density is zero for both weight constructions | [Density and ratio supplement](proof/SUPPLEMENT.md) |
| The ratio hypotheses on differentiation imply frequent hypercyclicity | [Published criterion and polynomial estimates](proof/SUPPLEMENT.md) |
| Finite block examples match the formulas | [Replay source](verification/src/replay.py) and [output](verification/logs/replay.txt) |
| Comparison with the original source and adjacent results | [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md) |

## Lean verification

Lean checks the explicit natural-number weights, the factorial bound throughout each square block, and at most one visit per block given the strict coefficient inequality for two visits. Cauchy estimates, root growth and the upper Banach density argument remain in the paper. [Source and replay](formalization/README.md)
