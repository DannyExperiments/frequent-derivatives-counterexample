# Q2337 / #74: density strengthening and adjacent-ratio refinements

Supplement to the Q2337 counterexample. The [published questions, §4 pp. 9–10](https://idus.us.es/server/api/core/bitstreams/f51c5313-0047-476f-b03d-cd194b007f20/content#page=10) and [publisher text, Theorems 2.1 and 3.2](https://link.springer.com/article/10.1007/s00025-026-02680-x) are the source. The refinements are consequences of the established criterion, with no priority claim.

## Negative results

For any entire f, let U be the open unit-disk sup-norm ball of radius 1/2 about the constant 1. If n and n+d are both visits to U, where d≥1, then |c_(n+d) f^(n+d)(0)|>1/2 and Cauchy's estimate on the degree-d coefficient at time n gives |c_n f^(n+d)(0)|<d!/2. Thus |c_n/c_(n+d)|<d! is necessary.

For c_n=(n!)^(−1/2), the hypothesis n|c_n|^(1/n)≥√n→∞ follows from n!≤n^n. But |c_n/c_(n+d)|=√[(n+1)⋯(n+d)], so every fixed positive gap is forbidden sufficiently far out. For any K, sufficiently late visits are more than K apart; an interval of length N then contains at most a fixed finite initial contribution plus 1+N/K visits. Let N→∞ uniformly over interval starts, then K→∞. This proves zero upper Banach density. These weights have upper adjacent-ratio bound 1 but nth roots tending to zero (for example, n!≥(n/2)^(floor(n/2))).

The original integer-block example, whose nth roots instead tend to one, also has zero upper Banach density. For any L, only finitely many blocks have length <L. Any interval of N integers contains at most N/L complete longer blocks and intersects at most two incomplete longer blocks. Each block permits one visit. Divide by N, take the limsup uniformly over interval starts, then let L tend to infinity. Taking Φ(z)=z in the source's first question gives the same operators; this example addresses its root hypothesis as well as item 2.

## Positive result for D

Suppose E={n_1<n_2<⋯} has positive lower density and some A≥1 satisfies |c_(n_i)/c_(n_j)|≤A^(n_j−n_i) for i<j. Then the whole sequence (c_n D^n) is frequently hypercyclic. To prove this, apply published Theorem 2.1 on H(C) to U_j=c_(n_j)D^(n_j), with the dense polynomials and S_j P=c_(n_j)^(−1) J^(n_j)P, J integration from zero and S_0=0. For disk radius R>0, the monomial integration formula gives ||J^d P||_R≤||P||_(R,1) R^d/d!, where ||P||_(R,1) is the sum of absolute coefficients weighted by R to their degrees.

The finite backward sums in condition (i) have terms U_k S_(k−h)P=0 for h>deg P, since n_k−n_(k−h)≥h when k−h≥1, and S_0=0. They thus have uniformly zero tails. In the forward sums of (ii), d=n_(k+h)−n_k≥h and the term is bounded by ||P||_(R,1) (AR)^d/d!; the gaps are distinct for fixed k. The exponential series tails are summable uniformly in k. For (iii), taking i=1 in the ratio assumption bounds |c_(n_j)|^(−1)≤C A^(n_j); distinct n_j then make the series of S_j P absolutely summable on every disk. For (iv), U_j S_j P=P identically. Consequently there is a frequent vector for the subsequence with visit sets of positive lower density in subsequence indices. The number of whole-sequence visits up to N is at least the number of subsequence visits among its first |E∩[1,N]| terms. The product of the two positive lower densities is a lower bound for the resulting density.

A positive eventual lower bound on adjacent ratios gives the pairwise ratio assumption by multiplication on a cofinite E, with no need for an upper bound.

Alternatively assume liminf |c_n|^(1/n)>0 and limsup |c_(n+1)/c_n|<∞. There is a≥0 with log|c_n|≥−an eventually. Choose b>a, and set x_n=log|c_n|+bn, so x_n≥(b−a)n eventually. The upper adjacent-ratio bound gives H>0 with all increments x_(n+1)−x_n≤H (enlarge H to cover the finite initial segment). Let E be the strict record times of x, including 1. Each record after the first increases the running maximum by at most H, because x_(n−1) is at most the previous maximum. The running maximum at N is at least (b−a)N eventually, giving lower density at least (b−a)/H. At two record times, x_(n_j)≥x_(n_i), so the pairwise ratio holds with A=e^b.

For an example genuinely outside the lower adjacent-ratio assumption, put c_n=2^(n−k²) on k²≤n<(k+1)². The nth roots tend to one, ratios are at most 2, and the ratios at resets tend to zero. The factorial counterexample shows why upper ratios with merely the growth condition of source item 2 do not suffice. No extension of the positive results to general Φ(D) is claimed.
