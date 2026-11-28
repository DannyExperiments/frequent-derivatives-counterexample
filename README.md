# A Growth-Condition Counterexample for Frequent Hypercyclicity of Weighted Derivatives

[![Lean · one return per square block](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/lean.yml)
[![Repository verification](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/verify.yml)
[![Replay verification](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/frequent-derivatives-counterexample/actions/workflows/pdf.yml)
[![DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24624850)

We construct positive integer weights with nth roots tending to 1. For every entire function, the weighted derivatives visit a fixed neighborhood of the constant 1 at most once per square-indexed block. The visits have zero upper Banach density.

This gives a negative answer to Q2337 and to the preceding question in §4 of Bernal-González, Calderón-Moreno and Prado-Bassas when `Φ(z)=z`. [Original questions](https://idus.us.es/server/api/core/bitstreams/f51c5313-0047-476f-b03d-cd194b007f20/content#page=10)

[Manuscript PDF](paper/manuscript.pdf) · [Core proof](proof/PROBLEM_AND_PROOF.md) · [Density and ratio supplement](proof/SUPPLEMENT.md) · [Offline explorer download](https://raw.githubusercontent.com/DannyExperiments/frequent-derivatives-counterexample/v1.0.0/visualization/construction-explorer.zip)

![A rotating view of blocks of derivative weights. Times five and seven are linked in the middle block. Their weight ratio is 36 and a joint visit would require it to be below 2 factorial.](visualization/construction.gif)

For example, time 7 reads the constant coefficient, and time 5 reads the quadratic coefficient. Both depend on the same value of the seventh derivative at zero. The fixed open neighborhood would require the ratio of the two weights to be strictly below 2!, while the construction gives 36.

The paper also gives a factorial-weight counterexample and proves a sufficient ratio condition on a positive-density subsequence for differentiation. Commands and their scope are recorded in [Reproducibility](REPRODUCIBILITY.md). [Scope and limitations](CLAIM_SCOPE_AND_LIMITATIONS.md) · [AI disclosure](AI_DISCLOSURE.md)

## Lean verification

Lean checks the explicit natural-number weights, the factorial bound throughout each square block, and at most one visit per block given the strict coefficient inequality for two visits. Cauchy estimates, root growth and the upper Banach density argument remain in the paper. [Source and replay](formalization/README.md)
