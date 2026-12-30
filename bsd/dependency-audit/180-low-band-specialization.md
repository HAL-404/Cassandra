# Audit 180 — low-band specialization, midpoint rebate and convex-height optimization

Date 2026-12-29 (America/Chicago). Base main 21f9cad30bb6653077b3038deb30b0b1deaa46e7. Read charter, current log and audit 179 before continuing.

## 1. Sources, normalization, and scope

Newer claim: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed); Lemma 6.33 pp.389–392 and Definition 6.34. Rechecked Definition 6.3 p.354, §6.3.1 pp.372–373, (6.8) p.382, §6.3.5 pp.388–389, §4.2.1 (weights), Example 4.17 (B=n^(5+o(1))), section degree and semistability in §3.8.2 and section axioms. Newer [34] pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Checked lines 11840–12015 (pair law, concavity, CAT(0) comparison), 13630–13890 (§7.5.5–6, reduction, separation rebate, mixture normalization). These are assertions of the newer generalized framework, not independently realized objects.

Historical pre-2026-12-19 comparators: M. Bridson, *The 2 Strands of Geometric Group Theory* (Madrid lecture, 2006), CAT(0) comparison slide, https://people.maths.ox.ac.uk/~bridson/madrid.pdf#page=22 ; midpoint CN inequality explicitly stated in the 2012 article DOI 10.1186/1687-1812-2012-112, p.5, https://fixedpointtheoryandapplications.springeropen.com/counter/pdf/10.1186/1687-1812-2012-112#page=5. Stop-loss transforms and convex order: Dhaene, Denuit, Goovaerts, Kaas and Vyncke (2002), *The concept of comonotonicity in actuarial science and finance: theory*, Definitions 1–2, eqs. (2)–(5), https://jandhaene.org/wp-content/uploads/2025/10/2002-dhaene-denuit-goovaerts-kaas-vyncke.pdf#page=8. The established metric and probability identities are not a proof of the candidate's category or degree axioms. Historical baseline files unchanged.

## 2. Scale check resolving audit 179's rounding concern within stated scope

For each ordinary slot Definition 6.3 requires st(t)>0 and §6.3.1 explicitly states s0 has positive finite standard part. The external sequence may have st(t)/st(s0)->0 and L->0; internal limits are taken separately per slot first. For fixed row parameters, tau and scaled phase difference |u2-u1|/sqrt(s0)=|theta|, audit 179's D0 and W are fixed. Each slot has B=n^(5+o(1)), m=nR with R fixed standard dyadic on that slot. Thus rounding error divided by sqrt(s0) is O((1+W*nR)/(B sqrt(s0)))=o(1) on every fixed slot (indeed n^(-4+o(1)) for its fixed constants). This establishes the needed scaled rounding at the inner limit on the stated ordinary-slot sequence; not uniform if the frequency becomes internally infinitesimal or if limits were interchanged.

Write s=st(s0)>0 and q=st(t)>0 per ordinary slot. Choose dyadic R in [sqrt(s*q)/2,sqrt(s*q)] by floor of log2. Then q/R<=2 sqrt(q/s) and R/s<=sqrt(q/s). The assumption (q/s)log(2/L)->0 with L->0 implies q/s->0. Both limits vanish; W fixed for each fixed form and tau, so (6.8) tends to zero. Choosing R this way does not require one standard R common to infinitely many slots. With thin slots q=0 this particular formula would fail, but the lemma explicitly uses ordinary slots. Thus this earlier scale concern is resolved conditionally on stated slot and B laws. At each fixed x, tau, Delta, k choose inner slot constructions first; external convergence next; only then vary x, k or penalty b. No uniformity over degenerating row forms has been established or used.

## 3. Clipped exchange and penalized height

Finite apartment or modular length flag argument. Let section lattice be neutral (degree whole zero, every subdegree nonpositive). Its normalized flag height H=-deg(flag)/mu is nonnegative by layer summation and the degree zero constant baseline. Let T:X->second copy be invertible and Y reference. Stacking X-2k and Y-k, adding 2k times graph indicator, and grading by second projection gives at threshold s the cut
    (Y-k)_s + ((Y-k)_{s-2k} intersect (TX)_s)
