# 069 — Gaussian stage ultralimits, varying local functionals, and exact supremum selection

2026-12-23 Central. Continuation of 068, charter and log reread. Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked; pdftotext -layout line 568 cites arithmetic tensor geometry [66, Theorem 5.8], [67] for restriction families. This audit pertains to that indirect dependency, not the BSD theorem itself. Baseline through 2026-12-18 unchanged.

## Sources and scope

Candidate source [lsernau/abc-lean, fixed commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Model/Gaussian/Rank/Edge.lean, blob 2bcaf9c033d7b0d94de9a9bbcfe1ae6b913c3a84, 101–140, 166–284, 292–359.
- Rank/MatrixLayout.lean (same Gaussian directory), blob fa6882a96a61addc41e98b9a746bec699cfce5dd, 228–267, 279–304, 312ff, 459–475.
- Rank/Existence.lean, blob a7fe8e5af7de5c0dde8d286b046c689c3ae77fdc, 48–120, 129–171, 182–240, 252–313.
- src/Lib/Topology/Ultralimit.lean, blob 94f164b1ad8da156feb969eb232f04364b46c8ef, 17–22; Gaussian/ProductFormula/Rank.lean, blob 6d5c83fd1947edc9235741d1e5f2580268db43dd, 373–464 (cf. 068).

Classical baseline source verified separately: Alex Kruckman, *Notes on Ultrafilters*, Toolbox Seminar, 2012-11-07, p. 3, compactness/Hausdorff ultrafilter characterization, [PDF](https://akruckman.faculty.wesleyan.edu/files/2019/07/ultrafilters.pdf). This applies to compact real intervals and does not assume ordinary sequential convergence. The ultrafilter extension uses the usual ultrafilter lemma (choice). Historical theorem not a new candidate claim.

All rank implications below assume F homogeneous curved geodesic, existence of appropriate local functionals with identical GHZ rates, the displacement/refinement, finite tensor size, triangular and type-block inequalities audited in 065–068. We reconstruct the limit and selection step, not the existence of F or its non-tree premise. In particular the rank is a limit along one fixed ultrafilter, not an ordinary limit valid along every path.

## 1. Ordered stages and exact quantitative Gaussian-rate estimate

Stage S=(I,e,M), where I is finite site set ordered by inclusion, e tends to 0 from above, M tends to infinity. The filter of eventual properties has order: eventually I, eventually e, eventually M. It is proper: for finite many eventual properties, intersect their outer tails, choose I there, intersect the corresponding e neighborhoods, choose positive e there, then take sufficiently large M. The finite-site poset is directed by union. Thus the filter extends to a single ultrafilter U. All finite intersections survive refinement. This ordering is crucial: e=1/M gives width 2 M^(3/2), not a thin triangle. No arbitrary exchange of limits is justified.

Let N be the curved norm with N(x,1)=1+x²+o(x²) and define the nondecreasing local remainder modulus rho(r)=sup_{0<|u|<=r}|N(u,1)-1-u²|/u², which tends to 0 as r tends to 0. For h>0 and x real, homogeneity gives
 |M(N(x/sqrt(M),h)-h)-x²/h| <= (x²/h) rho(|x|/(h sqrt(M))).
This includes x=0 directly. This is a quantitative version of Edge.lean 298–309.

Set A=-(phi,1/2), B=(0,1/2), phi=2/(e² sqrt(M)), tips a=1-e-e²s, b=1-e-e²t. If |s|,|t|<=L and 0<e<=min(1/4,1/(4 max(1,L))), the level shares are inside (0,2e), and a,b in [1/2,1]. The Gromov product scaled by M is
 C(a,b) = M/2 [N(a phi,a/2)+b/2-N(a phi,(a+b)/2)].
The preceding bound applied with x=2a/e² shows
 |C(a,b)-4ab/(e⁴(a+b))| <= 8/e⁴ * rho(4/(e² sqrt(M))).
Indeed each of the two squared term factors before dividing by two is at most 8/e⁴, and both arguments of rho are at most 4/(e² sqrt(M)). Also valid with a,b interchanged.

By the exact edge-rate formula (101–132), the triangle constants cancel from the normalized difference, leaving R=(C(a,a)+C(b,b))/2-C(b,a). The limiting combination is
 (1/e⁴)(a+b-4ab/(a+b))=(s-t)²/(a+b).
Consequently
 |R-(s-t)²/2| <= 16/e⁴ rho(4/(e² sqrt(M))) + (s-t)² |2e+e²(s+t)|/[2(a+b)].
First fix e, then let M tend to infinity; then let e tend to 0. This yields exact Gaussian coefficient 1/2, uniformly on each fixed bounded level interval in that ordered limit. For s=t, R=0 identically. No unknown rate of rho convergence is assumed. For the test norm N(x,y)=sqrt(2x²+y²), the Taylor remainder satisfies rho(r)<=r²/2 by rationalizing, giving inner bound 128/(e⁸ M). This norm is only a geometry test example, not an assertion of existence of the desired geodesic functional.

## 2. Boundedness and convergence for a genuinely varying family G_S

Let X_S(b,a,m) be stage size, nonnegative for every S. The family G_S may be any function of stages, at one fixed valued point sigma, and all G_S share the rates of F on compact sets. This is explicitly the quantifier in Existence.lean 45, 49 and 215–240.

Same-frame single-entry identity: on the late set where all finitely many relevant sites/permutation supports fit, MatrixLayout.lean 228–267 identifies the sample space with the product of M independent symbols at each site. A point sees a symbol exactly on the union of the corresponding two initial edges. The tensor factorizes and each scalar-one GHZ factor contributes exp(rate*log q). Crucially this equality is uniform over the functional (universal F in 228), so it applies with G_S varying. Row and column weights subtract half the two diagonal logs; they depend on F, but the GHZ rates agree with G_S. For coefficient vectors eta,xi and shifts beta,alpha, the normalized log size is therefore alpha+beta+sum_{n in I} netRate(eta_n,xi_n) log q_n. Outside finite support of xi-eta the net rate is exactly zero. By section 1 and a finite intersection, the limit is exp(alpha+beta+v(xi-eta)/2), with v(u)=sum_n u_n² log q_n. This equals the elementary centered Gaussian moment by completing the square (variance zero gives a constant random variable). There is no convergence of the individual G_S required.

Mixed frames: source Existence 220–230 uses the zero profile common to all frames. Fixed-frame stage log-convexity (91–120) follows from affine log weights, layout mean inequality on each type block, multiplicativity and polynomial type count (067). The finite stage sets for these inequalities depend on the fixed labels and frames, not on G_S. For row eta in frame g and column xi in frame g', use convex combination theta and 1-theta of labels (eta/theta,0) and (0,xi/(1-theta)), with shifts beta,alpha unchanged in each term. For any fixed 0<theta<1 the two endpoints are same-frame pairs, yielding a common eventual bound and an upper limit
 exp(alpha+beta+v(eta)/(2theta)+v(xi)/(2(1-theta))).
The midpoint gives source's weaker bound; minimizing over theta gives **sharper bound** exp(alpha+beta+(sqrt(v(eta))+sqrt(v(xi)))²/2), by theta=sqrt(v(eta))/(sqrt(v(eta))+sqrt(v(xi))) for two positive variances. If precisely one variance vanishes, take the corresponding one-sided theta limit after establishing the rank; if both vanish the exponent is zero. This is a finite upper bound, not an equality claim for mismatched frames. All uses of theta are fixed before the stage limit.

Now prove convergence without circularly using the rank:
- A bounded nonnegative family on an ultrafilter (bounded on a filter-large set suffices) maps to a compact interval after modification arbitrarily off that set. For every filter-large set take closure of its image in the interval; these closed sets have finite intersection property. Their intersection is nonempty, and every neighborhood of a point in it is large by the ultrafilter alternative. Hausdorffness implies uniqueness. This is precisely Ultralimit.lean 17–22 in the real case, and gives the limit for mixed single entries from the bound.
- An individual matrix entry is singled out via a column and row applied to a one-entry matrix with its own labels. The operations preserve profiles and shifts; sigma(entry)<=1. Stage operations cost factors exp(V(edge)*log(index count)), tending to 1 as each edge shrinks to one point, whose rate is 0. This supplies eventual boundedness of each singleton matrix; zero entries or empty matrices are directly zero (no log of matrix size).
- Sum the finitely many singleton matrices. The stage addition bound is (sum_j X_j^(1/V))^V with V the common two-edge rate, tending to 1; V>0 eventually. This tends to sum of limits also when some are zero: if x tends to 0 and a tends to 1, eventually 0<=x<=1 and a>=1/2 so x^a<=sqrt(x). All other points follow from ordinary continuity. Thus the sum is eventually bounded and converges by compactness.
- All rank inequalities pass to limits along this same U, including operations (factors ->1), subadditivity and reverse triangular estimate (same continuity for powers), convexity (take the arithmetic-mean consequence of log convexity), and finite local-permutation invariance (eventual site support inclusion). Scalar one gives the Gaussian formula; border row (a,1) with shifts 0,-te and |a|<=exp(-te), t>=0, is obtainable from its second entry by an allowed column operation and conversely by submatrix. Thus the two ranks agree and their normalized dilation slopes agree for t>0; t=0 source uses totalized division. No division by a rank or by a zero matrix is needed.
This reconstructs the stage-convergence quantification and resulting conditional GaussianRank laws for one arbitrary stage-varying family, simultaneously for all finite labelled matrices via separately applied compactness on the same ultrafilter. No diagonal extraction across matrices is necessary. For comparison, ordinary convergence for each fixed functional would not suffice: indexed values x_n(k)=1 if k=n and 0 otherwise have limit zero for each fixed k, yet x_n(n)=1. The uniform boundedness/ultrafilter route avoids this erroneous interchange.

## 3. New exact supremum-selection refinement of 068

Fix a particular labelled integral matrix m at one valued point u (nonempty local functionals). Let B_S=sup_H X_S(m,H). By exact trivial extension and domination from 068, B_S<=X_S(m,G0) for each S. Thus finite, nonnegative at every S and bounded on a U-large set. By compactness it converges to B.

Choose a stage-dependent tolerance d_S=e if e>0 and 1 otherwise; d_S>0 everywhere and tends to zero along U. For each stage choose G_S with B_S-d_S<X_S(m,G_S)<=B_S, by definition of supremum, not requiring sup to be attained at a stage. The squeeze theorem gives rank_G(m)=B exactly. For any other admissible family H_S, X_S(m,H_S)<=B_S and its rank therefore <=B. This maximizes the rank of this one matrix over varying families. Moreover for EVERY fixed delta>0, eventually ALL H have X_S(m,H)<=B+delta, using convergence of B_S alone. This is stronger than choosing a different family for each fixed epsilon in Rank.lean 373–388. Quantifiers: for each fixed matrix, there exists one G-family such that for every positive tolerance the eventually-all bound holds. There need not be one maximizer for two distinct matrices (abstract admissible value vectors (1,0),(0,1) refute this without further structural assumptions).

For fixed t>0 and finite P in 068, choose this family independently for each p, with target m=v and labels t*p_labels. This choice is made before z and before the local error budget. It gives legitimate ranks on all matrices and they lie below N on integral matrices by pointwise dominance. Use 068's rank-product inequality for each delta>0 on these SAME ranks and pass delta->0, obtaining weighted loss <=H+alpha+beta+gamma, where the remaining positive budgets are row, column, spread. In the source's fixed-unit scheme this changes H+4 to H+3 with no local-selection charge; the earlier arbitrary H+eta already follows with tunable remaining errors. This does not imply H exactly, nor a common choice across t, different target matrices or different prime ensembles. Upstream stage geometry/functional assumptions remain essential.

## 4. Exact bounded numerical evidence

Standard Python 3; rational arithmetic and integer square-root bracketing, no floating point. For sqrt(x) with rational x>=0, k=isqrt(floor(D² x)) gives k/D<=sqrt(x)<(k+1)/D. Propagate endpoints with signs. The test norm and sample parameters below check both inner and full error estimates using enclosure endpoints, not merely approximate evaluations. Sixty of the 300 cases have exact theoretical diagonal zero. A finite selection sanity check uses rational values. No real cryptographic targets.

```python
from fractions import Fraction as Q
from math import isqrt
from itertools import product
D=10**40
def sqrt_bounds(x):
    k=isqrt(x.numerator*D*D//x.denominator)
    return Q(k,D),Q(k+1,D)
def corner(a,b,eps,n):
    M=n*n; phi=Q(2)/(eps*eps*n)
    l,u=sqrt_bounds(2*(a*phi)**2+(a/2)**2)
    L,U=sqrt_bounds(2*(a*phi)**2+((a+b)/2)**2)
    return M*(l+b/2-U)/2,M*(u+b/2-L)/2
checks=0; diag=0
for eps in [Q(1,8),Q(1,16),Q(1,32),Q(1,64)]:
    for s,t in product(range(-2,3),repeat=2):
        a=1-eps-eps*eps*s;b=1-eps-eps*eps*t
        g=Q((s-t)**2)/(a+b)
        outer=Q((s-t)**2)*abs(2*eps+eps*eps*(s+t))/(2*(a+b))
        assert abs(g-Q((s-t)**2,2))==outer
        for scale in (16,64,256):
            n=scale*int(1/eps)**4;M=n*n
            lo1,hi1=corner(a,a,eps,n);lo2,hi2=corner(b,b,eps,n)
            lo3,hi3=corner(b,a,eps,n)
            lo=(lo1+lo2)/2-hi3;hi=(hi1+hi2)/2-lo3
            inner=Q(128)/(eps**8*M)
            assert g-inner<=lo<=hi<=g+inner
            assert Q((s-t)**2,2)-inner-outer<=lo<=hi<=Q((s-t)**2,2)+inner+outer
            if s==t:
                assert lo<=0<=hi
                diag+=1
            checks+=1
print(checks,diag)
choices=0
for k in range(1,101):
    f=[Q(j,k+1) for j in range(k+1)]
    e=Q(1,k+1)
    assert f[-1]>=max(f)-e and max(f)-f[-1]<=e
    choices+=1
print(choices)
```
Executed output: 300 60; 100. All assertions passed. The rigorous inequalities are general under stated assumptions; finite tests alone establish no functional existence.

## Status / next task

The stage-limit dependency in 068 now has an independent conditional reconstruction, including varying-family quantification, finite support, zero cases, and exact supremum choice. Next verify rank-to-log-volume small-scale dilation slope convergence and local/global analytic comparison, including whether subsequent limit passages preserve quantifiers. No Lean/lake installed, no kernel verification or upstream modification. The non-tree seed, ERH and BSD remain independently unestablished. No decisive global gap proved.
