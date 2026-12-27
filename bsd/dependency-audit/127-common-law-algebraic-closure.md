# 127 — The AR-to-SA dependency bridge and coherent algebraic-closure laws

2026-12-27 Central. Continued from audit 126, starting main e91bdc57ae058b292713a190d122fab900b2e4a3. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-27.md (8c83f8ab064734a22eabb12f232c1862643baf28), audit 126, and compared 026, 062–063, 068, 076, 105–107, 108–114. The last set had identified the exact common-law interface and conditional AH chain; this checkpoint proves the passage of the *laws themselves* across the algebraic tower, including compactness, support, scale and normalization, rather than repeating the tensorwise separation criterion of 106. Uploaded BSD manuscript SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; printed p.11 and bibliography [34–36,66–67] rechecked.

## 1. Exact source chain and ledger

Pinned public candidate sources at openai/math revision 25d68c071b4859f800ddbe07a3d51f37830104d2 (base URL https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/):
- [AR] preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex, blob 0a77d073455e0aad605714aed0fc009598b633a6, 1235–1332 (extension, Thm 5.8, separate invariant Hilbert corollary), 5510–5554 (terminal contradiction and planar specialization).
- [AH] preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex, blob c9f3e651efefe398c041b98ee0825b394d040f81, 324–423 (conventions and Thm A.1), 751–834 (Aplane; explicitly cites AR Thm 5.8 with d=2), 846–858 (Aheight), 1840–1906 (A9).
- [SA] preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex, blob 440a38e44279db31aef0cc1d03dd94debf1e7a81, 156–239 (width, functional, theorem), 279–313 (entry and wire bounds), 698–817 (proof of Thm 1.3).
- Uploaded BSD p.11 attributes comparison to [66, Thm 5.8] and [67] for the restriction families from [36,34], the Dedekind zeta input [35, Thm 1.1] via [36]. These December-dated candidate manuscripts are not established historical baseline even when dated before Dec 19. No changes to baseline files; no claims that [34–36] are independently established.

AR's last step is an implication, not a starting seed. Conditional on the prior shared-label trace bound, uniform cube-exclusion routing/accelerator and exact labeled diagonal, its 5510–5532 yields I-C entrywise within 2^(-18E) of multiples of 2^(20E); denominator exponent B<=E h^O(1); E=2^(h+o(h)); both precisions above 4E. The k-flat barrier gives P_k(C)>=2E-O(log h), while the compressed construction requires P_k(C)<=2E-d_*E/2 for fixed d_*>0. For sufficiently large h these conflict because log h/E→0. This is a valid terminal implication (026 and 115–126), not verification of the routing premises or the full induction. If the first missing dimension argument succeeds, d=2 follows. Ordinary rational spectral evaluations may extend to complex evaluations coherently (113), but this is not the same as extending the *modular comparison* to complex tensors. In AR 5539–5554 the ordinary complex extension is used with the trace-bound supremum; it is not a new rational modular plane. AH Aplane needs the rational modular d=2 plane and its own blocked comparator/extension over K (111–112). SA's cited input is not AR alone: it is AH A.1(1–3) over every totally imaginary number field, including full-support distribution inequalities. SA also mentions ERH §4.3's local-supremum version in its discussion, but its proof 698–817 instead uses AH laws. No substitution of tensor-dependent suprema, an ordinary complex point, or later candidate Lean slope means for AH A.1.

Ledger: (i) ordinary spectral extension and strict comparison reconstructed 113–114; (ii) AR induction downstream algebra conditionally reconstructed 026,115–126, actual full uniform accelerator/geometry still independent open; (iii) AH blocked comparator and conditional Aplane/Aheight/law inputs 107–112, conditional on actual AR plane and geometric normalization, not independently complete; (iv) AH A.1 => SA 1.3 reconstructed below; (v) SA => exact BSD restriction-family claims and analytic steps remain open. The separate AR corollary on invariant Hilbert-space functionals is not a required new assumption for AH Aplane d=2. The later abc-lean candidate is not an interchangeable source of (iii), see 106.

## 2. Compact pair spaces without an uncountable diagonal

Assume AH A.1(1–3) in its stated normalization for every totally imaginary number field K. Write X(K,p) for all scale-one pairs (v,P) on K with v|p and P obeying SA Def. at 174–185 (products/scalars, integral maps, prescribed soft direct sum, grouping and trivial-factor compatibility on finitely based placed tensors), without imposing domination yet. Let G(K) be the analogous homogeneous trivial-valuation space. Both nonempty by the assumed AH theorem after restriction from completions. Include all real placements, fixing formats and a set of coordinate representatives; zero evaluations fixed at minus infinity. No limit involving varying nonzero coefficients approaching zero is used.

