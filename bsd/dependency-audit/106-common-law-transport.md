# 106 — Exact common-law transport criterion and cross-source boundary

2026-12-26 Central. Continued checkpoint 105 after reading RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current research log (203a1036ab6e53526a50e71b50511b2a750492f6) and audit 105 (e7e99a064d07e5a94bfa7fc62d55a07388cb5362), at HEAD a20c06d8a84f4595e9574893e1510b7383e4c7f9. Prior audits 009, 030, 035, 068, 070 cover ordinary matrix formula, citations, invariant mean and frequent small-scale inequalities; not re-proving those. Uploaded BSD manuscript SHA256 independently rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (896 PDF pages). Printed p.11 refers to [66,67] as dependencies of comparison constructions; bibliography identifies the December 11 and 14 papers below.

## 1. Exact statements and transport boundary

Pinned public source openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [AR] preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex (0a77d073455e0aad605714aed0fc009598b633a6), lines 1279–1293, Thm 5.8 and following discussion: modular spectral flats for every positive integer dimension, yielding coherent geometric Hilbert-space functions in the following corollary. This is not the assertion of a merely curved norm on a plane.
- [SA] preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex (440a38e44279db31aef0cc1d03dd94debf1e7a81), lines 174–237, Definition and Thm 1.3 (thm:A3). One H, one law per prime on (place, local tensor functional) over Qbar, exact place marginals n_w, simultaneous support domination on every nonzero integral tensor, scale rule P_lambda(T;x)=lambda P_1(T;x/lambda), and sum of nonnegative expected losses <=lambda h_infty(T), h_infty average log of Frobenius norm. Exact product addition and width-softmax direct sums (natural logarithms; on singleton max). Lines 270–310 give entry and wire bounds; lines 700–820 encompass proof of theorem and beginning of next section. In the proof the asserted [AH] Theorem A.1(3) number-field common Radon laws yield P_v<=H_K+log F_v and global averaged difference >=0, F_v maximum norm finite and Frobenius infinite. The two imply the exact finite loss inequality by nonnegativity at integral finite places. Field extension is handled by countable exhaustion, compact metrizable pair spaces, coherent marginal limits, and closed domination conditions, not tensor-dependent law selection.
- [AH] preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex (c9f3e651efefe398c041b98ee0825b394d040f81), Theorem A.1, lines 386–411 (prior 009). Underlying number-field law remains conditional; the above deduction does not prove its premise.

These are **dated pre-Dec-19 candidate manuscripts**, not established mathematical baseline. Source URLs use https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/ followed by paths.

Later independent candidate lsernau/abc-lean pinned 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- src/New/Model/Geodesic/Main.lean (aa062e99337535bca98fbf61dfd436cc6723c86c), exists_obeysLiouville from line 133: normed plane, local curvature normalization, multiplicative homogeneous functional, asymptotic restriction with multiple antecedents, and weighted finite local-value bounds with log house coefficient mass; do not identify these with exact SA softmax and Frobenius losses. 
- src/New/Seed/Tensor/AsymptoticRestriction.lean (3011972b598a97b05960c1d308049d67a91c8da6), definition around line 93: finite antecedent subset independent of epsilon, auxiliary bound depending on epsilon, all powers, hull with small form bound and prices. 
- src/New/Model/Gaussian/ProductFormula/InvariantMean.lean (3aee84be22aa585c272a8729a32e1ea34704a9c0), mean on bounded small-scale slope functions for labelled surjective matrices over fixed number field. A finitely additive generalized mean of slopes is not by that description a Radon law of finite-scale tensor functionals with fixed place marginals.

The first unresolved transport is extraction of actual scale-one tensor functionals on all placed arrays satisfying the exact SA axioms, with fixed H and Frobenius budget. The candidate's different conclusion cannot simply be imported in place of AR/SA. This is a statement-level boundary, not a counterexample to the candidate theorem.

## 2. New conditional reduction: tensorwise witnesses suffice under exact additive closure

Proposition. Fix one H, homogeneous in placement, with exact log-product addition. For each rational prime p assume a nonempty compact Hausdorff space X_p of genuine scale-one pairs (v,P), all satisfying pointwise integral domination P<=H, with continuous evaluations on every nonzero integral tensor and continuous restrictions of v to the finite sets of places of each number field. Let M_p be the set of Radon probability laws on X_p whose restricted place probabilities are n_w for every number field. Assume M_p nonempty. M_p is convex and weak-* compact: positive normalized functionals on C(X_p) are weak-* closed in the dual unit ball, compact by Banach–Alaoglu, and represented by Radon probabilities by Riesz–Markov. Each specified place probability is the integral of a continuous indicator of a clopen set, hence closed. Use the compact product M=prod_p M_p. This preserves the exact marginal constraints; they must not be discarded when optimizing.

Write d_p(T)=H(T)-P(T)>=0 as a continuous function on X_p and h(T)=h_infty(T). For finite F of primes put L_(T,F)(mu)=sum_{p in F} integral d_p(T) dmu_p. Suppose the following **weaker-than-common-law** hypothesis holds for every integral nonzero placed T and every finite F: there exists mu in M (allowed to depend on T,F) with L_(T,F)(mu)<=h(T)+C, for one finite constant C>=0 independent of T,F. Then there is a single mu in M with L_(T,F)(mu)<=h(T) for every T,F. No additional simultaneous witness hypothesis is necessary.

