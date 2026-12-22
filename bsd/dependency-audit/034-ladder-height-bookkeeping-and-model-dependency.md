# 034 — Ladder height bookkeeping and adelic model dependency
2026-12-22 | Continuation of audit 033 | Addison James / Cassandra independent reproducibility study

**Classification:** limited independent mathematical proofs; conditional arithmetic implication; source-level dependency audit. BSD and ERH are not independently established. No historical baseline files changed. The supplied BSD manuscript remains the same file (SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465); this increment addresses its indirect analytic dependency documented in audits 032–033, not a new interpretation of BSD. Dated candidate manuscripts are kept distinct from accepted baseline results.

## 1. Pinned formal dependency statements

Sources at [Sernau revision 6b1a33c1](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), all fetched at that revision:

- `src/New/Zeta/CastelnuovoSeveri.lean` (d715a4e527846c935b31a8eec0752024905ec5a8), theorem at line 111: for a Galois number field L/Q containing sqrt(-1), some q>=2, cutoff Q>=(2q)^2, C>0 work for **all** finite ladders with positive amplitudes and step x>=log(2q). Upper and lower bounds use the same filtration cone X obtained from AdelicModel.nonempty.
- `src/New/Zeta/HeightUpperBound/Main.lean` (0a59353ee5b387dd60b8df451d8d72ccb5f130ae), line 127, exists_nearHeightLEOn_windowStack: fix X and q>=3, then C>=0, threshold y0, for every y>=y0, n natural >=exp y, scale s>0, some positive multiple m such that any finite set of copies of cardinality K divisible by m admits the stated near-height bound for full-norm points with house <=exp(yn). Height bound K(yn ell + C s n^2 log y); distance sqrt(Kyn)/(y^2 exp(y/64)); ell is total window length. It uses exists_heightLEMainTerm_windowStack and eventually_exists_heightBoundParameters; these are not established merely by restating the theorem.
- `src/New/Zeta/HeightLowerBound/Main.lean` (bbf43fcdb7eb10a61706f306438f7cda59450b39), index_inequality line 326, mul_distance_le line 456, primeSide_le_of_nearHeightLEOn line 475. Fix X and degree-one prime point with q its prime. For every sufficiently large rational prime Q, constants c0,C'>0 work for all ladders, positive integer counts n_i, nonempty finite copies K, z>=c0 N x sum n_i, and near-height hypotheses with distance sqrt(Kz)/((z/n_i)^2 exp(z/(64n_i))) and bound K(z ell_i+epsilon_i). Output: prime side for integer window counts <= degreeProduct(n)+d sum(epsilon_i+C' s_i n_i^2), d=[L:Q].
- `src/New/Model/Adelic/Main.lean` (3fa51d91a70f6031f9899b9ad20d094fca2ccb76), AdelicModel.nonempty line 83: every number field has an adelic model. Construction invokes Gaussian.LocalLogVolumeFamily.nonempty, localLattices, and exists_invariant_height with hadamardBound; then lattice-step addition bounds and price inequalities. Neither a generic CAT(0) cone nor classical heights alone give this existence.
- `src/New/Model/Gaussian/Main.lean` (022a08bbd2d702de5033b4f5660cab322a13ba58), LocalLogVolumeFamily.nonempty line 134: global Gaussian log volume J and local convex log volumes Delta_p, with order constraints and weighted losses between 0 and sum of log row masses for labelled matrices surjective over O_L and every finite set of primes. It is obtained via a common invariant generalized limit on small-scale rank families (not arbitrary Gaussian random variables). In `src/New/Model/Gaussian/ProductFormula/InvariantMean.lean` (3aee84be22aa585c272a8729a32e1ea34704a9c0), exists_isGeneralizedLimit_weightedLoss_le uses a block-sum additive monoid of functions dominating slacks, rotation invariance, and frequent slack >= -4, invoking Filter.exists_isGeneralizedLimit_nonneg_invariant. The frequent slack bound depends on frequently_le_slack and Rank.lean. Thus the existence dependency is narrowed to the arithmetic rank/product inequality and invariant limit plus height consistency, not solved.

## 2. Reconstruct the lower-bound cancellation (conditional on index inequality)

For N>0 fix ladder scale s_i=exp(ix), x>=1, positive integers n_i, M=sum n_i, kappa=integral phi, and e=M log(q)/d, ell_i<=kappa s_i n_i. The latter follows by summing window lengths: ell_i=2n_i s_i(q-1) sum_{k=n_i+1}^{2n_i}1/k <= 2n_i s_i(q-1) log 2 = kappa s_i n_i (right Riemann sums of decreasing 1/t). Each window has log-measure log q; hence degreeProduct(n)=kappa log(q) M sum_i s_i n_i.