For a fixed nonzero T let m_v=max over its nonzero entries c of log|c|_v (trivial case m=0). Project onto a nonzero entry for P>=m_v. Expand as sum of simple coordinate tensors, form a block direct sum on the sites and fold by the integral 0-1 maps: P<=m_v+W(S)log N for N entries. The interval is finite; for finitely many v above p use common endpoints min_v m_v and max_v m_v+W(S)log N. Scalar evaluation is continuous on the finite discrete place space. The product of these closed compact intervals, with finite place space if needed, is compact by Tychonoff. Every individual algebraic axiom is closed: fixed products and maps involve finitely many evaluated arrays, zero values are fixed, soft direct sums at fixed w are continuous in their nonzero arguments (at w=0 simply max). An integral-map constraint restricted to the clopen component of its relevant place is closed. Positive placement homogeneity likewise is a closed equality for each fixed positive factor. Intersect these constraints to obtain compact spaces.

The wire value is distance times log q by the prescribed direct sum; coincident ends give zero by integral creation/projection at the common point. Multiplication by a dimension-q wire and integral contraction moves one leg, reversibly with a new wire. Thus for a fixed nonzero array with leg dimensions q_i,
    |P(T;x)-P(T;y)| <= sum_i ||x_i-y_i|| log q_i,
uniform in the pair, also for H. A rational-coordinate placement y within eta of every x_i gives error <=eta sum_i log q_i. Since K is countable and there are countably many finite formats and rational placements, these evaluations together with the finite place distinguish all points. The continuous injective map into their countable interval product is a homeomorphism onto its compact image (compact-to-Hausdorff); hence metrizability. This also controls evaluations at placements with coincident legs, which must retain all labels via grouping rather than be discarded. Restriction to a lower number field is continuous on both spaces: evaluation is a coordinate projection and the place restriction is a finite map. All normalizations are retained; nothing requires the restriction maps to be surjective.

Width matches exactly: with g=R n standard planar Gaussian, E R=sqrt(pi/2) and n uniform independent. Hence sqrt(2pi) E max(x·g)=pi E_n max(x·n)=(1/2) integral_0^(2pi) max(x·n) dtheta. In particular a segment gives its length, not twice it. AH scalar and finite-place max operator norm coincide with SA rules; a map at one point is integral iff its largest entry absolute value is <=1. Archimedean direct sum has a different width but is not used as a finite local functional.

## 3. One choice per prime across all fields and tensors

At level K, AH at scale one supplies H_K and laws. For integral T, P_v<=H_K+log F_v<=H_K at finite v. Move finite terms to the other side of the AH product inequality:
    sum_(finite v) n_v (H_K-E P_v) <= sum_(infinite v) n_v(E P_v-H_K)
                                      <= h_infty(T).
All finite-place deficits are nonnegative and the infinite sum is defined by supremum of finite partial sums. Here n_v=[K_v:Q_p]/[K:Q]; for complex v use 2/[K:Q], and the two conjugate embeddings have equal Frobenius norms. The height average is unchanged by extension (every embedding has exactly [L:K] extensions). For nonzero integral T it is nonnegative: any nonzero coefficient's absolute norm is a positive integer, and each Frobenius norm dominates that coefficient. For fixed p form the probability law mu_(K,p) by choosing v with probability n_v and sampling its P. Total probability one follows from the local degree identity, not an arbitrary uniform distribution on places.

Historical verification: A.V. Sutherland, MIT 18.785 Lecture 13 (23 Oct 2017), Theorem 13.5, Cor. 13.6 and Remark 13.20, https://math.mit.edu/classes/18.785/2017fa/LectureNotes13.pdf . The finite separable local decomposition L⊗_K K_w=prod_(v|w)L_v gives sum_(v|w)[L_v:K_w]=[L:K]. Thus sum_(v|w)n_v = [K_w:Q_p]/[K:Q]=n_w. The lecture's product-normalized absolute values absorb degrees; here retain the extending absolute values and weights, not both at once. For weak convergence compare Berkeley 205B Lecture 7, Theorem 7.5 (Portmanteau), https://www.stat.berkeley.edu/users/aldous/205B/chewi_notes.pdf#page=31 ; SA cites Prokhorov §1.5 Thm 1.12. On compact metrizable spaces sequential compactness of probabilities also follows from a countable dense subset of C(X), diagonal extraction of the bounded integrals, uniform approximation and Riesz representation. The positive normalized limit functional on C(X) yields a Borel probability; thus no need for tightness estimates beyond compactness.

Enumerate Qbar and let K_j be nested finite fields containing i and successive elements. First diagonal-extract H_(K_j)|K_i for all i by compact metrizability; their limits are coherent by continuity of restriction. They define one H on Qbar, because each array, map, and axiom uses finitely many coefficients contained together in some field (placements need not be algebraic). For each p push each level-j law onto prod_i X(K_i,p) by restriction for i<=j and append arbitrary fixed pairs for i>j. This is a continuous map on the original pair space, so the padded law is well-defined. Products are compact metrizable; extract a further common subsequence over countably many p using sequential compactness of probabilities. Previously selected H limits are unchanged. For i<k let F_ik be the subset satisfying exact pair restriction from k to i. This is closed (equality in Hausdorff space) and holds with probability one for j>=k. Portmanteau gives limiting probability one on F_ik. A closed full-measure set contains the support: its open complement has zero measure. Hence every point in the support satisfies all compatibility equations. Support has full measure in compact metric spaces (countable base). Coherent families identify with actual pairs over Qbar by evaluation on a sufficiently large field; inverse to projection is continuous because each coordinate evaluation belongs to a finite field. Absolute values on Qbar are similarly defined on finite fields, so multiplication, triangle inequality and normalization hold.

