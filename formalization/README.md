# Lean verification

Lean checks the explicit natural-number weights, the factorial bound throughout each square block, and at most one visit per block given the strict coefficient inequality for two visits. Cauchy estimates, root growth and the upper Banach density argument remain in the paper.

The checked declaration is `DerivativeVisits.unique_visit`. [Source](Visits.lean) · [Pinned CI](../.github/workflows/lean.yml)

```sh
lean -DwarningAsError=true formalization/Visits.lean
```

CI compares the compiler output with the committed axiom report.
