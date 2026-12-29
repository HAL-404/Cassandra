# Audit 152 — proximal contraction and absorbing boundaries

Date: 2026-12-28 (Central). Continues audit 151. Historical baseline through Dec.18 remains separate; post-cutoff manuscripts are candidate claims.

## Source anchors

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §3.6.2.6 pp.83–84, Definitions 3.55–3.60 pp.74–75. Recomputed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, pinned public commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L38922), freshly checked lines 38922–38989 (projection/kernel, grading, marginals and joint upper tails), 11949–12016 (CAT(0), four-point and interpolation). Underlying legal model remains a conditional dependency.
- Pre-cutoff comparator: K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Mathematics 338 (2003), 357–390, Thm.6.3, electronic p.25 [PDF](https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf#page=25). Global NPC space barycenter contracts Wasserstein-1 on finite-first-moment probability laws. This is the zero-loss analogue, not a source for arbitrary word losses or their internal existence.
- Pre-cutoff comparator: Grinstead and Snell, *Introduction to Probability*, 2nd revised ed. (1997), §11.2, Thms.11.4–11.5, [chapter PDF](https://natanaso.github.io/ece276b2020/ref/Grinstead-Snell-Ch11.pdf#page=16), [online exposition](https://stats.libretexts.org/Bookshelves/Probability_Theory/Introductory_Probability_%28Grinstead_and_Snell%29/11%3A_Markov_Chains/11.02%3A_Absorbing_Markov_Chains). For finite absorbing chain the transient block Q satisfies N=(I−Q)^−1=ΣQ^k, expected absorption times τ=N1. This classical comparison is not an internal legal execution theorem.

## 1. Two metric contractions

Assume scores and laws legal in the sense of the manuscript, fixed common word loss L, strong objective gap from audit 150, actual minimizers from the conditional construction in audit 151, and compatible common score bounds (or unrestricted minimization). Given a coupling of Y,Y', let X=P(Y), X'=P(Y'), and D0=D(X,X'). Take X' and X respectively as competitors, and add their gap bounds. The identical loss cancels:
D0² ≤ (1/2)E[D(X',Y)²+D(X,Y')²−D(X,Y)²−D(X',Y')²] ≤ D0 E D(Y,Y').
The latter is the four-point estimate with sign as displayed, not a bilinear assumption on the entire flag cone. If D0=0 conclusion immediate; otherwise divide. Thus D0≤E D(Y,Y')≤sqrt(E D(Y,Y')²). The stronger mean-distance bound is essential for Markov updates below. For approximate minimizers A,A' with objective errors δ,δ' relative to exact minima, the gap gives D(A,X)≤sqrt(2δ), so
D(A,A')≤E D(Y,Y')+sqrt(2δ)+sqrt(2δ').
This uses exact minimizers in the same metric space, not arbitrary approximate objectives at unrelated residue scales.

For mean preservation, translation by u leaves each word cost unchanged, because both amplifications translate equally. The distance formula yields J(X+u)−J(X)=u(m(X)−E m(Y))+u²/2. Taking u=−(m(X)−Em(Y)) forces mean equality by minimality. This competitor has moderate scores when the mean has moderate size, and need not stay in the original box. The compatible-offset clipping result of audit 150 and unrestricted minimization justify it. If only fixed-box minimization with an arbitrary loss is available, equality is false (e.g. box [0,1], loss −2x, input 0, minimizer 1).

For ordered coupled laws Y≤Y', apply pair submodularity of squared D (not D itself) and word loss to the meet/join of the pair of minimizer/input states. The unchanged inputs are ordered, so J_Y(X∧X')+J_Y'(X∨X')≤J_Y(X)+J_Y'(X'). Both summands separately at least their original minimum; both therefore attain it. Uniqueness yields X≤X'. For general coupling apply this result to the meet/join laws: P(Y∧Y')≤X∧X'≤X∨X'≤P(Y∨Y'). Mean monotonicity and the modular identity D1(A,B)=m(A∨B)−m(A∧B) then imply
D1(X,X')≤E D1(Y,Y').
All expectations use the given coupling; taking infimum is permitted only over admissible couplings. On common score boxes D1≤D and D²≤b D1. No unbounded L1-to-L2 implication.

## 2. Packing and mutuality

Take fresh equally normalized blocks with same loss and a common input-index law. Packing preserves distances squared, mean scores and each word cost by averaging block contributions: the word acts on its own position coordinate, its carrier identity preserves the new blocks, and the offsets/shifts act identically on each new block. Hence the pack of block minima attains the mean of minima. For arbitrary larger state A, grade along balanced lane splits. For every input law atom, [34] 38922–38989 implies weighted mean squared costs decrease (marginal preservation by exact sequence, increased joint upper tails by projection inclusion, negative cost mixed differences). For each word the same applies to its transported input and output flags with D1. The block projection and kernel commute with shifts, translations, word-position packing and transport because the transport is block-diagonal with respect to the fresh split. This requires fixed common rounded score and offset lists throughout; changing them at each level adds errors and does not give exact commutation. Grade at Deep, telescope level weights as audit 151, pass uniformly to s. The mean cost of graded A is at least the mean of block minima. Thus the packed minimum is global, and equality as a state follows by uniqueness. Imported prerequisites include jointly legal grading, packing, legal cuts for the entire tree and comparison of normalizations; these cannot be inferred solely from the variational inequalities.

A map T that bijectively preserves the objective after transforming input laws sends the minimizer to the new minimizer, by uniqueness. Common translations, commuting label permutations, common budget carrier automorphisms have this property when their stated commutation and legal inverse hold. For a second word whose shifts commute with all first-loss shifts, form its two amplified flags from the first minimizer. Packing and equivariance (including transport on the fresh carrier, acting identically in each first-loss position) identify both flags with minimizers of the same amplified first loss for the two transformed laws. Coupling by the original common sample yields by D1 contraction that half their distance, the second word cost, is ≤ the average second word cost at inputs. Add nonnegative coefficients. This is mutuality, not a generic statement for incompatible losses.

Necessity of commutation: ordinary three-label real score model with equal weights, first loss the swap (1,2) word cost |x1−x2|/3, second loss swap (2,3), singleton input (0,2,2), zero offsets. Minimizing |x1−x2|/3 + Σ(x_i−y_i)²/6 gives (1,1,2) (first two coordinates by soft threshold, third unchanged). Second cost increases from 0 to 1/3. Both words have compatible zero offsets but shifts do not commute. Thus removing commutation would produce a false theorem; this is not a counterexample to the actual source.

## 3. Absorbing boundary and robust alternative

Let Q=P0 be the substochastic nonterminal block; all rows nonnegative with sum ≤1, with a finite nonnegative legal expected absorption vector τ satisfying τ=1+Qτ. In particular τ≥1 at nonterminals. Prescribe fixed terminal data in a common invariant score box of diameter b; define simultaneous update F using vertex-specific losses, unchanged from step to step. For any states U,V sharing boundary, D(F(U)_v,F(V)_v)≤(Qd)(v), with d(v)=D(U_v,V_v), by coupling with same successor. Thus d_j=D(U_{j+1},U_j) satisfies d0≤b1, d_(j+1)≤Qd_j. Unrolling internally by weighting each inequality with the corresponding marginal from the initial vertex and summing cancels intervening terms, giving d_j≤bQ^j1. Q^k1(v)=Pr_v(absorption time>k) and τ≥Σ_{k=0}^j Q^k1≥(j+1)Q^j1, the latter by Q1≤1. Consequently d_(T−1)≤bτ/T. With uniformly s-moderate b,τ and T Tiny exceeding every standard power of s, this vanishes through s. Source pp.84 uses the weaker τ/(T−1). Need T>1 and true legal arrays, not external induction at infinite depth.

At scale T use a further Tiny scale for proximal computations; retain the same legal representatives when coarsening. Since F is nonexpansive on the common box in sup metric by Q1≤1, the last output U_T differs negligibly at s from F(U_T) (compare F(U_(T−1))=U_T and F(U_T)). Equivalently use same objective comparison representatives and continuity, as manuscript does. This proves existence at s **conditional on the entire legal execution**. It does not construct the actual nonstandard flag spaces.

Stronger perturbation lemma: if d≥0, e≥0, d≤Qd+e1, then d≤eτ. Indeed let M=max_v d(v)/τ(v), using a legal maximum in the residue; d≤Mτ implies d≤M(τ−1)+e1. At a maximizing vertex Mτ≤Mτ−M+e, hence M≤e. If there are no nonterminals the statement is vacuous. At e=0 this yields uniqueness; source uses denominator 1+τ and reaches the same result. For a nonconstant error vector r≥0, d≤Qd+r yields d≤Nr in an ordinary finite absorbing chain by Neumann series, or by comparison with h=Nr≥0 and maximum principle for positive part of d−h. For finite horizon with uniform per-step error ε, d_(j+1)≤Qd_j+ε1 gives
d_j≤b Q^j1+ε Σ_(k=0)^(j−1) Q^k1≤b Q^j1+ετ.
The iterated bound is an internal marginal telescope, not an assumption of arbitrary external induction. This is a quantitative check for rounding/approximate gates: if ε is s-negligible and τ uniformly s-moderate, the additive term vanishes, independent of the count T. If each computed gate is within ρ of its exact update, consecutive computed iterates obey the same estimate with ε=2ρ, by two triangle terms. At the end residual is ≤d_(T−1)+ρ (or Qd_(T−1)+ρ in the sup bound); if comparing to an existing exact solution, directly apply d≤Qd+ρ1. Important: all errors must be jointly uniformly bounded and actual τ must be represented at the scale used. A pointwise error assertion alone is insufficient.

Sharpness: single nonterminal with self-loop q in [0,1), terminal 0, scalar F(x)=qx (zero loss), τ=1/(1−q); approximate state x=e/(1−q) has residual e and distance eτ, equality (choose e small enough for box). With q=1, no absorption, every constant state is a fixed point and boundary need not determine it. Mere positive probability of absorption without a uniform moderate upper bound does not ensure the asserted superpower-time error in the residue.

Alternative classical proof: with finite nonterminals and complete closed invariant score spaces, weighted sup metric ||d||_τ=max d/τ gives ||F(U)−F(V)||_τ≤(1−1/τ_max)||d||_τ, since Qτ=τ−1. Banach fixed point theorem then gives existence and uniqueness; also explains error accumulation. No claim that the manuscript's legal state space has this completeness. The finite legal iteration avoids it. Scalar stability follows conditionally: if each generator acts equivariantly, legally and fixes boundary, transformed solution has same boundary and equations, so uniqueness gives invariance. Stability at a single Prox follows by the identical uniqueness argument for minimizers. The passage to arbitrary matrices is a separate next obligation.

## 4. Exact finite controls

Python standard library only. Two-label model L=λ|x1−x2|/2; this is the swap word cost times 2λ. With equal two-atom law, objective uses the mean of inputs, and minimizing in mean/difference coordinates soft-thresholds difference coordinate at λ. Rational comparison for the D contraction: 4D_out²≤A+B+2sqrt(AB); if z=4D_out²−A−B>0 compare z²≤4AB, avoiding floating square roots. For Q, grid entries multiples of 1/4 with row sum≤1; positive determinant of I−Q identifies the 180 transient cases here (inverse nonnegative). Exact rational recurrence checks include survival, fundamental matrix identity, sharp residual bound and uniform per-step perturbations. Counters count cases, not individual assertions. No cryptographic targets or nonstandard category simulation.

```python
from fractions import Fraction as F
from itertools import product
grid=list(product(map(F,range(-2,3)),repeat=2))
def prox(a,b,lam):
    u,v=((a[i]+b[i])/2 for i in range(2))
    m=(u+v)/2;h=(u-v)/2
    w=max(F(0),abs(h)-lam)*(1 if h>=0 else -1)
    return m+w,m-w
def d2(a,b):return sum((x-y)**2 for x,y in zip(a,b))/2
def d1(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2
def le(a,b):return all(x<=y for x,y in zip(a,b))
counts=[0,0,0,0,0]
# deterministic two-label prox and coupled two-atom laws
small=list(product(map(F,range(-1,2)),repeat=2))
for lam in map(F,(0,1,2)):
    for a,b,c,d in product(small,repeat=4):
        x=prox(a,b,lam);y=prox(c,d,lam)
        A=d2(a,c);B=d2(b,d);Z=d2(x,y)
        z=4*Z-A-B
        assert z<=0 or z*z<=4*A*B
        assert d1(x,y)<=(d1(a,c)+d1(b,d))/2
        assert sum(x)==(sum(a)+sum(b))/2
        if le(a,c) and le(b,d):assert le(x,y)
        counts[0]+=1
    for a,b in product(grid,repeat=2):
        x=prox(a,a,lam)
        J=lambda q:lam*abs(q[0]-q[1])/2+d2(q,a)/2
        assert J(b)-J(x)>=d2(b,x)/2
        counts[1]+=1
# finite rational substochastic two-state chains
rows=[(F(a,4),F(b,4)) for a in range(5) for b in range(5-a)]
one=(F(1),F(1))
def mv(Q,v):return tuple(sum(x*y for x,y in zip(r,v)) for r in Q)
for (a,b),(c,d) in product(rows,repeat=2):
    Q=((a,b),(c,d));det=(1-a)*(1-d)-b*c
    if det<=0:continue
    N=(((1-d)/det,b/det),(c/det,(1-a)/det))
    tau=mv(N,one)
    assert all(t>=1 for t in tau)
    assert tau==tuple(1+x for x in mv(Q,tau))
    q=one;s=(F(0),F(0))
    for k in range(13):
        assert all((k+1)*x<=t for x,t in zip(q,tau))
        assert tuple(t-u for t,u in zip(tau,s))==mv(N,q)
        s=tuple(x+y for x,y in zip(s,q));q=mv(Q,q)
        counts[2]+=1
    for e in product((F(0),F(1,4),F(1)),repeat=2):
        z=mv(N,e)
        assert z==tuple(x+y for x,y in zip(mv(Q,z),e))
        assert all(x<=max(e)*t for x,t in zip(z,tau))
        counts[3]+=1
    eps=F(1,4);z=one;q=one;s=(F(0),F(0))
    for k in range(13):
        assert z==tuple(x+eps*y for x,y in zip(q,s))
        assert all(x<=y+eps*t for x,y,t in zip(z,q,tau))
        z=tuple(x+eps for x in mv(Q,z))
        s=tuple(x+y for x,y in zip(s,q));q=mv(Q,q)
        counts[4]+=1
print(counts,sum(counts))
```

Observed (exit 0): [19683, 1875, 2340, 1620, 2340] 27858. Respectively: coupled two-atom laws (D and D1, mean, order), deterministic gap inequalities, survival/fundamental matrix cases, residual cases, perturbed recurrence cases. Zero numerical rounding error; no Lean run.

## Disposition / next task

Verified conditional two-metric contractions, order/mean, packing and mutuality with commuting transformations; gave noncommuting counterexample. Reconstructed absorbing boundary comparison, strengthened explicit uniform residual bound and derived classical weighted contraction alternative. Legal existence and scalar action assumptions remain imported, not independently verified. Next BSD §3.6.2.7–8 pp.84 onward: primitive element grid, scalar-to-matrix invariance (label varying), bit budgets, then return from repeated positions. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No changes to other repositories, spending or public publication.
