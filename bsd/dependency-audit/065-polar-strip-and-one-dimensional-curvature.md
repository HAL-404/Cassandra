# 065 — Quantitative polar strip, sliding, and one-dimensional curvature

Date: 2026-12-23 (Central). Continuation of 064; charter, latest research log, and audits 064 and 036 read first. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged; this is a candidate dependency audit, not a direct proof of BSD.

## Sources and premises

Pinned [lsernau/abc-lean, revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- [NormedPlane/Existence.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Geodesic/NormedPlane/Existence.lean), blob 0b12002bd624891c21ec2f3bf85eb708868f003d: theorems starting at 61 (axis), 149 (strip magnification), 211 (polar), 256 (non-tree), 303 (four-point).
- New/Model/Geodesic/RandomPoint.lean, blob b49e7b5570019f5434fd71b9307dec09309ac7e743: 141–146 (mean extension), 222–225 (distance upper), 240–255 (along), 259–268 (geodesics).
- New/Model/Geodesic/Basic.lean, blob f45be17bc94188d1973a3346e7741c8abfa0a636: sliding at 62, curvature at 151 onward; New/Model/Geodesic/Compactness.lean, blob 123a08c52011c40e02f97c1735fdc6133cda104b, compact bound and closedness at 56 onward; Lib/Convex/SecondOrder.lean, blob 5dcfdae470eef21f7cfe3ea8462a6fb3528556f9, expansion at 50.

Assume the candidate functional axioms, existence of mean extension, transfer/gathered bounds of 039–040, scaling and closure of 062, and convexity of 064. The initial non-tree functional is still a premise. The purpose is to supply the quantitative polar and sliding interfaces left open in 036 and an alternative curvature proof. No kernel execution or modification of the upstream source.

Historical theorem independently checked, separate from candidate status: P. M. Gruber, *Convex and Discrete Geometry*, Springer (2007), Theorem 1.7, p.11, [university-hosted text](https://eclass.uoa.gr/modules/document/file.php/MATH140/2014--15%20%28%CE%9B.%20%CE%95%CF%85%CE%B1%CE%B3%CE%B3%CE%B5%CE%BB%CE%AC%CF%84%CE%BF%CF%85-%CE%94%CE%AC%CE%BB%CE%BB%CE%B1%29/Gruber%20P.%20Convex%20and%20Discrete%20Geometry%20%28Springer%2C%202007%29%28589s%29_MD_.pdf#page=22). For a finite convex real function on an open interval, at almost every point there is a second-order Peano expansion, with quadratic coefficient half the second derivative in the stated sense. Proof uses monotone differentiation, absolute continuity on compact subintervals and integration. No higher-dimensional Alexandrov regularity needed below.

## 1. Polar estimate: 2 rather than 3

Let a=d(q,p), b=d(q,p'), c=d(p,p'); let A=clamp(y,0,a), B=clamp(z,0,b), u=A/a (zero if a=0), w=B/b (zero if b=0). Use the same uniform threshold to realize the two along random points; the three intervals on which both, just one, or neither is at its outer endpoint give the exact mean distance

    M=min(u,w)c + (u-w)_+ a + (w-u)_+ b.

The mean-extension upper bound gives E.dist ≤ M. By exchanging the paired variables assume u≤w; then M=u c+B−A+u(a−b). Use |a−b|≤c. If a≥b, monotonicity in the clamp cap and 1-Lipschitz dependence on the argument yield B−A≤|z−y|, giving M≤2u c+|z−y|. If a<b, B−A≤|z−y|+b−a, giving M≤u c+(1−u)(b−a)+|z−y|≤c+|z−y|. Thus in all cases

    E.dist((p,y),(p',z)) ≤ 2c+|z−y|.

Zero distances cause no division issue. At p=p' the actual distance is |A−B|: the upper bound is the mean distance for the two thresholds, while the lower follows by triangle through the root, using exact distances to root (mean upper bounds plus triangle to the endpoint). For unclamped radii y∈[0,a], z∈[0,b], triangle through the root and via the endpoints respectively give

    E.dist ≥ max(|z−y|, y+z−2(p|p')_q),  (p|p')_q=(a+b−c)/2.

Factor 2 cannot be uniformly reduced for the *mean estimate from the metric triangle inequalities alone*: a=1+ε, b=1, c=ε, y=z=1 gives M/c=2/(1+ε)→2. The ordinary radial projection in the sup norm, root 0, p=(1,1), p'=(1+ε,1−ε) and radius 1, also realizes this ratio. This latter norm is not asserted admissible as a candidate functional metric; optimality in that restricted class is not established.

## 2. Explicit strip size from non-tree deficit

Let L0=(a|a')_q, U=min((a|b)_q,(a'|b)_q) and gap g=U−L0>0. Put ρ=(L0+U)/2. Triangle gives all Gromov products nonnegative and no larger than either radial length, so all three rays reach ρ>0. The two lower bounds from §1 give separation of a,a' at radius ρ at least 2(ρ−L0)=g. By triangle, for at least one c in {a,a'}, radial points c,b at radius ρ are separated by ≥g/2. The side γ(x) from c to b in the first mean extension is parametrized by clamp(x,0,1); its distance is bounded by d(c,b)|x−x'|. Exact along geodesic distances and triangle give d(q,γ(x))≥(c|b)_q for every x.

In the second mean extension pull back polar coordinates via (x,y)↦(γ(x),ρ+y). With η=min(ρ,(c|b)_q−ρ)≥g/2, L=2d(c,b), obtain a ruled strip F with

    F.dist((x,y),(x',y')) ≤ L|x−x'|+|y−y'| globally,
    F.dist((x,y),(x',y')) ≥ |y−y'| for |y|,|y'|≤η,
    F.dist((0,0),(1,0)) ≥ g/2.

The lower gap and half-height have no limiting error. The four-point condition gives precisely such g (one half of the strict excess of the exceptional pair-sum over the larger of the other pair-sums, by expansion). This improves the source L=3d(c,b) without changing the underlying source.

## 3. Compactness and sliding

Complete the earlier outline 036 for the present strip. For each fixed tensor with finite support Q, gather all legs at the origin. The gathered bound and transfer inequality give a finite upper bound on its value, since d(0,p)≤L|p_x|+|p_y| for each p∈Q. Taking the product of these compact coordinate intervals and intersecting the closed functional axioms (062) gives a compact class by Tychonoff. Wire values are ≥1, so their logarithms are continuous in this topology, and the strip's upper and lower constraints are closed. The nonempty strip class has a maximizer of middle width σ≥g/2. A subsegment of length r in (0,1] magnified by 1/r about its start stays in this same class (the vertical preimage is within η, and scaling preserves the axioms). Its width before magnification is at most rσ. Partition the middle interval into three pieces with endpoints 0,u,w,1; triangle and their upper bounds force equality for every piece. Hence the entire middle segment has speed σ.

Magnify this maximizer at (1/2,0) with r_n=1/n. Each belongs to the same compact class. The nested closures of the sequence tails have a common point, not requiring sequential compactness. For every fixed pair of points the global lower vertical bound applies eventually, and for every fixed pair of axis points their preimages eventually lie inside the middle segment. Both are closed constraints; the common cluster point H obeys global vertical lower and upper bounds, and exact speed σ on the full horizontal axis.

For a fixed tensor T, write h(t)=H(T with every leg translated by t v). When v is vertical, every corresponding line is a geodesic of unit speed, so any convex combination of the parameters gives an exact geodesic placement for the tensor. The log-convex estimate of 064, followed by weighted AM–GM, shows ordinary convexity of h on R, including zeros. The gathered/transfer bound applies to the translated functional with origin in its own coordinates: each distance from its origin to fixed original label p is bounded by L|p_x|+|p_y| uniformly in t. Thus h is bounded above on the whole real line. A real convex function bounded above on R is constant (any nonzero secant slope forces growth on one unbounded side). All vertical translations preserve the entire functional. Consequently every horizontal is an exact speed-σ geodesic; repeat the same argument for horizontal translations. This proves full translation invariance, not just wire invariance.

For N(w)=H.dist(0,w), symmetry, triangle and translation give a seminorm inequality. For w=(w_x,w_y), use Busemann convexity along the horizontal path from (w_x,0) to (0,0) and vertical path from (w_x,0) to (w_x,w_y). Their separation at fraction r∈[0,1] is N(rw)≤rN(w). For t>1 split tw into n pieces (n>t), giving N(tw)≤tN(w); reverse using 1/t, and extend by symmetry to negative t. Positivity and explicit equivalence follow:

    max(|w_y|, σ|w_x|−|w_y|) ≤ N(w) ≤ L|w_x|+|w_y|,
    N(w) ≥ max(|w_y|, σ|w_x|/2).

Thus this conditional construction gives a genuine norm on R². No unproved assumption of translation invariance or geodesic completeness was added.

## 4. Alternative curvature derivation via one variable

For the resulting norm ν, φ(t)=ν((t,1)) is finite convex on R. By Gruber 1.7 choose a t0 where φ(t0+h)=a+b h+c h²+R(h), R(h)=o(h²). Here a>0, c≥0 (symmetric second difference is nonnegative). Let v=(t0,1), w=(1,0), u=v/a, e=w−(b/a)v. The axes e,u are linearly independent and ν(u)=1. For y sufficiently large relative to |x| set t=(y−b x)/a>0, so x e+y u=t v+x w, and

    ν(xe+yu)=t φ(t0+x/t)=y+c x²/t+t R(x/t).

Put κ=a c. Uniformity on bounded x is explicit: for any ε>0 choose δ>0 with |R(h)|≤ε h² for |h|≤δ. For |x|≤R0, y>0, y≥2|b|R0, y≥2aR0/δ, t≥y/(2a). Consequently

    | y[ν(xe+yu)−y]−κ x² |
       ≤ 2a |c| |b| R0³/y + 2a ε R0².

This proves locally uniform convergence to κ x², not merely pointwise along a chosen ray. At x=0 it is exact. Convex support at t0 also makes ν(xe+yu)≥y in this regime.

Strict curvature uses the functional-specific 064 squared-distance inequality with constant C=144 (or C=68/(log 2)²). For large y let k(y)=max(y[ν(e+yu)−y],y[ν(yu−e)−y])→κ. Compare endpoints ±yu with candidate midpoint points ±e, using r=1/2 and D=2(y+k(y)/y). They satisfy both distance constraints, with actual endpoint distance 2y and Δ=D−2y. The inequality yields

    4ν(e)² ≤ C DΔ = 4C[k(y)+k(y)²/y²].
    κ ≥ ν(e)²/C > 0.

The sharper C supplies κ≥ν(e)²(log 2)²/68. Replacing e by e/√κ normalizes the quadratic coefficient to 1, with the same uniform convergence on bounded x. Strict curvature would not follow for an arbitrary norm (e.g. the sup norm in a flat portion), hence the functional uniform convexity premise is essential. This is a distinct, one-dimensional alternative to the source's multivariate second-order theorem. For the existing minimal-functional argument see 036: no claim here of independent validation of the ensuing spreading construction.

## 5. Exact bounded tests

Python 3, standard library only. Mean-distance model on small L1/L∞ metric grids (not a test of actual functional existence), nested L1 square, limiting-factor examples, and a normalized Euclidean norm with quadratic coefficient 1. Euclidean bracket uses 0≤x²−y(sqrt(y²+2x²)−y)≤x⁴/(2y²), derived from the exact rationalized difference; no floating-point comparisons. Tests were rerun after coercing all mean arguments to Fraction to avoid accidental integer-division floats.

```python
from itertools import product
from fractions import Fraction as Q

def clamp(t,l): return max(0,min(t,l))
def meanrad(a,b,c,y,z):
    a,b,c,y,z=map(Q,(a,b,c,y,z))
    u=clamp(y,a)/a if a else Q(0)
    w=clamp(z,b)/b if b else Q(0)
    return min(u,w)*c+max(0,u-w)*a+max(0,w-u)*b
polar=inside=sharp=0
grid=list(product(range(-1,2),repeat=2))
radii=[Q(i,2) for i in range(-2,11)]
for metric in (lambda p,q:sum(abs(x-y) for x,y in zip(p,q)),
               lambda p,q:max(abs(x-y) for x,y in zip(p,q))):
    for q,p,p1 in product(grid,repeat=3):
        a,b,c=map(Q,(metric(q,p),metric(q,p1),metric(p,p1)))
        g=(a+b-c)/2
        for y,z in product(radii,repeat=2):
            d=meanrad(a,b,c,y,z)
            assert d<=2*c+abs(y-z)
            if 0<=y<=a and 0<=z<=b:
                assert d>=max(abs(y-z),y+z-2*g)
                inside+=1
            polar+=1
# nested random-point metric for a non-tree L1 square; gamma(t) = q1 with probability t.
q,p,p1,b=(0,0),(1,0),(0,1),(1,1)
def L1(p,q): return sum(abs(x-y) for x,y in zip(p,q))
def alongdist(t,t1): return abs(t-t1)*L1(p,b)
def side_radius(t): return (1-t)*L1(q,p)+t*L1(q,b)
rho=eta=Q(1,2); L=2*L1(p,b)
xs=[Q(i,4) for i in range(-4,9)]
ys=[Q(i,4) for i in range(-4,5)]
def clampunit(x):return max(0,min(x,1))
def strip(x,y,x1,y1):
    t,t1=clampunit(x),clampunit(x1)
    return meanrad(side_radius(t),side_radius(t1),alongdist(t,t1),rho+y,rho+y1)
strips=vertical=0
for (x,y),(x1,y1) in product(product(xs,ys),repeat=2):
    d=strip(x,y,x1,y1)
    assert d<=L*abs(x-x1)+abs(y-y1)
    strips+=1
    if abs(y)<=eta and abs(y1)<=eta:
        assert d>=abs(y-y1)
        vertical+=1
assert strip(Q(0),Q(0),Q(1),Q(0))>=Q(1,2)
# sharp limiting factor 2 for the mean estimate and for the sup-norm actual radial projection
for n in range(2,101):
    eps=Q(1,n)
    assert meanrad(1+eps,1,eps,1,1)/eps==2/(1+eps)
    assert (1-(1-eps)/(1+eps))/eps==2/(1+eps)
    sharp+=1
# normalized Euclidean check, exact rational bracket for y(sqrt(y^2+2x^2)-y)
curvature=0
for x,y in product((Q(i,4) for i in range(-8,9)),range(1,25)):
    upper=x*x; lower=max(0,upper-x**4/(2*y*y))
    # both proposed bounds converted into positive squared comparisons
    assert (y+lower/y)**2<=y*y+2*x*x<=(y+upper/y)**2
    curvature+=1
print(polar,inside,strips,vertical,sharp,curvature)

```

Observed exit 0; output:

```
246402 24642 13689 4225 99 408
```

Columns: polar upper tests; in-range polar lower tests; strip upper tests; strip lower tests; factor-2 limiting examples (each with two assertions); Euclidean bracket tests. All exact. These tests corroborate only the finite formulas and inequalities, not the seed, existence of functionals, or universality.

## 6. Remaining obligation

Conditional non-tree seed → quantitative strip → normed plane → normalized curvature has now been reconstructed including interfaces previously left open in 036. This is not a proof of the seed or of the conjecture. Next: revisit minimality/curvature-to-spreading and audit its quantitative gains with the recovered constants, then rank and analytic dependencies. ERH and BSD remain unverified, and no decisive gap in the entire claim was proved. No security-target activity; no paid computation.
