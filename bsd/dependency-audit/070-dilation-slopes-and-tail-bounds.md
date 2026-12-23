# 070 — Dilation slopes, exact local/global averaging, and stronger nondegeneracy bounds

2026-12-23 Central. Continued 069 after rereading charter, current log and full 069 audit; compared prior 035 common-mean lemma. Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked; pdftotext -layout line 568 identifies the [66, Theorem 5.8], [67] arithmetic tensor geometry dependency. This is an audit of that indirect analytic dependency. Pre-2026-12-19 historical baseline unchanged.

## Pinned sources / scope

[lsernau/abc-lean at 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths under src/New/Model/Gaussian:
- Rank/Defs.lean blob 4b60428a96dbaf56ad95830219f01c56e90319be, 63–76, 124–189.
- Rank/DilationSlope.lean blob 11b1e1b58c6c6b7328bee70aeb2b16911e2b3f55, 47–165.
- Rank/Tails.lean blob d30dc214dd6f7719315b335e2d10f08fac7a7f91, 41–164.
- ProductFormula/Defs.lean blob 5b32c58bee5c97ecec9c953f9e45709da1e20d76, 46–94, 99–153.
- ProductFormula/MeanSlope.lean blob d4d81f13cd8f153b0bbfe21477112a82df278aa1, 39–142; InvariantMean.lean blob 3aee84be22aa585c272a8729a32e1ea34704a9c0, 45–160.
- Main.lean blob 022a08bbd2d702de5033b4f5660cab322a13ba58, 134–156; LogVolume/Basic.lean blob b4f36ec1516778a63456fb5d715861821072fe62, 97–156.
- src/Lib/LinearAlgebra/Rank/Sylvester.lean blob 8d6e81856c56062a1a7e40b1bfd53fa7b83271b3, 121–164; src/Lib/Analysis/RealVariable/FilterMean.lean blob 53081d870e96d96f45a1e18ec561af1d6cb7fcd2, 29–97, 105–151.

Historical independent source: Henry C. Pinkham, *Analysis, Convexity, and Optimization*, draft 2014-09-04, Theorems 21.2.2 and 21.2.14 (three-secants and finite one-sided derivatives for a convex real function on an open domain), pp. 314–315, [university PDF](https://www.math.columbia.edu/department/pinkham/Optimizationbook.pdf). The elementary one-variable argument below proves the needed special case. These classical results are not evidence of candidate proof validity.

Assume Gaussian ranks supplied by 069, with Sylvester, convexity, frame-one and local-permutation laws; assume the rotation compatibility and rank-family product bound from 068–069. No existence of global F, non-tree seed, ERH or BSD established here.

## 1. Fixed-rank slopes and uniform bounds

Write m for a surjective r-row matrix over a commutative ring O, p for its column labels, and fix a frame per column with coordinates (xi_i,beta_i), Q_i=siteVariance(xi_i)>=0. Define f_N(s)=N(0,frames(g,s*a),m) for real s in both directions; fixed-frame convexity gives a finite convex function on R. For s>=0 it is N(0,s*p,m). At 0 one has f_N(0)=r: surjectivity onto the finite free row module supplies a right inverse by lifting basis vectors, and the two matrix products with trivial labels compare m and I_r both ways; rank of I_r is r. This is valid over arbitrary commutative rings, not an assumption of a field, and underlies extension of surjectivity under any ring map (map the right inverse).

At every real s, comparison with the column identity gives f_N(s)<=E(s)=sum_i exp(s beta_i+s² Q_i/2). For 0<t<=u, convexity at 0,t,u gives D_N(t)=(f_N(t)-r)/t <= D_N(u); convexity at -u,0,t gives D_N(t)>=(r-f_N(-u))/u. Thus for any fixed u>0 and 0<t<=u,
 (r-E(-u))/u <= D_N(t) <= (E(u)-r)/u.
At u=1 this is the exact source bound and independent of N. More generally if using several choices of u one can take the intersection of their intervals for t<=min u. The finite right derivative d_N=inf_{0<t<=1} D_N(t) exists by monotonicity and boundedness; likewise f_N is continuous at 0 by secant bounds. For each fixed c>0 one has the exact identity D_N(t,c*p)=c D_N(ct,p), hence the scaled difference tends to zero for each fixed N. For c=0 the limit is zero by r normalization. For negative c an analogous positive-homogeneity statement need not hold; e.g. nonsmooth f(s)=r+|s|. The source only demands c>0.

Surjectivity is indispensable for finite slopes after subtracting r: non-surjective zero matrix with r>0 has constant rank zero and slope -r/t. Uniform bounds therefore apply only to the surjective inputs of the mean-volume order and convexity laws.

**Explicit identity-matrix limit rate.** On identity the slope equals sum_i (exp(t beta_i+t² Q_i/2)-1)/t. For 0<t<=1 put d_i=|beta_i|+Q_i/2. Taylor's remainder |exp x-1-x|<=x² exp(|x|)/2 gives error from sum_i beta_i at most
 t * sum_i [Q_i/2 + d_i² exp(d_i)/2].
The coefficient is finite and independent of all global and local rank choices, even if the local rank changes at every t. This quantitatively proves the required identity normalization, rather than merely invoking differentiation.

At any positive t, dividing the Sylvester product inequality by t after subtracting the same row count gives log-volume operation inequality. For upper triangular blocks, row counts add and ranks are superadditive; diagonal blocks give exact additivity. Fixed-frame convexity survives subtracting r and positive scaling by 1/t. At t=0 the source uses totalized division, but this value is irrelevant along the positive small-scale filter. On non-surjective matrices the finite-scale formulas still define real values for positive t.

## 2. Precise filter and one common mean: closing the conditional local/global interface

An eventual set A of families is one for which, for each fixed global rank N, there is a threshold e_N>0 such that every admissible family with global rank N and 0<t<e_N is in A. Equivalently it contains a preimage of a curry-filter event. A frequent property must have witnesses for arbitrary small positive t for at least one fixed N; a witness sequence with N varying arbitrarily is not sufficient. Source Defs.lean 93 and MeanSlope.lean 39–59 handle this distinction intentionally. The local ranks are allowed to vary with t and even at the same t. The 068–069 construction fixes a single global rank before the scale and therefore proves properness and the required frequent bound under its upstream assumptions.

Example demonstrating why a uniform global threshold cannot be silently substituted: on convex scalar functions f_n(s)=1+max(0,s-1/n), D_n(t)->0 for every fixed n, but D_n(2/n)-D_n(1/n)=1/2; hence D_n(t,2p)-2D_n(t,p) would be 1 along t=1/n in this scalar analogy. This is a counterexample to a general inference from pointwise convex derivative convergence, NOT a claim that these f_n are Gaussian rank examples. Uniform boundedness of D_n on (0,1] does not repair it. For the actual curry filter the fixed-N limit suffices; the homogeneity defect concerns the global N only, not varying local ranks.

Audit 035 already proved the common invariant generalized-mean lemma, including fixed-error removal by block-sum closure; do not count that as a new proof here. The preceding uniform slope bounds now establish its boundedness input: for any fixed integral surjective v and finite P, each global and local slope lies in the same compact interval [l,u] on (0,1], so weighted loss is in [0,(u-l)sum_P w_p]. Use domination N_p<=N to obtain the lower bound. The generic generalized mean on eventually bounded functions E can be extended linearly to all real functions using a vector-space complement; values outside E need not be positive or otherwise canonical. This matches FilterMean.lean 82–97. This extension is needed only because the source LogVolume structure asks diagonal equality even for nonsurjective matrices; all order, normalization and convexity arguments here use surjective bounded inputs.

Fix the common invariant mean mu of 035, which is positive on eventually nonnegative bounded functions, preserves constants, and extends finite filter limits. For J(v,p)=mu(D_global(v,p)), Delta_p(v,p_labels)=mu(D_local(v,p_labels)), finite-scale operation/triangular convex inequalities transfer by boundedness and positive linearity; block equality transfers by linearity even if the functions are unbounded. The identity estimate in section 1 proves sum of shifts for both global and local means. Pointwise local-permutation invariance transfers immediately; rotation covariance sends D on rotated labels to D composed with family rotation, and invariance of mu supplies the rotation law (only bounded functions on surjective matrices required). Iterating the two symmetries gives source's symmetry monoid. Global positive homogeneity follows by the curry-filter limit of the fixed-N defect; local positive homogeneity is neither needed nor claimed. For ordinary local lattices at p=2, labels (0,2) on (1,2) give max(0,2-1)=1, and doubling labels gives 3, not 2. This illustrates nonhomogeneity with a fixed valuation, not an actual constructed abstract rank.

The local order law for a in p^e is a pointwise equality of two finite-scale slopes on (a,1) and (1) with indicated shifts. By linearity (indeed equality of functions) it remains an equality after mu; since identity is normalized, its value is -e. For finite P the mean of weighted loss equals sum w_p (J-Delta_p) exactly by finite linearity. Audit 035's slack mean is nonnegative and loss itself nonnegative. Thus the full conditional bound
 0 <= sum_{p in P} w_p (J(v,p_labels)-Delta_p(v,p_labels)) <= H(v)
follows with no additive error; singleton P gives Delta_p<=J. This aligns Main.lean 134–156 with its exact quantifiers. Neither an exchange with an infinite prime sum nor common maximizers of local ranks are required.

## 3. Tail bounds and sharper conditional nondegeneracy

We reconstruct Tail.lean's estimates purely from abstract rank laws, not from the heuristic assertion that rank is an expectation of a maximum (no such representation established). Fix p and h<=0; let P_t(h)=N(0,[t p,(0,t h)], row-of-ones) and M_t(h)=(P_t(h)-1)/t for t>0. Use F(A) for the rank of a single zero-labelled row of ones with labels A; multiple identical labels on such a row can be removed by rank-preserving operations. Write W=[t p,(0,t h)], and use shorthand 0 for zero label. Column submodularity from Sylvester.lean 150–164 gives
 F(W)+F([p,0])<=F([W,p])+F([W,0]).
To see the block factorization behind this, start with diag([m,w],[m',w]), add the upper rows to lower rows, replace the two w column groups by their difference, and permute into [[w,m,0],[0,m,m']]. Row labels agree across the duplicate block and repeated w columns share labels, so these operations do not raise rank. Triangular lower bound gives rank(w)+rank([m,m'])<=rank([m,w])+rank([m',w]).
By convexity in the labels of W,
 F([W,p]) <= (1-t) F([p,0]) + t F([p,h]) for 0<t<=1:
 at the first endpoint replace t p by 0 and use th<=0; for the second replace it by p and th by h, removing duplicates. More precisely convexity scales the entire W, not just the p column, with endpoints [0,0] and [p,h]. Also F([W,0])<=P_t(0) because th<=0. Subtract to get
 M_t(0)-M_t(h)>=(P_1(0)-P_1(h)).
This is Tail.lean 61–81; the inequality is valid for every rank and hence can be used on varying families. The u=1 upper slope bound supplies M_t(h)<=laplace(p)+exp(h)-1, in particular M_t(0)<=laplace(p).

For the change-of-measure inequality, take p=y=(xi,beta) in one frame, Q=variance(xi), r=(xi,d-beta), c=exp(d)>0, and L(s)=exp(s beta+s² Q/2). The one-entry rank with row sr and column ty is E(s,t)=exp(sd)L(t-s) by frame-one (sign difference in the profile). Use the 2x2 ones matrix with rows 0,2theta*r and columns y,theta*y, rank R(theta). Convexity gives 2R(1/2)<=R(0)+R(1). At start duplicate rows are removable, so R(0)<=P_1(0). At end identical columns produce R(1)<=E(0,1)+E(2,1), by comparison to row identity. At the midpoint remove the lower left entry by subtracting its matrix (rank at most E(1,1) by singleton embedding); triangular inequality and subadditivity give E(0,1)+E(1,1/2)<=R(1/2)+E(1,1). Combining,
 L(1)+2c L(-1/2)<=P_1(0)+2c+c² L(-1).
This reproduces the source change-of-measure step without a measure or expectation representation.

**New optimized bound**: set A=L(-1/2)=exp(-beta/2+Q/8), B=L(-1)=exp(-beta+Q/2)>0. Subtract the upper bound P_1(h)<=L(1)+exp(h). For any c>0,
 M_t(0)-M_t(h)>=2c(A-1)-c² B-exp(h).
For A>1 (equivalently Q>4 beta), choose c=(A-1)/B, completing the square. Consequently at every scale 0<t<=1,
 M_t(0)-M_t(h)>=(A-1)²/B-exp(h).
This yields positive nondegeneracy whenever exp(h)<(A-1)²/B. For A<=1 the supremum of the quadratic over positive c is 0 (limit c->0); no positive bound from this argument. Monotonicity in h still gives zero lower bound. For source beta=1,Q=12,h=-5, A=e, B=e^5, new lower bound is (e²-2e) exp(-5), rather than exp(-5) (or source intermediate (2e-4) exp(-5)). Since e>65/24 (Taylor terms through degree four), e²-2e>1105/576>19/10. Thus the new constant is strictly greater than 1.9 times the source theorem's lower bound. In particular both required tail laws of GaussianLogVolume survive the same positive generalized mean, and the strengthened lower bound also survives. No downstream constants or source files changed. This is conditional proof from the rank axioms, not a probability law for the unknown model.

## 4. Exact bounded verification

Standard Python 3 rational arithmetic; expb uses positive Taylor partial sum through k=80 and bounds omitted terms by a geometric series with ratio x/82<1, with reciprocal enclosure for negative argument. Identity slope checks use the lower endpoint for the allowed positive exponential remainder coefficient (a stronger certification). Other checks: finite-power scalar small-scale inequality, exact completion of square, nonuniform convex slope counterexample and the improved numerical constant. No security targets.

```python
from fractions import Fraction as F
from itertools import product
def expb(x):
    x=F(x)
    if x<0:
        a,b=expb(-x)
        return 1/b,1/a
    term=F(1);s=term
    for n in range(1,81):
        term*=x/n;s+=term
    nxt=term*x/81
    assert x<82
    return s,s+nxt/(1-x/82)
c=0
for beta,q,n in product(range(-3,4),range(7),(1,2,4,8,16,32)):
    t=F(1,n)
    a,b=expb(t*beta+t*t*q/2)
    d=abs(beta)+F(q,2)
    L,U=expb(d)
    err=t*(F(q,2)+d*d*L/2)
    assert beta-err <= (a-1)/t <= (b-1)/t <= beta+err
    c+=1
s=0
for n in range(1,25):
    for k in range(0,25):
        u=F(k,24)
        assert 1-u**n<=n*(1-u)
        s+=1
opt=0
for a,b,c0 in product(range(2,12),range(1,11),range(1,15)):
    A=F(a,2);B=F(b,3);z=F(c0,7)
    if A<=1:continue
    assert (A-1)**2/B-(2*z*(A-1)-z*z*B)==B*(z-(A-1)/B)**2
    opt+=1
e,E=expb(1);assert e*e-2*e>F(19,10)
for n in range(2,101):
    f=lambda t:1+max(F(0),t-F(1,n))
    t=F(1,n)
    assert (f(2*t)-1)/(2*t)-(f(t)-1)/t==F(1,2)
print(c,s,opt,99)
```

Output 294 600 1260 99; all assertions passed. Exact tests establish no rank existence. The constant also certified analytically as above.

## Status / next task

The fixed-rank slope limit, uniform boundedness required by 035, mean log-volume laws, finite-prime comparison and tail nondegeneracy have now been reconstructed conditionally, including a quantified identity remainder and optimized tail bound. Next independently verify the lattice realization and PPFormula log-volume modularity / completion interface of Gaussian/LogVolume/Realization and RankModule/LogVolume (then model steps and analytic/height dependencies), checking previous audits before repeating. No Lean/lake installed or kernel verification performed. The global curved functional, non-tree seed, ERH and BSD remain independently unestablished. No decisive global gap proved.