Every finite-field marginal place event is clopen in the product, hence its indicator is continuous. By the local degree identity its expectation is exactly n_w for all sufficiently late j, and stays n_w in the limit, even for a number field not in the chain by restriction from a containing K_i.

For fixed nonzero integral placed T and epsilon>0, eventually H_(K_j)(T)<=H(T)+epsilon; the scale-one laws then have full mass in the closed event P(T)<=H(T)+epsilon. The support of the limit lies in this event. Taking epsilon→0 gives pointwise domination on that support. This argument can be repeated for any T; each resulting closed set contains the *whole same support*, so no invalid uncountable intersection of merely probability-one measurable sets. For finite prime set F, the losses evaluated at T are continuous bounded functions on the pair spaces: by weak convergence and H convergence their finite weighted sum tends to the limit and stays <=h_infty(T). Since limit losses are nonnegative, supremum over finite F gives the all-prime inequality. No equality or convergence rate for the untruncated sum follows: e_j on a countable index set has total mass 1 for every j but coordinatewise tends to 0. If working with a finite F and placements within eta per leg, the deficit changes by at most 2 eta sum_i log q_i per prime (both H and P); total finite-prime bound 2|F| eta sum_i log q_i. This is an explicit placement approximation error, not a uniform rate in fields or primes.

## 4. Scaling and status

For the same support sample define P_lambda(T;x)=lambda P_1(T;x/lambda). Products and maps commute with this change and scalar values become lambda log|c|_v. Since W(S/lambda)=W(S)/lambda, lambda soft_(w/lambda)(a)=soft_w(lambda a) including w=0. The mapping of pair spaces at scale one to scale lambda is a homeomorphism by evaluation and inverse scaling. Therefore supports are images under the same map, not new independently chosen samples. The wire bound and finite nonzero values imply continuity in lambda>0. H homogeneous gives H(T;x)-P_lambda(T;x)=lambda[H(T;x/lambda)-P_1(T;x/lambda)]. Applying the scale-one support and finite-sum inequality at the rescaled positions proves SA 1.3 with exactly lambda h_infty(T), no extra error. This closes the stated topological and normalization implication conditional on AH A.1; it is not the construction of H or proof of AH itself.

## 5. Small exact arithmetic check (not security-related)

Q(i) subset Q(zeta_8), i=zeta_8^2. At odd primes the place residue degrees are the degrees of factors of x^2+1 and x^4+1; Frobenius on primitive eighth roots has order 1 for p=1 mod 8, otherwise 2. At 2 the shifts of both polynomials by 1 are Eisenstein, so each has one place. The following checks the degree weights at small primes and the moving mass caveat using exact rational arithmetic.

```python
from fractions import Fraction as Q
ps=[3,5,7,11,13,17,19,23,29,31,37,41,43]
cases=0
for p in ps:
    parent_roots=[a for a in range(p) if (a*a+1)%p==0]
    child_roots=[a for a in range(p) if (a**4+1)%p==0]
    assert len(parent_roots)==(2 if p%4==1 else 0)
    assert len(child_roots)==(4 if p%8==1 else 0)
    if p%8==1:
        for a in parent_roots:
            assert sum(Q(1,4) for b in child_roots if b*b%p==a)==Q(1,2)
            cases+=1
    elif p%8==5:
        for a in parent_roots:
            assert not any(b*b%p==a for b in range(p))
            assert Q(2,4)==Q(1,2)
            cases+=1
    else:
        roots=[]
        for a in range(p):
            for b in range(p):
                x,y=(a*a-b*b)%p,2*a*b%p
                if (x*x-y*y+1)%p==0 and 2*x*y%p==0:
                    roots.append((a,b))
        assert len(roots)==4 and all(b for a,b in roots)
        assert sum([Q(2,4)]*2)==Q(2,2)
        cases+=1
assert Q(4,4)==Q(2,2); cases+=1
print('exact local marginal checks', cases)
for j in range(1,101):
    d=[int(p==j) for p in range(1,101)]
    assert sum(d)==1 and sum(d[:j-1])==0
print('moving-mass checks',100)
```

Output: exact local marginal checks 20; moving-mass checks 100. All assertions passed, no rounding. These examples check marginal arithmetic and truncation, not actual tensor-law existence. No Lean kernel run, no real targets.

Next: audit the geometric normalization input AH uses from AR/ET (AR flat-law and Gaussian cut formula for finite abelian subgroup codes; AH 1503–1653 and Aheight), connect to the actual planar modular system and compare prior 107 and 014 before any new derivation. Keep unresolved uniform accelerator/cube exclusion obligations explicit. Independent AR seed, AH A.1, ERH and BSD remain unestablished; no decisive global gap proved. No professor decision needed.
