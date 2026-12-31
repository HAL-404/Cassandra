# Audit 212 — critical evaluation, layered height, and slot normalization

2026-12-31. Continuation of audit 211 (6d6b4503d59c9b2cfb1a3fee501d38db2e4bb03b), after reading charter and latest log. Candidate: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, uploaded PDF SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Scope: §7.6.1 pp.479–480 and normalization at start of §7.6.2 p.481. Refined BSD not in scope. Historical baseline through 2026-12-18 unchanged.

## 1. Exact bounded lemma for integral comparison

Let L ⊂ L' be full lattices in a finite-dimensional vector space over a DVR fraction field, with finite length quotient, and put D=length(L'/L). For each common rational subspace U, take its saturated lattice intersections L_U and L'_U. The natural map L'_U/L_U → L'/L is injective: an element in its kernel lies in both U and L. For U⊂V, the same reasoning yields an injection L'_U/L_U → L'_V/L_V. Thus 0 ≤ Δ(U)=length(L'_U/L_U) ≤ Δ(V) ≤ D. These are exact ordinary-module statements. Additivity of quotient length gives the equivalent quotient-degree calculation. Define ordinary relative degree gain as this length (or a sum with fixed nonnegative place weights); no unstated arithmetic-category degree identities are used.

For a decreasing finite filtration with scores w_1>...>w_k in [-M,M], write U_i for the upper cut at w_i, U_k=whole. The weighted degree increment is
    Δ_flag = w_k D + Σ_{i<k}(w_i-w_{i+1})Δ(U_i).
By monotonicity and telescoping it lies in [w_k D,w_1 D]⊂[-MD,MD]. This includes negative scores: using just the width of the score interval and forgetting the constant whole-degree term is not correct for the signed degree. Alternatively, use ordinary nonnegative score range and shift back explicitly. For two integral identifications into a common lattice, with cut images representing the same underlying subspaces, triangle inequality gives |Δ_flag,1−Δ_flag,2|≤M(D_1+D_2). Exact; no dimension factor needed. Same proof works abstractly if the candidate degree gains are nonnegative, nested and additive on induced quotient comparisons and weighted flag degrees obey layering; those are hypotheses, not consequences of ordinary module theory.

Necessity of compatibility: if arbitrary unsaturated cut lattices may be chosen, even L=L'=Z with identity on the whole can have source cut 2Z and target cut Z, gain one at 2 while D=0. These are not saturated intersections of a common rational cut. Separately two flags on F2² with upper line <e1> versus <e2> have equal dimensions and identical score marginal laws but different images under the identity to the common quotient F2². Even two pairs (A,A) and (B,B) have the same joint two-score law. Thus joint law alone cannot prove agreement of cut images. Neither example contradicts a claimed simultaneous compatible construction; each isolates a necessary hypothesis.

## 2. Derivation of (7.11) with explicit constant

Candidate Thm.3.85(1)–(3), p.113, (3.12): section whole degree zero, slot length μ=t l, ν=t(1/a−1/b), b=a exp(l), 0<l≤.54; at width w whole degree wν+Δ_I, with −μν≤Δ_I≤C tν log(2/l) for uniform standard C. At critical width w=μ the underlying evaluation is an isomorphism (integral on bundles); the width-zero slot also maps integrally into the critical slot, as used p.480. Let D_1=μν+Δ_I and D_2=μν be whole gains, both nonnegative. Then
    D_1+D_2=2μν+Δ_I≤(C+1)tν log(2/l)
because 2l≤log(2/l) on 0<l≤.54 (monotonicity, endpoint bound). Also ν/μ=(1−exp(−l))/(al)≤1/a. Thus dividing by μ and applying §1 gives
    |H_slot−H_section| ≤ M(C+1)t log(2/l)/a.
This is (7.11), with C0=C+1, before correction, on the stated compatible flags and with identical length normalization. The corrected comparison additionally needs Prop.7.7(1), p.421, equality of corrected and original degree on deep cuts including tuples. If score range is enlarged to 20M, replace M by 20M; no hidden uniformity in an increasing cap. If the section/slot flags merely match in law or cut correspondence is lost under critical evaluation, the proof does not apply. The sign choice H=−deg/μ does not affect the absolute bound.

For ordinary CAT(0) metric ρ, convex H and λ>0, the squared-distance inequality yields P_X(γ_s)≤(1−s)P_X(A)+sP_X(B)−λs(1−s)ρ(A,B)^2/2. If an actual minimizer Y exists, applying this to Y,F and letting s↓0 gives P_X(F)≥P_X(Y)+λρ(Y,F)^2/2. This is conditional on geodesic closure; strong convexity by itself does not guarantee the existence/recovery of a minimizer.

## 3. Gate poles and compatibility dependencies