and hence scores max(Y-k,min(Y+k,TX)) in the two-flag apartment. The approximate graph Q still gives literal bounds Y-k <= output <= Y+k (initial subspace cut and its translate bound). With its length discrepancy e in units of one copy, graph-test/addition/gradation contraction gives d1 error <=2k e. Conditional on superadditive degree on apartments, separation and discarded-output nonnegative height, retained height <=H(X)+H(Y)-2k deg(Q)/mu. Constant shifts cost zero here. These are exactly the premises from candidate sections; the formula is independent scalar/lattice reasoning.

Clipping C_k(W)=(W join (Y-k)) meet (Y+k) contracts d1,2k into d1 by [34] §7.3.7. Removing clipping from a center Z costs d1(C_k(Z),Z)=E[(|Z-Y|-k)_+]<=E[(Z-Y)^2]/(4k), since (w-k)_+<=w^2/(4k). Thus even when transport comparison supplies only capped distance, the clipped center comparison costs the same capped bound plus the uniform tail cost for the target center. For diagonal forms the graph of identity has zero pole and the section return height <=r_alg h; taking k large after the slot limit makes penalty arbitrarily small, so Fb(diagonal)<=r_alg h+H(Y_ref), independent of b. No attainment of infimum needed.

Abstract conditional convexity: use neutral section flags within some fixed real radius of common reference, and H convex along segments. For a pair of representatives use radius max(k1,k2); monotonicity of interpolation keeps the segment in the same interval. Joint d1 convexity follows from monotonicity and affine trace: interpolate the endpoint joins and meets to sandwich the two interpolants; d1 of two flags between lower A and upper B is at most Tr B-Tr A, which is the convex combination of endpoint d1 distances when A,B are the interpolated endpoint meets/joins. This argument uses only affine trace, modular length and monotone addition. In the source center congruence flat, CAT(0) comparison puts the center at the same interpolation point in limiting d2 (distance zero). Then for each b>0,
    Fb(z)=inf_W (H(W)+b d1(W,C_z))
is nonnegative, finite (reference is a competitor), b-Lipschitz in d1 of centers by the triangle inequality, and convex on flats by interpolating epsilon-minimizers and taking epsilon->0. All limits here require legal representatives and compatible segment operations, as the source assumes.

## 4. Fixed first column and improved growth budget (independent estimate)

Fix a>0, d real. For x real, q=e^x, v=d^2/a+q, theta=d/v, h=a-d^2/v=a q/v>0. Then row matrix
    [[h+v theta^2,v theta],[v theta,v]]=[[a,d],[d,d^2/a+q]]
has det=a q and is congruent by a fixed invertible matrix to diag(a,q). Thus x is unit-speed geodesic coordinate in delta^2=sum(log generalized eigenvalues)^2. For d!=0 and x->-infinity, v,theta are bounded and h<=a. RMS distance from fixed reference is O(1+|x|) by triangle with fixed x=0 and the flat metric. For x->+infinity normalized squared shear theta^2 v/h=d^2/(a e^x)->0 and h<=a. By audit 179 the d2 error to the diagonal form is <=sqrt(2)*|d|/sqrt(a e^x). The diagonal bound therefore yields limsup_{x->+infinity} Fb(x)<=r_alg a+H(Y_ref) for each fixed b.

At negative end, §6.3.5 with tau chosen separately for fixed x so its shear error is <=1 and <=1 itself, and the dyadic R check in §2, gives conditional normalized graph degree >=-C(1+theta^2)/Delta. The constant in marker replacement O(v Delta) is bounded in x on this end by the source Lemma 6.12. The W cost, though W may grow with x, already vanished for each fixed x in the ordered slot limit. Thus combining §3 with target RMS bound gives
    0<=Fb(x)<=C0 + C1 k/Delta + b C2(1+Delta+(1+|x|)^2/k).
