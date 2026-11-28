# Q2337 independent mathematical audit

**Confidence: high. Verdict: mathematical pass of the packet and supplement.** The argument uses exact Taylor coefficients for every entire function and needs no numerical hypothesis.

## Checked diagram

```text
time n:  Tₙf−1   ── coefficient [z^d] ──► cₙ f^(m)(0)/d!  magnitude < 1/2
                                              ▲
                                              │ multiply by cₙ/(cₘ d!)
time m:  Tₘf     ── constant [z^0] ─────► cₘ f^(m)(0)       magnitude > 1/2

Inside Bₖ = [k²,(k+1)²−1], m=n+d and cₙ/cₘ=(2k+2)^d ≥ d!.
```

The diagram identifies the same derivative value f^(m)(0) in two different functions. Subtracting 1 at time n changes only the coefficient of degree zero. The requirement d≥1 is essential. Cauchy's estimate at radius 1 and the strict neighborhood give the claimed inequalities. The coefficient identity holds by the chain of derivatives for every f∈H(C), so complex signs and coefficients supply no cancellation.

## Counterexamples and density

Each block Bₖ has 2k+1 times, hence the maximal same-block gap is 2k. For 1≤d≤2k every factor in d! is below 2k+2, so two visits in one block are incompatible. For positive N there are precisely floor(√N) blocks started by N. The logarithm of cₙ lies between zero and 2k log(2k+2); dividing by n≥k² gives the root limit. All cₙ≥1, and the original threshold diverges. The example is also ordinarily hypercyclic by the theorem cited in the source.

Uniformly over an interval I of N consecutive positive integers, the number of complete blocks of length at least L in I is at most N/L. At most two longer blocks can intersect I incompletely and only finitely many shorter blocks exist globally. Dividing by N and taking a supremum over the start, then the limsup in N, gives a bound 1/L and hence zero upper Banach density. The argument includes intervals contained wholly in a single block.

For cₙ=(n!)^(−1/2), n!≤nⁿ gives n cₙ^(1/n) ≥ √n. For each fixed d≥1 the ratio sqrt((n+1)…(n+d)) diverges, eventually excluding gap d. For any K a common threshold excludes all gaps 1,…,K on the late tail, and the first finitely many times contribute a uniform O(1) to every interval count. Thus the upper Banach density is at most 1/K for each K. A factorial lower bound from the largest floor(n/2) factors gives root limit zero. Adjacent ratios are 1/√(n+1), bounded above and tending to zero.

## Positive supplement

Theorem 2.1 of the cited version of record applies to the sequence reindexed by j along E of positive lower density. For Jf(z)=∫₀ᶻ f(t)dt, the formula Jᵈzˡ = (l!/(l+d)!)z^(l+d) gives the required estimate since l!/(l+d)!≤1/d!. In the finite backward sum S₀=0 and each term vanishes once the index gap exceeds deg P, because the derivative excess is at least the index gap. In the forward sum, d=n_(k+h)−n_k≥h, all d are distinct, and each term is bounded by the corresponding (AR)^d/d! coefficient times a fixed polynomial seminorm. This proves unconditional uniform convergence on each disk, including arbitrary finite subsets of each tail. The i=1 ratio bound gives |c_(n_j)|^(−1)≤A^(n_j−n_1)/|c_(n_1)| and the same exponential-series estimate proves unconditional summability of the preimages. T_jS_jP=P by exact differentiation. If the visit density along subsequence indices has lower bound δ>0 and E has lower density η>0, evaluating the count at J(N)=|E∩[1,N]| gives a whole-sequence lower density at least δη.

A positive eventual lower bound for adjacent ratios implies the hypothesis on a cofinite set by multiplication. For the other condition, |cₙ|^(1/n) bounded eventually below and finite limsup of successive ratios bound the increments of xₙ=log|cₙ|+bn from above by a finite H>0 with finite early exceptions incorporated. At each strict record after the first, xₙ−max_{j<n}xⱼ ≤ xₙ−x_(n−1)≤H. Since xₙ≥(b−a)n eventually, the number of records has lower density ≥(b−a)/H. At record times monotonicity is exactly the ratio condition with A=eᵇ. The reset example has adjacent ratio ≤2, root limit 1, and infimum zero at square boundaries. No extension of these positive criteria to general symbols Φ is used.
