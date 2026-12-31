# Audit 215 — gauge-envelope comparison and boundary rigidity

2026-12-31. Continue audit 214 (31071c6e9d8eeef775044ac0000d56573b461d54) after charter and latest log read. Candidate uploaded OpenAI *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Scope §7.6.4 pp.483–484, with exact degree trimming and quantitative limit hierarchy. Historical baseline through Dec 18 unchanged. r=r_alg>0; λ>0 standard fixed penalty, Φ(C)=inf_F [H(F)+λρ(F,C)²/2]. Ordinary mathematical statements established below; application to candidate flags is conditional.

## 1. Signed cap trimming and discarded output

Let normalized whole degree be w, and normalized subdegree d(U)≤ε for all relevant cuts, with ε≥0. For a flag with scores in [−B−k,B+k], the normalized signed degree by layering is
    D(F)=−(B+k)w + ∫_{−B−k}^{B+k} d(F_s) ds
(interpret as finite sums; endpoint measure zero). Hence H(F)=−D(F)≥−(B+k)(|w|+2ε). On the candidate thin slot the hypotheses §7.5.1 p.450 and §7.6.2 p.481 are precisely that the score cap multiples of w and ε vanish; for fixed standard k the enlarged box also has nonnegative standard height. No lower bound on individual subdegrees is needed for this conclusion.

Let trim clamp all scores to [−B,B]. Then
    D(trim F)−D(F)=∫_{−B−k}^{−B}(w−d(F_s))ds − ∫_B^{B+k} d(F_s)ds
    ≥−k(|w|+2ε).
Therefore H(trim F)≤H(F)+k(|w|+2ε). This includes the bottom constant term (which must not be silently dropped before standard part). Relative to any cap-contained center, trimming contracts RMS by the two-flag law and scalar interval projection. These ordinary signed layering and clipping steps prove the candidate's assertions p.483 provided the actual degree axioms, uniform subdegree upper bound and legal trim exist. They do not prove those hypotheses. In particular, discarding the first bounded-exchange output costs at worst (B+k)(|w|+2ε), not zero before standard part. Combined with audit 214, graph degree d_g normalized by μ and −d_g<δ, the transferred second height is bounded by H(F)+H(B0)+2kδ+o(1) at fixed k after taking relevant standard parts, since whole w is negligible.

## 2. Conditional envelope comparison: explicit error and limit order

Candidate Proposition 6.16 p.373 requires thin slot, independent-of-spectator integral k0 with k0/B_s→z, and asserts for each positive real δ a simultaneously close gauge in d_{1,1}=E min(|score difference|,1) and deep graph with normalized negative degree less than δ. The same proposition gives convergence of pair laws with second moments in each motion family. Its proof §6.3.5 pp.388–389 uses coarse shifts, alignment and (6.9): set τ=Δ small, so at first end u=l/B_s=0 and second l/B_s→u; normalized inverse-marker pole terms bounded by r(τ+|u−l/B_s|/sqrt(s0))²/Δ=O(τ)+o(1) at fixed τ and positive standard s0. Then W=D0+1 fixed by alignment, choose small standard dyadic auxiliary R so R log(2W)/s0 small. These estimates are conditional on Lemma 6.12, (6.9), graph transport, (corrected) pole/degree and commutation; not a proof of those arithmetic facts. Swapping ends uses inverse isomorphism and swap of the two copies of the graph, requiring degree invariance of that swap; it is also available by the candidate claim for either orientation if its quantifiers hold. No uniform control over all unbounded parameters is inferred; only fixed standard centers at a time.

For ordinary laws, weak convergence X_n⇒X and E X_n²→E X²<∞ imply uniform integrability of squares: for fixed K, bounded continuous min(x²,K) has convergent means, so E[(X_n²−K)_+]→E[(X²−K)_+]. Since x² 1_{x²>2K}≤2(x²−K)_+, let K→∞, handling finitely many initial n individually. This proves precisely the tail RMS estimate in the ordinary sequential setting (also at a filter limit using the same truncated moments and iterated limits). Merely bounded second moments are insufficient: X_n=n with prob 1/n², otherwise 0, has weak limit 0 but E X_n²=1. No simultaneous common law of three flags presumed.

