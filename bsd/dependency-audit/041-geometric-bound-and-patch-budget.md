# 041 — Geometric approximation dependency and patch term budget

Date: 2026-12-22 (America/Chicago). Continuation of [040](040-single-vertex-bound-and-type-compression.md), not a re-opening of prior obligations. Status: independently reconstructed conditional term-budget inequalities and their induction; checked statements and source-level interface of geometric approximation. No independent Lean kernel run and no BSD certification.

## Provenance and scope

Read RESEARCH_CHARTER.md, research-log/2026-12-22.md (initial blob 41bc089a9e63322fd69e9b79af499eb324a03999), and audit 040 first. Rechecked uploaded OpenAI manuscript, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, p. 1 and SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Its claimed conclusion is rank equality, not the full leading-coefficient formula. This auxiliary seed audit does not establish either conclusion.

New-claim source pin: lsernau/abc-lean at 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [Transference.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/GeometryOfNumbers/Transference.lean), blob 4c21c3ab7909829afd21e754e3ffb09ac0c17550, lines 47–157, 191–227, 247–291.
- [ThinCycles.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/ThinCycles.lean), blob caefe1c7fbb80a9fe3cb1e98e5acbaf995fbb227, lines 199–257.
- [PatchLemma.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/PatchLemma.lean), blob 9d36181f52121ea0fa8a613a853bb879f1481ff3, lines 171–241, 319–490.

