# Audit 192 — Crossing layers and matched-band transfer

2026-12-30 (Central). Continuation of Audit 191. Read charter, current research log and previous audit. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, printed pp.414–416, end of §6.5.3; Definition 6.7 and Theorem 6.8(3) pp.356–358, Lemma 6.50 and §6.4.1 pp.397–399. SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465` rechecked. Historical baseline untouched. Local arguments are conditional on the earlier legal category, tangent charts and motion realization, except for the explicitly algebraic/probability implications below.

## 1. Application of the two-filtration rule (pp.414–415)

Use Audit 191's cut-lifting result for all fixed positive fractional exponents, plus Audit 190's chart law and Audit 191's node reweighting. For a node with full exponents A,B write P_a=kernel of reduction of A to fraction a, K_b=kernel of reduction of B to fraction b (0≤a,b≤1). With lengths in the chosen strictification, ambient quotient by P_a+K_b is precisely the node with both exponents lowered. For a base cut F, the cut kernel-sum equality is
F∩(P_a+K_b)=(F∩P_a)+(F∩K_b).
It follows from Audit 191 §3 applied to the common presenting cut and passed to the quotient by the upper-order kernels. This equality is equivalent to q(P_a∩F)=qP_a∩qF for q modulo K_b: the right intersection is q(F∩(P_a+K_b)), and applying q to the equality gives the desired image. Conversely equality of those images lets every element in F∩(P_a+K_b) be corrected by an element of F∩P_a, with difference in F∩K_b. This is the exact base-cut condition of Lemma 6.50, not just equality of dimensions of the quotients. On a long A-bar projecting to the node, the same cut condition uses the kernel of imposing B; Audit 191's layer epi gives the requisite equality. At exponent zero the quotient is zero and the step is trivial; a normalized chart is required only on positive fractions.

Motion units preserve both exponent kernels. By (6.13), lowering one exponent to a multiplies mass by a; normalized W law is unchanged by Audit 191 §4 (also on subarcs). On a single bar this law is unchanged by dimension independence (Audit 190). Chart trace additivity on a compatible kernel therefore gives suffix pairing (1−a)E f for all velocity labels f, i.e. Definition 6.47. After lowering B, the same argument applies to the projected A suffixes: all quotients of positive fractions have proportional length and identical normalized W law. Lemma 6.50 thus has its specific hypotheses satisfied *conditional on those earlier proofs*. Its proof was reconstructed in Audit 183: nonnegative integrated intersection deficit, concave on the full base velocity L2 vector space, vanishes at zero by the displayed base-cut equality; evaluating at f and −f forces zero. This argument would not work on just the monotone first-layer cone. Lemma 6.50 applies on the base vector space and extends to finite splices by projection preserving sums, then to the layer chart by UI and the bounded quotient norm. We do not invoke concavity on the cone.

In particular, for every 0<b≤1, projection of a first-layer label f(W,ξ) has ambient relative trace b E f. Subtracting from total trace gives (1−b)E f on the second suffix; hence that suffix defines a uniform layer on the first-layer chart. The second splice construction and closure from Audit 183 now give product measure ν_W⊗Leb[0,1]⊗Leb[0,1]. The charts agree on the individual labels because a splice of a constant section in the extra coordinate does nothing. This proves conditional independence rather than inferring it from uniform marginals. On every subarc I the normalized product law has the same uniform factors; by the finite measure uniqueness theorem on generating rectangles and then monotone limits, one may use the joint frequency/velocity measure (d(r)dlog r normalized, with kernel of Audit 190) in place of ν_W. Thus the two layers are independent of frequency and velocity jointly. In particular the *two velocities themselves need not be independent*: both are evaluations of the same W with recurrence (2.2).

For finite equal jitter sectors, require genuine simultaneous direct summands of the flags, suffixes and quotient diagrams, with motion action and base invariant under permutations of that idle coordinate. Such permutations transport the chart and yield identical normalized laws; sector masses give uniform discrete weights. Consistent refinement and density of finite dyadic simple functions in L2 (Audit 183) add a single independent U[-1,1] variable. Both runs use the same spectator index and marker, so this is one shared jitter variable, not two independent uniforms. The projection, sector-splitting, and fixed base/filter requirements are essential; an equality of just scalar marginals would not justify this construction.

## 2. Transfer from original slot chart to long bar, crossing normalization

At fixed ε and finite sectors, use the specialization/reduction maps and hinge contraction claimed by [34]. The motion line specializes to the line with the same velocity law, hence (by the trace-pairing and restriction rules of §6.4.1) the induced flat reads the same labels. Suffixes and their intersections with base cuts specialize: the kernel of the lower-exponent projection specializes onto the corresponding kernel by the claimed compatible grading, and comparison of lengths forces equality in strictification. This uses actual commuting restriction maps and matching cut lengths, not a general assertion that reduction preserves arbitrary intersections.

For a positive step of amplitude c, upper cut at t of F+c1_P is F(t)+(P∩F(t−c)), with F(t)⊆F(t−c). The intersection of the two summands is F(t)∩P. Thus its length is ℓ(F(t))+ℓ(P∩F(t−c))−ℓ(P∩F(t)). When these three cuts specialize compatibly with lengths (in the normalized units), the specialization contains the indicated join and has exactly its length; faithful length gives equality. This is the mechanism on the base-relative step generators. Extend to the layer chart using monotonicity and relative trace as in Audit 183, not an unjustified homomorphism of the whole flag lattice. The same argument applies separately on each integral sector. Fixed finite positive steps suffice before limits. At crossings, equal phase uniqueness from Audit 190 identifies separate and fixed motion axes with the same W. The conversion from U_j to V_j and to score units (6.3) is V_j=sqrt(S/s_j)U_j=sqrt(S)W(π^j), where S is the band midpoint, U_j=sqrt(s_j)W(π^j), and (6.3) has denominator N sqrt(S).

For distinct stations with s_high/s_low=p^k, k≥1, density (6.13) divided by tt' and multiplied by sqrt(s_low s_high) is exactly (log p)p^(−k/2), with no further multiplicity per place once weights n_v sum to one. The score sign and factor from Q=−X/2 must be kept distinct from the density. The node occupies a strictly positive fraction of a bar of fixed tangent depth εh, since the ratio is avg d/h with d=t' log(p)/s_high, t'/ε>0. Quotient and restriction contract unnormalized squared hinges; normalized RMS amplification at this fixed setup is at most the reciprocal square root of that fraction (and the stipulated reduction bound). Prefix compatibility factors through this fixed depth even if the original bar is longer. Therefore previously established o(δ) replacement errors in a run vanish after tangent-scale projection at each fixed additional index. No assertion of uniform constants as the digit thickness tends to zero is needed or made. Removing the common marker is conditional on the claimed common motion representation and compatible integral projections.

## 3. Independent matched suffix discrepancy estimate (pp.415–416)

Write Lp=log p; positive w_1=w, w_2=w/p²; frequencies s_2=s_1/p². For a fixed matched arc let log length L and S_i=max s_i. Put t_i/ε=w_i, digit thickness t'/ε=γ/Lp, common depth h=εH in standard part at fixed additional index. Definition 6.7 chooses rational H below min_i (w_i Lp−γ)/S_i, with relative deficit η tending uniformly to zero. Require 0<γ<w Lp/p². Define g=p²γ/(w Lp). The min is the second band's bound, so H=(1−η)(w Lp−p²γ)/S_1, where η includes rational rounding. For each side the pointwise rectangle/node mass ratio is
R_i(s)=H s/(w_i Lp),   1≥R_i(s)≥(1−η)(1−g)e^(−L).
Use strict positive slack and take mesh n→appropriate inner limit first with gamma, eta, bin and arc data fixed. The station-digit node maps onto this rectangle by the binomial expansion from Audit 188, since H S_i<w_i Lp−γ. The ratio of total masses R is a weighted average of R_i(s) under the node law, so obeys the same bounds. All denominators positive. This provides a quantitative near-isometry-of-mass estimate; it does not assert the projection is an isomorphism at finite γ.

For a station suffix starting at fraction a∈[0,1], projection to a horizontal prefix of fraction b factors through the lowered exponent if b H S_i < a w_i Lp−γ (same expansion for the lowered tag). With r_i=H S_i/(w_i Lp)≤1 and g_i=γ/(w_i Lp)≤g, choose b rational just below min(a,(a−g_i)/r_i), clipped at zero. If a≤g_i choose b=0, with zero prefix requiring no strict inequality. Otherwise choose b≥max(0,min(a,(a−g_i)/r_i)−κ) for arbitrarily small κ>0. Then 0≤a−b≤g+κ, since (a−g_i)/r_i≥a−g_i whenever numerator nonnegative. At a=1 projected suffix is zero, but the same bound still holds. Rounding at fixed positive b and strict slack is covered by the exact order margins in Audit 188; no uniform finite-n choice for continuum a is needed, only finite bin fractions at each index.

**Length lemma:** let q:E→Q be epi of ambient lengths M,N=RM, kernel K=(1−R)M. Let P have length (1−a)M and let H_a be the horizontal suffix of length (1−a)N; suppose qP and H_a are contained in H_b of length (1−b)N, b≤a. Then
D(qP,H_a)=ℓ(qP+H_a)−ℓ(qP∩H_a)
=2ℓ(qP+H_a)−ℓ(qP)−ℓ(H_a)
≤2(a−b)N+aK,
using ℓ(qP)≥(1−a)M−K. Hence normalized discrepancy at most 2(g+κ)+a(1−R)/R, uniformly bounded by 2(g+κ)+(1−R_min)/R_min, R_min=(1−η)(1−g)e^(−L). This algebraic implication does not require independence of the filtrations, equal shape of suffixes, or subobjects being coordinate subspaces.

## 4. Independent step-projection and replacement bounds

In an ordinary finite-length flag category with pair apartments (and hence pair score laws), for c≥0 let T_P(F)=F+c1_P by the upper cut formula in §2. Let q be epi, K its kernel, and assume trace decomposition Tr F=Tr(F|K)+Tr(qF) in unnormalized units. The inequalities
qF ≤ qT_P(F) ≤ T_{qP}(qF) ≤ qF+c
follow directly from q preserving sums but not necessarily meets. The middle trace difference is nonnegative. Tr T_P(F)−Tr F=cℓ(P); the change in restricted trace is between 0 and cℓ(K) by monotonicity and translation. Meanwhile Tr T_{qP}(qF)−Tr qF=cℓ(qP)≤cℓ(P). Subtracting gives middle trace difference ≤cℓ(K), even ≤c(ℓ(K)−ℓ(P∩K)). Middle flags are ordered and satisfy a cutwise shift bound c, so their pair score difference belongs to [0,c]. Thus unnormalized squared RMS distance ≤c times trace difference ≤c²ℓ(K); normalized RMS on Q ≤c sqrt((1−R)/R).

No general exact commutation here: in F₂³ take lines F=<e1> (binary flag with score 1), P=<e2>, K=<e1+e2>. On Q the two projected lines coincide but their original intersection was zero. Adding before projection gives score 1 on the common line, adding after gives 2, and squared unnormalized distance is 1. The bound correctly permits this discrepancy; a proof that dropped projection loss would be false.

When replacing P by R' on the same object, fixed-flag addition contracts squared hinges by the monotone trace-translation proof in [34] 12448–12595; hence d2(T_P(F),T_{R'}(F))≤c d2(1_P,1_R')=c sqrt(D(P,R')/N). One may use addition of F as the *fixed flag* here (commutative apartment-defined addition; no associativity assumed). Combine with §3, and telescope a succession of positive steps by contraction. If A=sum of the amplitudes, the total projected transfer error ≤
A [sqrt((1−R_min)/R_min)+sqrt(2(g+κ)+(1−R_min)/R_min)].
In (6.3) the total amplitude of the layer term is A=2 C0 j/(K' N sqrt(S)) in score/ε units (j is main register index); with m bins midpoint staircase has jumps A/m and total ≤A. The staircase approximation error to the original increasing linear label is ≤A/(2m) pointwise on [0,1]. Constant part commutes with projection; the non-layer label reads the same W,u as proved conditionally by chart transfer. One must fix the staircase and transfer diagram before the mesh/tangent limits; the bound is independent of m once it is constructed, and κ can tend to zero with the outer index. This avoids multiplying an unquantified per-step error by an increasing bin count.

## 5. Shared layer, measure and interpolation (conditional completion of Theorem 6.8(3) matched part)

The common rectangle has uniform horizontal layer by length grading and dimension-invariant W law, with same jitter labels by the spectator splitting. Its equal bins give the same bin midpoint on both runs; the matched side's original exponent-layer steps have just been replaced by horizontal steps with error tending uniformly to zero. Grading contracts aggregate squared distances, so the same error applies to the mixture over bins and arcs. Within each arc log frequency is uniform by the rectangle law; arcs weighted by h t' have density proportional to reciprocal frequency in the short-arc limit, because H is a constant on each arc approximating w_i Lp/s_i uniformly relatively. More explicitly, normalize each ideal arc measure with density w_i Lp/s_i; actual density H divided by this is in [R_min,1], so total variation after normalization is at most 1/R_min−1 (and the factor t' is common). This shows the claimed weights rather than assuming equal log-arc weights. Same law on the two matched sides since w_i/s_i agrees. The piecewise measure multiplied by the W kernel converges in TV to the ideal mixture; midpoint stair approximation and uniform layer law give joint convergence with the bin midpoint.

For any bounded Lipschitz test of score difference and midpoint, at fixed bin the midpoint is constant. [34] separate d1-Lipschitz bound on pair laws applies with Lipschitz constant of difference test in each score. After grading, Cauchy–Schwarz bounds mixed d1 by mixed RMS, so error tends to zero; no joint triple law on arbitrary flags is assumed. Since in the joint chart the labels are convex in the sense of belonging to the convex chart domain (separately monotone in layer), the linear interpolant lies in the chart and is a metric geodesic by isometry. The ambient CAT(0) geodesic is unique. For two approximate endpoint flags with normalized errors e1,e2 and a third with e3, geodesic distance convexity yields interpolant distance error E≤(1−θ)e1+θe2+e3; after weighting grades use Minkowski on the RMS errors. Then if ideal distance is D, absolute error in squared distance is ≤E(2D+E). The ideal label norms in (6.3) are bounded at fixed standard run parameters and positive S (clip amplitudes and bounded layers); thus the estimate tends to zero. If both observations projected to the chart only after the tangent limit, apply this argument at each fixed outer index before gamma tends to zero. This establishes the conditional interpolation statement, not a proof of all arithmetic hypotheses of Theorem 6.8.

## 6. Source verification and dated separation

- Historical comparator: Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature* (1999), Prop. II.2.2 p.176, [public copy](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=199), checked CAT(0) geodesic distance convexity. MIT 18.310 probability notes (Feb 10 2015), [§ independence/product distributions](https://math.mit.edu/~goemans/18310S15/probability-notes.pdf#page=4), product-independence definition checked. These precede the cutoff; ordinary module length additivity Stacks 00IV as in Audit 191. No claim these sources construct the manuscript's flag category.
- Newer claim dependency [34]: pinned OpenAI math commit `25d68c071b4859f800ddbe07a3d51f37830104d2`, `preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex`, blob `3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52`. Freshly read lines 12200–12620, in particular separate Lipschitz tests, hinge contraction by fixed-flag addition, squared-excess integral before standard parts and triangle bounds. Earlier Audit 191 verified 37821–37906 and 38185–38430 (node/cut maps). All their applicability remains conditional.
- Manuscript pp.397–399, Defs.6.47–6.48, Lemma 6.50 and two-filtration/sector rule; Audit 183 already reconstructs them abstractly. Here the new increment is their application at every lowered exponent and the explicit matched-depth, step, and mass error bounds for pp.414–416.

## 7. Exact reproducibility check

Python 3, standard library, finite flags in F₂³ (16 subspaces), pair laws via mixed upper-tail rank differences, quotient cuts as preimages containing K; ordinary integer lengths. 33,792 step/projection cases (6,048 strictly noncommuting), 33,792 step replacement cases, 1,584 rational matched-threshold/discrepancy cases. Total 69,168 exact checks passed; no floating error or Lean run. The rational tests use Lratio=s_min/s_max, not a numerical log or exp. They are toy arithmetic/algebra, not evidence of actual generalized-category realization.

```python
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q