This is the source estimate, conditional on graph and degree hypotheses. The printed choices Delta=sqrt(|x|), k=|x|^(5/4) give O_b(|x|^(3/4)). Independently balance the three terms with r=max(1,|x|), Delta=r^(2/3), k=r^(4/3). Each of k/Delta, Delta, r^2/k is r^(2/3), improving the upper bound to O_b(1+r^(2/3)). This is an improvement of the conditional estimate, not an improved global BSD bound. For powers Delta=r^alpha,k=r^gamma the three exponents gamma-alpha,alpha,2-gamma sum to 2, so their maximum is at least 2/3, optimal among those power choices. Any sublinear estimate is sufficient here.

Convex finite Fb on R with bounded above at positive end and sublinear upper bound at negative end is constant: a positive secant slope forces linear growth at +infinity; a negative one forces linear growth at -infinity by monotone secants. Thus no nonzero slope exists. For d=0 the uniform diagonal bound gives the same result directly. Constant <=C=r_alg a+H(Y_ref), independent of b. This uses no conjecture and does not demand uniformity of x-dependent graph construction before the slot limits.

## 5. Quantitative midpoint gap and transfer to canonical width

At any two points on fixed-column line choose representatives X,Y with H+b penalty <=Fb+epsilon. Their errors d1 to centers each <=(C+epsilon)/b. Let M be their midpoint and C_M midpoint center. The midpoint competitor satisfies H(M)+b d1(M,C_M)>=Fb; its penalty <=mean endpoint penalties. Subtract twice this lower bound from endpoint upper bounds:
    0<=H(X)+H(Y)-2H(M)<=2epsilon.
This is independent of b. No minimizer assumption. For changing section lattice to canonical width suppose normalized degree gain g(A) is nondecreasing on nested cuts with g(0)=0 and g(V)=G>=0, G->0 (integral comparison and whole-degree assertion). For any flag U between reference shifts ±k, the layer-integrated degree-gain difference from reference is bounded by kG: for ordered flags apply monotonicity of g under cuts and use translation identity deg_g(Y_ref±k)=deg_g(Y_ref)±kG. Both midpoint and endpoints are in this interval. Hence changing lattice changes the midpoint gap by at most 4kG. This bound requires the same integral comparison for all cuts on that lattice; choosing k before the inner and external limits makes it vanish. If k increased with slot index, G->0 alone would not suffice (k=1/G is a counterexample to that inference).

## 6. Prescribed-prime rebate and quantitative hinge + second-moment transfer

At offset c let A_t=(X-c)_t, B_t=Y_t. Shift by -c changes midpoint by -c/2 and leaves H-gap invariant because degree translation is linear. Join and meet preserve midpoint in the two-flag apartment, so convex H gives
    H(X)+H(Y)-2H(M) >= H(X-c)+H(Y)-H((X-c) join Y)-H((X-c) meet Y).
The RHS is (1/mu) integral of nonnegative cut slack
    deg(A_t+B_t)+deg(A_t intersect B_t)-deg(A_t)-deg(B_t).