Historical dependency (pre-2026-12-19): Bost and Künnemann, *Hermitian vector bundles and extension groups on arithmetic schemes. I. Geometry of numbers*, [arXiv:math/0701343](https://arxiv.org/abs/math/0701343), initial submission 2007-01-12, [author-hosted text](https://webusers.imj-prg.fr/~vincent.maillot/Arakelov/0036/BostKuennemann-07-01-11.pdf), p. 46, Theorem 3.7.2, eq. (3.54); attributes the Euclidean covering-radius inequality to Banaszczyk 1993, Theorem 2.2. The result is for Euclidean lattices of positive rank in their real span, and bounds covering radius times the first dual minimum by n/2. It is not itself the candidate statement for arbitrary additive subgroups and prescribed target points. Thus no substitution of this citation for the entire general source theorem. The source's own induction invokes a first-minima lemma in Transference:50–84 (with imported Minkowski library). This exact imported formal proof is not kernel-verified here; retain as a dependency rather than call it established by publication alone. Historical baseline files unchanged.

## 1. Interface and precise crossing estimate

The candidate geometric input in Transference:195–227 requires positive radius cutoff, finite coordinate set, and integrality of pairings against every sufficiently short dual vector; in the torus variant the subgroup must contain the integer coordinate lattice. The source treats the zero-dimensional case separately (198–199). At 247–291 it states an integer-table approximation with entrywise error at most d^3 + sum_i |Y_i(x)|, where d is the number of coordinates. It assumes exact annihilation of the target by integer vectors annihilating all the Y_i and bounded coordinatewise by the positive modulus. This is an existential pure-mathematics input only; no computation of approximants undertaken.

ThinCycles:226–257 uses the short-vector condition from 039–040, conditional on the negated seed. Let d<=2^k, n+r<=k and k+b<=Cr; the cutoff is 2^b, positive even for b=0. Its coordinatewise cutoff implies mass <= d*2^b <= 2^(k+b) <= 2^(Cr), exactly the preceding witness threshold. Multiplication of the target by an arbitrary integer preserves exact annihilation, so there is no extra factor |mu| in the asserted error bound. Note the mass bound alone would not imply annihilation: the orthogonality premise is essential.

Assuming that geometric approximation conclusion, write m for the number of thin networks. With m<2^r, r<=k and |Y_i(x)|<=2^(2k) (network counting, ThinCycles:247–249), we independently obtain
  d^3 + sum_i |Y_i(x)| <= 2^(3k) + (2^r-1)2^(2k) <= 2^(3k+1).
The last inequality is valid including r=0, m=0, k=0. It is a uniform pointwise integer-table bound, not a relative error or rank estimate. The strict bound m<2^r is used again below; replacing it by m<=2^r would require extra budget for the additional error term. The approximation is not asserted without the given geometric input and the negated seed.

## 2. Independent conditional patch-budget lemma

Use the prerequisites of PatchLemma:357–361: finite input family cardinality <=2^k, integer-linear exchange map Phi, each basis table mapped to a planar count with at most M=(2P+1)^2 vertices, and all scalar multiples on replacement cycles already represented using <=2^N terms. Keep arbitrary signed scalar multiples, not only unit coefficients.

For any signed integer u with |u|<=B=2^(3k+1), the identity u=(u+2B)-2B exhibits it as (u+2B) copies of +1 and B copies of -2. Both counts are nonnegative; their sum is at most 4B=2^(3k+3). Multiplying by any fixed grid count gives terms of allowed error type (exponents 0 and 1). Integer-linearity permits expanding an arbitrary error table along its coordinate basis, so at most 2^k*2^(3k+3)=2^(4k+3) error terms suffice. This proves the budget independently of coefficient signs, external input, and modulus. It is a bound on the number of terms; no smallness of the aggregate numerical error is inferred yet.

Combining the error term and m cycle terms uses m+1<=2^r groups because m is integral and m<2^r. If N>=4k+3, each group has <=2^N allowed terms, giving <=2^(N+r) total. Fixing the 2r extra chord bits on the two original diagonals gives <=2^(2r) choices (PatchLemma:329–341, 362–364); distributivity gives <=2^(N+3r). The common modulus is respected under sums and integer-linear exchange, so the discarded multiple contributes zero modulo 2^b. An instructive failure of a relaxed count is m=2^r with every group requiring 2^N terms, which allows (2^r+1)2^N rather than the asserted 2^(r+N); this is a counting counterexample to that *budget inference*, not to BSD or the candidate theorem.

For the induction in PatchLemma:406–437 take J a natural number, a+r>0, potential strictly below (a+r)J, and the source premises for degree preservation and decrease of at least a+r. J=0 is impossible for nonnegative potential. For J>0 replacement gives potential strictly below (a+r)(J-1); use induction at N'=3r(J-1)+4k+3 and add 3r. In the noncrossing branch, the source's digit count at q vertices with b<=2^(2r) is <=b^q<=2^(2rq), and at most k further chord bits are fixed. The assumed (P+1)^2(a+r)<=k and 1<=q<=P imply 2rq<=k (since 2P<=(P+1)^2 and r<=a+r). Thus the branch has <=2^(2k)<=2^(4k+3) terms. This reconstructs the induction's numerical implication, conditional on the exchange, grid and graph structural lemmas; not a new proof of those constructors.

## 3. Final constants

PatchLemma:450–490 fixes P,C naturals, P>=1 from 1<=q<=P; L=(P+1)^2(P^3+1)>0, r=floor(n/L), a=P^3 r, k=20n and J=2L. For r>2CL we have r>=1, Lr<=n<L(r+1)<=2Lr. For data alphabet |D|<=2^(3n) and n>=1, (|D|+1)^4*2^(4n)<=2^(16n+4)<=2^(20n). Also a+r<=Lr<=n<=k, (P+1)^2(a+r)=Lr<=k, and k+b<=(20+C)n<=2L(20+C)r. Digit bound: b<=Cn<=2CLr<r^2<=2^(2r); no need to misread the source comment at 481 as a bound r^2 on the number of digit choices per vertex in general. Potential <=P^3 n<=2LP^3r<2L(P^3+1)r. Finally 3rJ+4k+3=6Lr+80n+3<=86n+3<=100n since n>=1. All constants hold uniformly for fixed P,C eventually in n; no effective onset is inferred for the source's separate eventually-thin hypothesis. The bound 2^(100n) is a term count, not a runtime or a guarantee of negligible analytic error. ThinCycles:204–205 mentions 61n for the pointwise error; with k=20n the bound 2^(60n+1)<=2^(61n) indeed holds for n>=1, while the larger 80n+3 exponent is for the expanded error count.

## 4. Reproducible exact arithmetic checks

Executed the following bounded, non-target integer checks, without external packages; no cryptographic computations or operational applications:

```python
from itertools import product
checks=0
for k in range(9):
    for r in range(k+1):
        assert (2**k)**3+(2**r-1)*2**(2*k) <= 2**(3*k+1)
        assert 2**k*4*2**(3*k+1)==2**(4*k+3)
        for m in range(2**r):
            assert (m+1)*2**(4*k+3)<=2**(r+4*k+3)
        checks+=1
params=0
for P,C in product(range(1,9),range(6)):
    L=(P+1)**2*(P**3+1)
    for r in [2*C*L+1,2*C*L+2,2*C*L+17]:
        for n in [L*r,L*r+L-1]:
            assert n//L==r and n<=2*L*r
            assert (P**3+1)*r<=20*n
            assert L*r<=20*n
            assert 20*n+C*n <= (20+C)*2*L*r
            assert C*2*L*r < r*r or C==0
            assert 3*r*2*L+80*n+3<=100*n
            assert P**3*n < (P**3+1)*r*2*L
            params+=1
print(checks,params)
```

Output: 45 288. All assertions passed for 45 (k,r) groups and 288 patch parameter tuples, exact integer arithmetic. These finite checks complement the algebraic arguments and do not certify graph or transference constructions.

## 5. Remaining obligations

The independent term-budget increment is proved conditional on the documented approximation and structural premises. The geometric source is located and its hypotheses checked at the application site; the arbitrary-group theorem and first-minima dependency still require independent mathematical proof or kernel verification. No Lean/lake executable in this environment. Next: audit graph exchange/grid and evaluator/patch constructors, with particular attention to whether the term budget really implies the later small normalized error; retain the unverified geometric premise on the ledger. Then squared-distance and polar convexity, spreading/rank bounds and analytic/BSD bridge. No non-tree seed, ERH or BSD proof claimed. No decisive global gap identified; no professor decision necessary. No public edits or paid services.