For t>=Q>=2q choose z>=192 M log t; put l=log Q>0, e<=M log t. There exists r>=0 integer with z-l <= (r+1)l+e <= z, by taking r=floor((z-e)/l)-1. Consequently r l >= z-e-2l >= (192-1-2) M log t >=8 M log t, and Q^r>=t^(8M). Also z/n_i >= 192 log t. With delta_i = (z/n_i)^(-2) exp(-z/(64n_i)), t^3 z^2 delta_i <= n_i^2 exactly, since t^3 exp(-z/(64n_i))<=1.

The index inequality as stated in the pinned lower-bound file gives B/d + l sum_i(r-n_i)ell_i <= sum_i(z ell_i+epsilon_i+2 sqrt(d) t^3 z^2 delta_i). Now z-(r-n_i)l <= e+(n_i+2)l <= e+3n_i l. Multiply by ell_i>=0 and substitute its length bound. Because s_i>=1 the distance term is at most 2 sqrt(d) s_i n_i^2. Summation cancels r:
    B <= degreeProduct(n) + d sum_i[epsilon_i+(3 kappa log(Q)+2 sqrt(d)) s_i n_i^2].
The formal lower bound chooses t with log t <= 2 log(Q) N x, so c0=384 log Q suffices. The ceiling/floor step and error absorption are independently verified; the substantive premise is index_inequality (local gains, full norms and arithmetic heights). The main theorem does not follow from this algebra alone.

## 3. Independent alternative weighted logarithmic lemma (proved)

Let N>=1, x>=1, c>0, n_i>0 real, M=sum n_i, s_i=exp(ix), a_i=s_i n_i^2, A=sum a_i, and E=sum a_i[(i+1)x+log N]. Then
    sum_i a_i log(c N x M/n_i) <= (c+2) E,     sum_i a_i <= E.
The second is termwise. For the first, by Cauchy–Schwarz M<=sqrt(N A). Thus log(M/n_i)<= (log N+log(A/a_i)+ix)/2. With p_i=a_i/A, concavity of log gives sum p_i log(1/p_i)<=log(sum p_i/p_i)=log N. It follows that
    sum a_i log(M/n_i) <= A log N + (x/2) sum i a_i.
Since log c<=c, log x<=x, x>=1,
    sum a_i log(c N x M/n_i)
      <= sum a_i[(c+1+i/2)x+2 log N] <= (c+2) E.