Fix corresponding centers C1,C2, and suppose both finite envelopes have arbitrarily accurate capped subbundle recoveries. Pick a near-minimizer F with objective ≤Φ(C1)+η, η>0, choosing actual recovery so height and distance errors o(1) or within η; put D=ρ(F,C1). For arbitrary β>0 choose B in second family of standard height ≤β at finite distance from C2 (candidate takes zero time before insertion, small column c). Let B0 recover B. Let q_k=(E[(|B−C2|−k)_+²])^(1/2), read after prescribed standard parts. For each fixed B,C2, q_k→0 as k→∞ by preceding second-moment argument. By audit 214 clamp C with center B0, RMS contraction and gauge δ, triangle inequality after trimming yield
    ρ(F',C2)≤D+e+o(1), e=2k sqrt(δ)+q_k,
since B0 vs B incurs at most 2ρ(B0,B)=o(1). Height transfer from §1 yields
    Φ(C2) ≤ Φ(C1)+η+β+2kδ+λ(D e+e²/2)
after standard parts (if approximate rather than attained recoveries, absorb their arbitrarily small errors into η,β and e). This is the precise expansion of the squared penalty. For a finite Φ(C1), nonnegative height implies D≤sqrt(2(Φ(C1)+η)/λ); D is bounded independently of the gauge tolerance. For an explicit choice with desired error ξ>0, take η,β≤ξ/4, choose e0>0 small enough λ(D_max e0+e0²/2)≤ξ/4, then fixed B choose k≥1 with q_k≤e0/2, and take δ≤min(ξ/(8k), e0²/(16k²)). No simultaneous k→∞ and δ→0 without rate conditions. Let ξ↓0, conclude Φ(C2)≤Φ(C1), and reverse by the inverse graph. This recovers envelope equality p.484 conditional on Prop.6.16, cap recovery, legal graph exchange, same length normalized metrics, and degree hypotheses. It applies to arbitrary finite competitors, not solely parameter flags; infinite-height competitors never improve a finite envelope.

## 3. Ordinary Moreau envelope convexity and square-root continuity

For a nonnegative function H on a metric space and nonempty finite-score domain of competitors (i.e. at least one finite H), each g_F(C)=sqrt(H(F)+λρ(F,C)²/2) is sqrt(λ/2)-Lipschitz: reverse Euclidean norm triangle inequality for the pair (sqrt(H(F)),sqrt(λ/2)ρ(F,C)), and metric triangle for ρ. Taking infimum over the same set preserves that Lipschitz constant and commutes with square root by monotonicity/continuity. Finite Φ(C) throughout one finite-distance component follows from one finite competitor. No attainment needed. This proves the Lipschitz assertion with coefficient sqrt(λ/2), not λ/2.

When the metric is CAT(0), squared distance is jointly convex on parameterized geodesics by convexity of distance (Bridson–Haefliger II.2.2) and square's nonnegative monotone convexity. If H geodesically convex on a common convex competitor domain, choose ε-minimizers F0,F1 and interpolate them while interpolating centers C0,C1; resulting objective ≤weighted endpoint objectives. Let ε↓0. Thus Φ itself is geodesically convex. These conditions are essential: H nonconvex can give a nonconvex envelope, even in Euclidean space (H finite zero only on two separated points gives squared distance to their union). Candidate Thm.7.29 p.452 purports to give nonnegative convex relaxed height on complete CAT(0) metric components. That assertion and domain convexity are still dependencies, not established by the ordinary argument.

## 4. Fixed first-column rigidity and boundary computation

For a>0,b∈R,t>0 define row form R(a,b,t)=a(x+(b/a)y)²+t y², matrix [[a,b],[b,b²/a+t]]. All such SPD matrices have first column (a,b), det=a t. Congruence by the fixed invertible shear sends the entire line to diag(a,t). Hence relative eigenvalues for t,t' are 1 and t'/t, and affine-invariant row distance is |log t−log t'|. With column form cI held fixed, its contribution is zero. By Prop.6.16 isometry the centers along log t then trace a full geodesic line, assuming all positive real parameters available in same component, not merely a compact interval.

For any row SPD write uniquely hx²+v(y+θx)² with v=R_22>0, θ=b/v, h=a−b²/v>0. Gauge equivalence with insertion z=θ leaves time zero before insertion. By §7.6.1 scalar placement bound H≤rhc and §7.6.2 height increment rcvθ², taking center itself yields Φ≤rc(h+vθ²)=rca. For fixed a,b,c this is an upper bound independent of log t. A finite convex function on all R bounded above must be constant: unequal values give nonzero secant slope, and extrapolation in the sign direction gives unboundedness. Thus envelope independent of t, i.e. of determinant at fixed first column. The global-in-log-t domain is essential; x↦x² is convex bounded on any finite interval but not constant there. No assertion about changing c follows from this argument.

Let Ψ(a,b) denote this envelope with c,λ fixed. Evaluate along continuous section R(a,b,1); by square-root Lipschitz and isometry, Ψ continuous for a>0. For b≠0 set θ=a/b, v=b²/a (valid negative θ when b<0). Row hx²+v(y+θx)² has first column (a+h,b), determinant hv>0. By gauge equality at z=θ it has envelope for constant insertion on unsheared h,v,c. As h↓0 the boundary assertion of Cor.7.32 (audit 213) gives L_λ(rcvθ²)=L_λ(rca). By determinant independence Ψ(a+h,b) has that limit, so continuity yields Ψ(a,b)=L_λ(rca). b=0 follows by b→0 with fixed a>0,c,λ. Crucially this never takes a metric limit of singular row matrices (their log determinants tend to −∞); continuity is used only in the nonsingular section t=1. It also avoids any uniform estimate in θ as b→0: first establish equality at each b≠0, then use continuity on section.

Quantitative ordinary section error: for A=R(a,b,1), A_h=R(a+h,b,1) (h≥0), E=A_h−A is diagonal with entries h, −b²h/[a(a+h)]. Thus ||E||op≤h max(1,b²/a²), and λ_min(A)≥det A/Tr A=a/Tr A. Set K=max(1,b²/a²) Tr A/a; relative matrix differs from I by norm at most hK. If hK≤1/2, its log eigenvalues have abs ≤2hK, so row distance ≤2sqrt(2)hK and |sqrt Ψ(a+h,b)−sqrt Ψ(a,b)|≤2sqrt(λ)hK. This is independent of the unknown boundary convergence rate of shifted heights. Overall formula Φ=L_λ(rc(h+vθ²)) for thin slot is conditionally reconstructed, not independently confirmed in the manuscript's category. No new claim that the width-transfer argument of §7.6.5 holds.

## 5. Historical literature and candidate dependencies

M.R. Bridson and A. Haefliger, *Metric Spaces of Non-Positive Curvature* (1999), II.2 Proposition 2.2 p.176, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf — checked joint metric convexity hypotheses. P. Billingsley, *Convergence of Probability Measures*, 2nd ed. 1999, §3 Thms.3.5–3.6 pp.31–32, https://www.ceremade.dauphine.fr/~bouchard/pdf/Billi.pdf — checked weak convergence/UI and nonnegative expectation convergence criteria; explicit truncation proof here. X. Pennec, July 2019 lecture *Current issues in statistical analysis on manifolds for computational anatomy*, slide 22, https://gretsi.fr/data/peyresq/2019/cours-3.2.pdf — congruence-invariant SPD metric and log relative formula checked; ordinary metric only. These precede Dec 19 2026. New candidate dependencies Prop.6.16, §6.3.5, Thm.7.29, Cor.7.32 read directly as above; [34] generalized category and [36] referenced prime count are still not established. No unverified premise asserted as a theorem.

## 6. Reproducible exact finite evidence

Python 3 Fraction; 336 generalized eigenvalue identities on determinant lines (characteristic roots 1,u/t via trace and determinant), 105 first-column perturbation Loewner bounds and nonsingular boundary parametrizations, 85,750 signed cap-degree identities and bounds (all rank-three integer component degrees −2..2, scores −3..3, caps 1,2), 108 squared-penalty expansions. Total 86,299 passed, exact rational, no floating errors or Lean run. These toy ordinary calculations do not test candidate arithmetic realizations; no cryptographic objects.

```python
from fractions import Fraction as F
from itertools import product
def mat(a,b,t):return ((a,b),(b,b*b/a+t))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def tr(A):return A[0][0]+A[1][1]
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A):
    d=det(A)
    return ((A[1][1]/d,-A[0][1]/d),(-A[1][0]/d,A[0][0]/d))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def scale(s,A):return tuple(tuple(s*x for x in row) for row in A)
def psd(A):return A[0][0]>=0 and A[1][1]>=0 and det(A)>=0 and A[0][1]==A[1][0]
nline=nbound=0
for a,b,t,u in product(map(F,(1,2,3)),map(F,(-3,-2,-1,0,1,2,3)),(F(1,4),F(1),F(2),F(5)),(F(1,4),F(1),F(2),F(5))):
    A,B=mat(a,b,t),mat(a,b,u)
    R=mul(inv(A),B)
    assert det(A)==a*t and tr(R)==1+u/t and det(R)==u/t
    nline+=1
for a,b,h in product(map(F,(1,2,3)),map(F,(-3,-2,-1,0,1,2,3)),(F(1,1000),F(1,100),F(1,10),F(1),F(3))):
    A,B=mat(a,b,F(1)),mat(a+h,b,F(1))
    E=sub(B,A)
    L=max(F(1),b*b/(a*a))*tr(A)/a
    q=h*L
    assert psd(sub(scale(q,A),E)) and psd(sub(scale(q,A),scale(-1,E)))
    if b:
        theta=a/b; v=b*b/a
        assert h+v*theta*theta==a+h and v*theta==b and det(((h+v*theta*theta,v*theta),(v*theta,v)))==h*v
    nbound+=1
# Discrete flag degree with unit-width score steps. Verify exact cap clipping formula
# for additive toy degree (integer contributions, with all upper degrees bounded by eps).
nclip=0
for weights in product(range(-2,3),repeat=3):
    w=sum(weights)
    for s in product(range(-3,4),repeat=3):
        # actual max of normalized subdegrees over this chain, including full and empty cuts
        eps=max(0,w,*[sum(d for d,x in zip(weights,s) if x>=t) for t in range(-3,5)])
        for cap in (1,2):
            k=3-cap; clipped=tuple(max(-cap,min(cap,x)) for x in s)
            old=sum(d*x for d,x in zip(weights,s)); new=sum(d*x for d,x in zip(weights,clipped))
            assert old-new<=k*(2*eps+abs(w))
            assert -old>=-3*(abs(w)+2*eps)
            # compare literal signed gain to layer expressions (strict endpoints irrelevant for integrals)
            gain=sum(w-sum(d for d,x in zip(weights,s) if x>=t) for t in range(-2,-cap+1))-sum(sum(d for d,x in zip(weights,s) if x>=t) for t in range(cap+1,4))
            assert new-old==gain
            nclip+=1
# Penalty-transfer expansion with rational distances/error budget and finite nonnegative heights.
npen=0
for lam,D,e,eta,beta in product((F(1,2),F(1),F(3)),(F(0),F(1,3),F(2)),(F(0),F(1,8),F(1)),(F(0),F(1,5)),(F(0),F(1,7))):
    H=F(3); E1=H+lam*D*D/2
    E2=H+eta+beta+lam*(D+e)**2/2
    assert E2-E1==eta+beta+lam*(D*e+e*e/2)
    npen+=1
print("line eigenvalue identities",nline,"boundary Loewner bounds",nbound,"cap degree identities",nclip,"penalty expansions",npen,"total",nline+nbound+nclip+npen)
```

## 7. Disposition

Ordinary clipping bounds, tail/UI criterion, explicit envelope-transfer errors, square-root Lipschitz and convexity, determinant-line rigidity and quantitative nonsingular section continuity established. Conditional §7.6.4 complete assuming the stated gauge, recovery, CAT(0), height and boundary inputs. Next §7.6.5 pp.484–486: verify scalar stationary value at X_v,Y_v, width-additivity, grid rounding, perturbed supermodular cut optimizer uniqueness and deep compatibility. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global contradiction.