This holds also for nonzero canonical whole degree since constant baseline cancels. [34] lines 13660–13720 impose separation with rebate, hence slack >= integrated excess of local intersection length over reduced global intersection, using the shear argument. Marginal lengths scale by bar duration. In the full mixture of places above a fixed rational p, total weight is exactly 1 by BSD §4.2.1, so no missing weight multiplier. The bar length is hbar mu. Thus
    hbar (E(D-c)_+ - E(D'-c)_+) <= H(X)+H(Y)-2H(M).
Had one used a submixture of total weight w instead, the left would require factor w. If hbar>=h0>0, and both original and reduced hinge functionals are 1-Lipschitz per endpoint in d1 (audit 175 and [34] Lipschitz tests), the limiting hinge loss for centers is at most
    2epsilon/h0 + 4(C+epsilon)/b.
Send b->infinity and epsilon->0 with fixed b,epsilon choices before slot limits. Both orientations have nonnegative loss by reduction contraction. The required actual rebate and bar-length normalization are premises, not established by finite controls.

For any real D in L2, by direct integral of the scalar triangular function,
    E[(|D|-k)_+^2] = 2 integral_{k}^infinity (E(D-c)_+ + E(-D-c)_+) dc.
Each hinge contracts, hence squared overflow contracts. Uniform integrability of original squares transfers to reduced squares: on |D|>2k, D^2<=4(|D|-k)_+^2. Consequently equality of all limiting directed hinges gives equality of limiting laws and second moments (truncate to fixed k first, then tail). Hinge right derivative is -Pr(D>c) by bounded difference quotients, so all offsets determine law. Mere bounded second moments do not give uniform integrability (D=n with probability 1/n^2, otherwise zero).

A useful stronger independent bound: suppose D,D' have finite second moments, equal mean and both directed hinge differences g_±(c)=E(±D-c)_+-E(±D'-c)_+ nonnegative (all c>=0). Each g is 1-Lipschitz (difference of two nonincreasing functions with slopes in [-1,0]), and Delta2=E D^2-E D'^2=2 integral_0^infty(g_++g_-). If g(c)=v, its forward triangular lower bound max(v-u,0) forces integral>=v^2/2, so g(c)<=sqrt(Delta2) for c>=0. Equal mean transfers this to negative offsets via the identity relating positive and negative hinges. Thus equal squared distances imply exact all-offset hinge equality; near equality gives quantitative uniform error <=sqrt(Delta2). This also makes explicit the need for equal mean if extending from nonnegative offsets in this argument; trace preservation supplies it.

## 7. Reflection and extension (metric implication)

Assume simultaneous shear gives common specialized operator preserving distances up to vanishing error, and source/target limiting flag spaces have the metric comparison and nonexpansive specialization. On generic congruence flat with independent linear forms a_i u_1+b_i u_2 and b_1 b_2 !=0, shear u_2 -> u_2 -(a_i/b_i)u_1 makes form i vertical, so varying its coefficient changes only entry (2,2). Fixed-column result covers each coordinate line. In logarithmic coefficient coordinates Euclidean metric follows by congruence. For X,Y arbitrary, let M be coordinate foot from X on line through Y and reflect Y to Y' across M. Coordinate line isometry makes reduced M the midpoint of images Y,Y' and preserves d(X,M). CAT(0) midpoint yields
    (d'(X,Y)^2+d'(X,Y')^2)/2 >= d(X,M)^2+d(Y,Y')^2/4
      = (d(X,Y)^2+d(X,Y')^2)/2.
Since each term contracts, both must be equal. This does not require identifying three pair-score laws with one probability space. CAT premise is essential: identity map R^2 with Euclidean norm to R^2 with max norm is nonexpansive, preserves both coordinate families, but contracts (1,1) diagonal. General pairs of positive forms simultaneously diagonalize by an invertible congruence (whiten the first form then orthogonally diagonalize the second); perturb defining linear forms with zero b_i slightly while preserving independence. Density and 1-Lipschitz contraction extend pair distances. For any pair use §6's uniform hinge bound and overflow argument, given original UI. This completes the abstract reconstruction conditional on the center metric, joint legal specialization, simultaneous shear, and positive bar hypotheses.

## 8. Exact finite controls

Python standard library, deterministic seed 180. All 4,096 subspace triples over F_2^3 for a simple grade-along-L rebate model, 28,672 shifted binary hinges, 5,925 convex-order hinge bound checks and 3,000 overflow integral checks, 1,000 fixed-column matrix identities, 100 balanced optimization cases. Model degree -dim(projection to V/L) is supermodular; intersection excess after grading exactly equals its slack by dimension arithmetic, not a validation of the actual rebate for the candidate. Initial code run had a spurious equality failure from Python integer-zero division returning float; corrected sums using Fraction(0) and reran entire script, all passed exactly. No numerical error in final tests, no Lean or CI.

```python
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(180)
# A grade-along-L model, with degree -dim(projection to V/L).
subs={frozenset([0])}
for _ in range(3):
    for S in list(subs):
        for v in range(8):
            subs.add(S|frozenset(x^v for x in S))
dim=lambda A:len(A).bit_length()-1
join=lambda A,B:frozenset(x^y for x in A for y in B)
count=hinges=0
for A,B,L in product(subs,repeat=3):
    p=lambda V:dim(V)-dim(V&L)
    # Grade cuts by L and quotient. Intersection defect in the quotient.
    defect=p(A)+p(B)-p(join(A,B))-p(A&B)
    assert defect>=0
    degree=lambda V:-p(V)
    assert defect==degree(join(A,B))+degree(A&B)-degree(A)-degree(B)
    # Normalized binary difference law before and after grading.
    a,b,i=dim(A),dim(B),dim(A&B)
    ip=i+defect
    for c in [F(-2),F(-1),F(-1,2),F(0),F(1,2),F(1),F(2)]:
        def hinge(i):
            return F(1,3)*((a-i)*max(1-c,0)+(b-i)*max(-1-c,0)+(3-a-b+2*i)*max(-c,0))
        loss=hinge(i)-hinge(ip)
        assert 0<=3*loss<=defect
        assert 3*loss==defect*max(1-abs(c),0)
        hinges+=1
    count+=1
print("grade-rebate cut triples",count,"shifted binary hinges",hinges)
# Mean preserving block averaging: convex-order and squared overflow identity.
count=tail=0
for _ in range(600):
    n=rng.randrange(2,16)
    D=[F(rng.randrange(-20,21),3) for _ in range(n)]
    m=rng.randrange(1,n+1)
    E=[sum(D[:m])/m]*m + ( [sum(D[m:])/(n-m)]*(n-m) if m<n else [])
    assert sum(E)==sum(D)
    gap=sum(x*x-y*y for x,y in zip(D,E))/n
    H=lambda V,c:sum((max(x-c,0) for x in V),F(0))/n
    for c in sorted(set(D+E+[F(0)])):
        loss=H(D,c)-H(E,c)
        assert loss>=0 and loss*loss<=gap
        count+=1
    for k in map(F,range(5)):
        over=lambda V:sum((max(abs(x)-k,0)**2 for x in V),F(0))/n
        assert over(E)<=over(D)
        # Exact integration of piecewise-linear hinge loss over offsets >=k.
        area=0
        for sign in [-1,1]:
            V=[sign*x for x in D]; W=[sign*x for x in E]
            pts=sorted(set([k]+[x for x in V+W if x>=k]))
            for a,b in zip(pts,pts[1:]):
                area+=(b-a)*(H(V,a)-H(W,a)+H(V,b)-H(W,b))/2
        assert 2*area==over(D)-over(E)
        tail+=1
print("hinge gap checks",count,"overflow integrals",tail)
# Fixed-column matrix identities over Q using q=e^x as positive rational parameter.
count=0
for _ in range(1000):
    a=F(rng.randrange(1,12),rng.randrange(1,5))
    d=F(rng.randrange(-12,13),rng.randrange(1,5))
    q=F(rng.randrange(1,12),rng.randrange(1,5))
    v=d*d/a+q; theta=d/v; h=a-d*d/v
    assert h>0 and v>0
    assert h+v*theta*theta==a and v*theta==d
    assert h*v==a*q
    assert (theta*theta*v/h)==d*d/(a*q)
    count+=1
print("fixed-column identities",count)
# Exponent balance: r=m^3, Delta=m^2, k=m^4, all three costs equal m^2.
for m in range(1,101):
    r=m**3; Delta=m*m; k=m**4
    assert F(k,Delta)==Delta==F(r*r,k)==m*m
print("balanced cost cases",100)
```

## 9. Status and next

Lemma 6.33 reconstructed as a conditional chain with explicit ordered limits, near-minimizer, rebate, tail and reflection bounds. New independent finite probability and optimization lemmas; historical baseline untouched. The scaled rounding concern from audit 179 is addressed in the manuscript's stated ordinary-slot regime, not for unspecified simultaneous limits. Actual generalized-category realization, stable graph existence, section and canonical degree laws, joint specialization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap established here.

Next §6.4.1 pp.392 onward: limiting flag space completeness and uniform integrability (Definition 6.35), flat criterion Lemma 6.38, Proposition 6.39 representation by L2 measure space and uniqueness of joint velocity distributions. Verify [36] Lemma 7.8, [34] §7.3.6–8, countable incompleteness of ultrafilter and lattice/measure representation hypotheses.