For N=0 the empty-sum case is separately zero; do not take log of zero in this argument. This is a different proof of `Ladder.sum_mul_log_le_errorTerm` in `src/New/Zeta/PrimeSide/Defs.lean` (681bd4464e1ec763c9c84328f326292bcbacee81), which uses log t<=t and Cauchy–Schwarz directly. Classical entropy bound reference: McGill COMP 423 lecture 5, Jan 14 2008, Claim 5.1, [notes](https://cim.mcgill.ca/~langer/423/lecture5.pdf#page=3), confirmed separately; the proof above is self-contained.

Choose c>=max(c0,y0,positive constant) and z=cNxM. Since M>=n_i and Nx>=1, z/n_i>=c>=y0. When n_i>=exp(z/n_i), upper bound applies with y=z/n_i; all copies can be chosen together because positive m_i divide K=product m_i (K>=1). Its epsilon_i=C a_i log(z/n_i) and distance exactly match lower-bound inputs. The bounds of Sections 2–3 yield constant d[C(c+2)+C'] independent of N, x, n, and sheet choices, provided both source height theorems and X exist. Multiples K may depend on the fixed ladder but cancel in the lower bound; no uniform bound on K is needed. Not a computational runtime bound.

## 4. Quantitative integer-to-real transfer (proved)

Source: `src/New/Zeta/PrimeSide/WindowStack.lean` (3d4fa40d8e87ac9261cbafd9a09fb4d69766002a), windowCount_eq, abs_windowCount_sub_le, lebesgueWeight_windowStack_le; `src/New/Zeta/PrimeSide/StepFunctions.lean` (505585a242777d4ca640a7e0dfc08bfb36ca6ce4), tendsto_primeSide_sheetWindowCount and primeSide_le_of_nat.

At unscaled u>0 the n windows have left endpoints 2n/k with n<k<=2n. The grid count is floor(b)-floor(a), where a,b are 2n/u and 2n q/u clamped to [n,2n]. Thus n phi(u)=b-a and the difference is <1 in absolute value. For q>=2 the count equals ceil(n phi) on u<=2 and floor(n phi) on u>2 (respectively b=2n when 1<u<=2 and a=n when u>2; outside support both zero). For u<=0 both counts are zero. Endpoints use the same half-open convention. Supports of rungs are disjoint since s_{i+1}>=2q s_i.

For fixed positive amplitudes h_i and R>=1 take n_i=ceil(R h_i). Then 0<=n_i/R-h_i<1/R and for h_min=min h_i>0, m_h=sum h_i, 
    z/n_i <= c N x (m_h+N)/h_min = D.
For R>=exp(D)/h_min, n_i>=exp(z/n_i) for every i. Threshold depends on the fixed ladder, not the constants in the conclusion. For one sheet, the normalized count F_R and target f obey |F_R-f|<=2/R at every point (at most one active rung), ||f||_infty<=h_max, ||F_R||_infty<=h_max+2/R. Fix integer B>=exp(Nx), all functions vanish off (1,B]. A product correlation differs by at most (B-1)(2/R)(2h_max+2/R), by writing product difference as two terms and using the common support for the second factor. The prime-side difference is thus at most this times |G| sum_{sigma in G,m<=B}|Lambda_sigma(m)|, a finite fixed constant factor. No limit over prime cutoffs or varying ladders is exchanged. The degree product and E are continuous quadratic polynomials in amplitudes, so divide the integer inequality by R^2 and let R tend to infinity to obtain the same bound for h. This rules out a rounding/uniformity gap at this particular transfer step.

Reproducible finite test (Python 3, exact rational arithmetic; checks endpoints and midpoints of all step intervals, including out-of-support points, for small non-security q and n). Output: 2032, all assertions passed. Samples corroborate but do not substitute for proof.

```python
from fractions import Fraction as F
checks=0
for q in (2,3,5):
    for n in range(1,17):
        left=[F(2*n,k) for k in range(n+1,2*n+1)]
        endpoints=sorted({F(0),F(1,2),F(1),F(2),F(q),F(2*q),F(2*q+1),*left,*(q*l for l in left)})
        samples=endpoints+[(a+b)/2 for a,b in zip(endpoints,endpoints[1:])]
        for u in samples:
            count=sum(l<u<=q*l for l in left)
            phi=F(0) if u<=0 else 2*max(F(0),min(F(1),q/u)-max(F(1,2),1/u))
            assert abs(count-n*phi)<1
            target=n*phi
            floor=target.numerator//target.denominator
            ceil=-(-target.numerator//target.denominator)
            assert count==(ceil if u<=2 else floor)
            checks+=1
print(checks)
```

## 5. Candidate [35] input precisely located

[35], *The extended Riemann hypothesis for Dedekind zeta functions*, pinned openai/math revision [25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2), TeX file `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex` (d2783a3cb8cda729d9eec750c3a06c4036ba12ce), lines 2362–2487, theorem r:input. Bibliography key Arithmetic = [ACH], *Adelic comparison for tensors and Hodge filtrations*, not [AR]. [Public edition README](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md). Pinned TeX `preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex` blob c9f3e651efefe398c041b98ee0825b394d040f81, section A1 lines 326–423, Theorem A.1 (thm:Aprices), states for a totally imaginary number field K one geometric functional H independent of lambda>0, and local probability distributions of functionals P_v; all rules hold on distribution supports; individual upper bound H+lambda log F_v and pooled expectation product inequality with n_v=[K_v:Q_v0]/[K:Q]. The norms are Euclidean at infinity and maximum at finite places. The proof's conclusion at lines 1842–1906 invokes compactness, prior local construction and uniform extension; the core earlier construction not audited here.

Conditional finite-place reduction: for F subset E totally imaginary, place weights satisfy sum_{w|v} n_w=n_v by local degree decomposition and F_w(T)=F_v(T) for T over F. Restrict each admissible P_w; integral F_v maps remain integral at w. The pointwise supremum B_v(T) dominates the weighted means because each individual evaluation is <=B_v(T). Outside finite S containing every denominator place, local differences B_v-H are nonpositive by the individual bound. Drop those tails, and bound the infinity terms by the norms. This yields the finite product inequality at every such S (using H_E restricted to F). For fixed simultaneous H and nonempty admissible families the increasing-S net is decreasing and bounded below, so the weighted sum converges, and for integral T the nonnegative losses sum to at most lambda times total infinite log norms. This verifies the finite restriction/convergence argument conditional on [ACH] A.1 and the simultaneous H existence step. The compactness argument in r:input proposes that step using all tensor-coordinate bounds and closed finite lists of rules; source located, not yet independently audited (particularly the exact allowed functional rules and closedness). No implication from scalar product formula alone proves [ACH]. Candidate sources predate the Dec 19 cutoff but are not thereby accepted independent theorems.

## 6. Status / next obligation

The height-bound interface, cancellations, common-copy argument, logarithmic error lemma, and integer-to-real transfer have now been independently reconstructed (the first is conditional on the source index and upper-bound premises). The pinned source exposes nontrivial dependencies rather than an assumed ERH statement; Lean and lake not available locally as checked again, no new read-only kernel certificate obtained. No transitive axiom or build claim. The next concrete task is the rank-product / frequent-slack premise in Gaussian/ProductFormula/Rank.lean and its geometric Liouville inequality, then the upper-bound parameter/integer construction and lower-bound index/local gains; in parallel within the proof dependency map (not asserted as independent proof) audit [ACH] A.1 core construction and r:input compact closure. Return thereafter to BSD section 5.1.2.1 local lens/bridge law. BSD remains unresolved; no decisive mathematical gap established in this increment. No new cryptographic implications; no paid or external compute.