def spaces(n):
    S={frozenset([0])}
    for x in range(1,1<<n):
        S|={v|frozenset(y^x for y in v) for v in S}
    return S
S=spaces(3); V=frozenset(range(8)); Z=frozenset([0])
@lru_cache(None)
def j(A,B): return frozenset(x^y for x in A for y in B)
def dim(A): return len(A).bit_length()-1
# Descending upper cuts for scores 0,1,2. Use preimages for quotients.
def cut(F,t,zero=Z):
    if t<=0:return V
    if t>len(F):return zero
    return F[t-1]
def add(F,P,c=1,zero=Z):
    return tuple(j(cut(F,t,zero),P&cut(F,t-c,zero))
                 for t in range(1,len(F)+c+1))
def d2(F,G,zero=Z):
    # Pair law via mixed discrete differences of common upper-tail ranks.
    M=max(len(F),len(G)); s=0
    for a in range(M+1):
        for b in range(M+1):
            def h(i,k):return dim(cut(F,i,zero)&cut(G,k,zero))
            w=h(a,b)-h(a+1,b)-h(a,b+1)+h(a+1,b+1)
            assert w>=0
            s+=w*(a-b)**2
    return s
def tr(F,zero=Z):return sum(dim(x)-dim(zero) for x in F)
def q(F,K):return tuple(j(x,K) for x in F)
n=m=0; strict=0
for F in ((A,B) for A,B in product(S,repeat=2) if B<=A):
    for P,K in product(S,repeat=2):
        for c in (1,2):
            a=q(add(F,P,c),K)
            b=add(q(F,K),j(P,K),c,K)
            assert all(x<=y for x,y in zip(a,b))
            assert 0<=tr(b,K)-tr(a,K)<=c*dim(K)
            assert d2(a,b,K)<=c*c*dim(K)
            strict+=a!=b
            n+=1
    for P,R in product(S,repeat=2):
        for c in (1,2):
            assert d2(add(F,P,c),add(F,R,c))<=c*c*(dim(j(P,R))-dim(P&R))
            m+=1