Proof: take any finite tests (T_i,F_i), i=1,...,r, and union F. Their slack vectors (L_(T_i,F_i)(mu)-h(T_i)) constitute a compact convex set A in R^r by continuity and affinity. If A misses the nonpositive orthant, minimize squared distance to the orthant over A at a. Its coordinatewise positive part q=a_+ is nonzero. The function sum_j max(x_j,0)^2 has gradient 2q at a, so convexity of A and directional derivative imply q·(b-a)>=0 for all b in A. In particular q·b>=||q||_2^2>0. Approximate q by a nonnegative rational vector q' within ||q||_2^2/(2B) in l1, with B=max(1,max_{b in A}||b||_infty); uniform strict margin remains >=||q||_2^2/2. Clearing denominators gives nonnegative integers m_i not all zero and delta>0 such that sum_i m_i(L_i(mu)-h_i)>=delta for every mu.

Let U=product_i T_i^(tensor m_i), omitting zero weights. Exact additivity of both log prices gives d_p(U)=sum_i m_i d_p(T_i). Frobenius norms multiply under tensor products (sum of squared moduli of all products factors), so h(U)=sum_i m_i h_i, over a common number field and all embeddings. By nonnegativity and F_i subset F, L_(U,F)-h(U)>=delta for every mu. For U^(tensor N) the excess is >=N delta, whereas the hypothesized tensorwise witness allows excess <=C. Take any integer N>C/delta, contradiction. Thus every finite set of tests has a common witness at exact budget. Their closed feasible sets have the finite intersection property in compact M, giving common mu. For each T the infinite sum is the supremum of finite partial sums, so the full inequality follows; no exchange of divergent signed sums. Conversely common mu trivially supplies all tensorwise witnesses at C=0. This also establishes the equivalence if witnesses are given only up to arbitrarily small positive error.

All lambda>0 follow from SA scale rule and H homogeneity: d_(p,lambda)(T;x)=lambda d_p(T;x/lambda), and height does not depend on positions. Transporting the same law therefore needs no further extraction or choice of sample. The result is an independent conditional alternative to SA's number-field common law approach, not an independent construction of X_p, M_p or H. The crucial common choice for composite U is in the SAME compact admissible set. If only unconstrained per-place suprema are supplied, it remains to establish fixed-marginal witness laws (or their approximations) in that set.

Historical tool used: Boyd and Vandenberghe, Convex Optimization (Cambridge 2004), §2.5.1, pp. 51–52, strict separation with one bounded closed convex set and the other closed, official author-hosted PDF https://www.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=62 . Here the required special case was directly proved with explicit rational approximation; no reliance on a new claim. Baseline unchanged.

## 3. Nonimplications and exact evidence

(a) Only individual tests without tensor-product closure are insufficient: two choices have slack vectors (1,0) and (0,1); each test can separately attain zero but every probability mixture has total slack 1. The composite test detects this. Conversely (1,-1) and (-1,1) have a common feasible half-half law but no feasible deterministic choice. These are finite convex examples, not arithmetic counterexamples.

(b) The candidate's house coefficient mass bound cannot automatically replace the exact archimedean Frobenius budget, even by tensor powers. For a one-point all-ones length m vector over Q, m>=2, log mass =log m while h_infty=(1/2)log m. For n-th powers the gap is (n/2)log m, hence dividing by n leaves a positive gap. This only refutes a proposed inference between error budgets, not the actual comparison (one-point integral primitive vectors have zero loss in SA). One must derive a sharper estimate or a distinct reduction.

(c) Local curvature alone is not the Hilbert premise of AR. The plane norm nu(x,y)=max(sqrt(2x^2+y^2),2|x|) has nu(t,1)=sqrt(1+2t^2)=1+t^2+O(t^4) near zero, yet nu(1,1)=nu(1,-1)=2 and nu(1,0)=2, nu(0,1)=1. Parallelogram sides are 8 and 10. Both entries of the max are seminorms, the first positive definite, so the max is a norm. This is a counterexample to inferring Euclidean geometry solely from the expansion, not a model of all candidate axioms.

Executed following exact rational finite feasibility check, testing both randomization and detecting infeasibility by nonnegative integer combinations up to 8 per coordinate. Rows are two choices, columns two tests, entries integer slacks in [-2,2]. The interval is the exact set of mixing weights satisfying both inequalities. The bounded witness scan is a test of these examples only, not a bound asserted for arbitrary dimensions.

```python
from itertools import product
from fractions import Fraction as Q
yes=no=0
for u,v,w,z in product(range(-2,3), repeat=4):
    lo,hi=Q(0),Q(1)
    for a,b in [(u,w),(v,z)]:
        d=a-b
        if d>0: hi=min(hi,Q(-b,d))
        elif d<0: lo=max(lo,Q(-b,d))
        elif b>0: hi=Q(-1)
    feasible=lo<=hi
    witness=any(i*u+j*v>0 and i*w+j*z>0
                for i,j in product(range(9),repeat=2) if i+j)
    assert feasible != witness
    if feasible: yes+=1
    else: no+=1
print(yes,no)
```

Output: 391 234 (feasible/infeasible), all 625 assertions passed, exact rational arithmetic, no rounding. No real cryptographic targets. No Lean kernel run in this checkpoint.

## 4. Next obligation

Audit [AH] Theorem A.1(3), specifically the number-field Radon law construction at §A9 and geometric/finite-place support inequality versus archimedean Frobenius budget; check earlier audits to avoid duplication. Alternatively derive fixed-marginal tensorwise witnesses for the exact functional spaces of §2, then apply this criterion. Need independent AR seed existence and transport to SA; do not posit them as established. The Lean candidate, ERH and BSD remain unverified independently. No decisive global gap established, but the specific cross-source substitution is unsupported. No professor decision necessary.