Ordinary model: for two lattices L,L' in a common space set K=L∩L'. The two pole lengths are length(L/K), length(L'/K). Their difference is the relative whole-degree difference (with consistent orientation), so equal whole degree forces equal poles. For common U, relative cut-degree difference is the difference of two nonnegative lengths bounded respectively by these whole poles. Thus its absolute value is bounded by their maximum. At flag level a sign-independent bound 2M times maximum pole follows by comparison through K when whole degrees agree, as the constant whole-degree difference vanishes; more generally use a bound M times the sum of the two poles. This explains the weight-range factor on p.480. Returning from an increased width and identifying the graph with its inverse requires the manuscript's graph and pole rules; this lemma does not prove that numerator/denominator costs, nonsingularity or units at all test primes really hold.

Thm.4.16 pp.125–126 supplies simultaneous parameter flags and their height/return estimates, with fixed standard compacts for uniform errors. Thm.6.8 p.356–357 supplies simultaneous local motion including spectator indices; Prop.6.10(1) pp.359–360 gives score-difference second moments and matching unsheared laws, not common images. Prop.6.17 p.373 explicitly requires a moderate test prime and sufficiently tall digit rectangles, and asserts exact transitions and common quotients. Prop.7.7 p.421 asserts deep equality, specialization equivariance and global-degree preservation. §7.6.1 also invokes [34] §16.3 on common quotient digits and [36] Lemma 3.20 on prime count. Their assertions are candidate dependencies, not independently discharged here. Public author index https://github.com/openai/math/blob/main/overview.tex identifies both December 19, 2026 papers; [34] author README https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md records a Dec 25 correction to Prop.18.3 moderation (not a verification of §16.3). Public search did not expose the requested exact [36] lemma text or [34] §16.3 in this increment. No new claims about their truth; next compare versioned source and prior audits as required. Remote hits, shared digit height, legal specialization, spectator splitting and negligible global critical degree at J remain separate hypotheses. The actual generalized category and simultaneous construction are not established by this note.

## 4. Normalization on narrow bands

From μ=t l, ν=t(1−exp(−l))/a, a=s_0, one has s_0 H=φ(l)(−d/ν), φ(l)=∫_0^1 exp(−lx)dx. Using 0≤1−exp(−y)≤y gives 0≤1−φ(l)≤l/2, and φ(l)≥exp(−l)>0. Thus for finite relaxed costs the absolute discrepancy is at most (l/2)|d/ν| before relaxation; pointwise boundedness or uniform integrability is required to pass a whole competitor family, not just l→0. At frequency one s_0 H=H exactly. On the low slot l=a_0^(1/20)→0; the normalized critical-evaluation error after multiplication by s_0 is bounded by M(C+1)t log(2/l). If t≈a_0 (grid rounding controlled) and M grows more slowly than a_0^−α for some fixed α<1, this vanishes: a_0^(1−α) log(1/a_0)→0. For thin slot l=t≈sqrt(a_0), sufficient is M=O(a_0^−α), α<1/2. These explicit sufficient conditions do not replace checking the actual hierarchy and rounding at R, f and cap scales. No numerical approximation to exponentials was used.

## 5. Historical ordinary algebra reference

Stacks Project, Lemma 10.52.3, tag 00IV, https://stacks.math.columbia.edu/tag/00IV (accessed 2026-12-31): exact sequence length additivity, including the finite-length case used above. As a pre-cutoff comparator see Oxford-hosted *Notes for Commutative Algebra*, §1.3, Lemma 1.3.3, p.4, https://people.maths.ox.ac.uk/liu/notes/f16-commutative-algebra.pdf (dated course-file, indexed before cutoff; precise original publication date not established here). Ordinary proof independently given above by injection; no implication to generalized legal flags without transfer assumptions. New claims from Dec 19+ treated separately.

## 6. Exact finite evidence

Python 3 integer arithmetic, ordinary rank-two Z lattices, primitive rational lines, and 2-primary length (valuation of integer index). Hermite basis ((a,0),(b,c)). Brute first lattice membership cross-checks closed formula for line index, then layered bound for all ordered integer scores in [-2,2]; independently checks two-map inequality. 9,600 lattice score checks and 3,375 two-map score checks, total 12,975 passed. No floating error, no Lean run, no deployed cryptographic objects.

```python
from itertools import product
from math import gcd
from fractions import Fraction as F
# Lattice L_i = col [[a,b],[0,c]] in Z², common primitive rational line Q(x,y).
def line_index(a,b,c,x,y):
    # M(x,y) lies in L iff c|My and ac|M(cx-by).
    q=c//gcd(c,y)
    r=a*c//gcd(a*c,c*x-b*y)
    return q*r//gcd(q,r)
lat=[(a,b,c) for a,c in product(range(1,5),repeat=2) for b in range(a)]
lines=[(x,y) for x,y in product(range(-3,4),repeat=2) if gcd(x,y)==1 and (x>0 or (x==0 and y>0))]
n=m=0
def val2(q):
    v=0
    while q%2==0:v+=1;q//=2
    return v
# Quantize degrees in 2-primary length units.
for a,b,c in lat:
    for x,y in lines:
        idx=line_index(a,b,c,x,y)
        assert a*c%idx==0
        assert c*idx*y%c==0 and idx*y%c==0 and idx*(c*x-b*y)%(a*c)==0
        # brute membership on first determinant multiples verifies exact minimal positive index.
        assert idx==next(k for k in range(1,a*c+1) if k*y%c==0 and k*(c*x-b*y)%(a*c)==0)
        D=val2(a*c); d=val2(idx)
        assert 0<=d<=D
        for u,v in product(range(-2,3),repeat=2):
            if u<v:continue
            assert abs(v*D+(u-v)*d)<=2*D
            n+=1
for d1,d2,D1,D2 in product(range(5),repeat=4):
    if d1>D1 or d2>D2:continue
    for u,v in product(range(-2,3),repeat=2):
        if u<v:continue
        a=v*D1+(u-v)*d1;b=v*D2+(u-v)*d2
        assert abs(a-b)<=2*(D1+D2)
        m+=1
print("lattice score bounds",n,"two-map bounds",m,"total",n+m)
```

## 7. Disposition

Proved ordinary saturated-cut gain monotonicity and signed layering bound; reconstructed (7.11) with uniform explicit constant conditional on (3.12), compatible integral maps, degree axioms and depth. Proved exact narrow-band normalization error and ordinary equal-whole pole bound. No claim that Prop.7.9 is established. Next: §7.6.2 pp.481–482 coordinate-energy calibration via (4.4), rank-one projection and point Gram identity, scalar minimum Definition 7.47, then §7.6.3 bounded exchange. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global contradiction.