print("step/projection cases, noncommuting:",n,strict)
print("step replacement cases:",m)

# Exact rational bounds for matched depth and suffix discrepancy.
n=0
for p,Lratio,w,g,eta,a in product((2,3,5),(Q(1),Q(9,10),Q(3,4)),(Q(1),Q(2)),(Q(1,100),Q(1,2)),(Q(1,10),Q(1,4)),(Q(i,10) for i in range(11))):
    # g = p^2 gamma/(w log p), ratio s_min/s_max=Lratio
    r=(1-eta)*(1-g)
    R=r*Lratio
    for gi in (g/p**2,g):
        T=(a-gi)/r
        b=max(0,min(a,T))
        assert 0<=a-b<=gi
        # common containing suffix and minimum possible image length
        low=max(0,1-a/R)
        e=2*(1-b)-low-(1-a)
        assert 0<=e<=2*gi+a*(1-R)/R
        n+=1
print("matched rational bounds:",n)
```

## 8. Disposition

Independently proved normalized suffix discrepancy and projection trace/metric bounds given stated ordinary flag assumptions; exact counterexample to unconditional step projection. Reconstructed crossing independence and matched-band sharing *conditionally* from kernel sums, unchanged velocity law, chart transfer, trace and grading. This completes the local conditional traversal of Chapter 6, not unconditional verification of its Theorem 6.8. Next: Chapter 7 §7.1 pp.417–419 (Defs.7.1–7.2, global anchor, horizontal common-quotient lengths), check exact mass/degree scaling and one-sided penalized gain before bounds (3.1),(3.2). Actual generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap found in this increment.
