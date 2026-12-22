# 036 — Exact metric error removal and curved-minimal geometry
2026-12-22 | Continuation of audit 035 | Addison James / Cassandra independent reproducibility study

**Classification:** limited independent proofs, conditional reconstruction of the source geometry. Neither an independent kernel verification nor a proof of ERH or BSD. Uploaded BSD PDF SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is the indirect analytic dependency identified in 032–035. Historical baseline unchanged.

## 1. Pinned source and exact obligations

All paths below are from [Sernau revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16).

- src/New/Model/Geodesic/ValuedPoints/ExactMetric.lean (fa692b04160212e332be1fbada09a896e09d7d7f): translatesObey:40, IsLong:62, IsLong.of_pos:67, insert_half:111, insert_div_pow:153, exists_forall_abs_sub_le:166, exists_dist_eq:199. Let U be log bounds, nu a seminorm; every translate of a functional in the admissible class obeys U. One uniform additive upper-distance excess e for each vector and simultaneous lower-total-distance loss c per segment on every finite family imply one functional realizing nu exactly. The midpoint operation and compactness of the space of functionals are substantive.
- src/New/Model/Geodesic/RandomPoint.lean (b49e7b5570019f5434fd71b9307dec09309ac7e7): IsMeanExtension:141, exists_isMeanExtension:186. Extension agrees on constant random points and value bounded by geometric mean of outcomes. Construction uses the tensor duality theorem exists_comp_eq (not just ordinary expected distance).
- src/New/Model/Geodesic/Convexity.lean (975144d28d0cd39b2ce91cf4148810102e82e50b): uniform_convexity:232, dist_le_of_isBetween:308. The first requires both candidate intermediate points within rD and (1-r)D of endpoints and concludes their squared distance <=32^2 D(D-endpoint distance); the second gives convex distance between matched fractional intermediate points. These are special wire metric properties, not consequences of a pseudometric alone.
- src/New/Model/Geodesic/Compactness.lean (123a08c52011c40e02f97c1735fdc6133cda104b): isCompact_of_dist_le:71. Closed class and bounded distance from one fixed basepoint for every other point imply compactness of functionals in pointwise topology, relying on tensor leg movement bounds and closed defining rules. It is not ordinary compactness of the plane itself.
- src/New/Model/Geodesic/NormedPlane/Existence.lean (0b12002bd624891c21ec2f3bf85eb708868f003d): nonempty_geodesicFunctional_of_axis:61, of_strip:149, exists_polarCoordinates:211, of_gromovProduct_lt:256, HasNonTreeFunctional.nonempty_geodesicFunctional:303.
- src/New/Model/Geodesic/Basic.lean (f45be17bc94188d1973a3346e7741c8abfa0a636): HasSpeedAlong.comap_add_smul:62, GeodesicFunctional.comap_le_rpow_mul_rpow:111, comap_add_const:120, curvature_pos:151, IsCurved:184. src/New/Model/Geodesic/NormedPlane/Minimal.lean (8b77c2ec60eb939d1ed12acf5463509d79cc85b1): exists_isMinimal:40, rpow_le_comap_smul:54, IsMinimal.isHomogeneous:66, HasNonTreeFunctional.exists_isCurved_isMinimal:86.
- src/Lib/Convex/SecondOrder.lean (5dcfdae470eef21f7cfe3ea8462a6fb3528556f9): Seminorm.exists_tendsto_mul_sub:50, exists_nearly_straight_paths:75. Classical Alexandrov's second-order differentiability theorem checked against Evans–Gariepy, *Measure Theory and Fine Properties of Functions* (1992), ch.6, Theorem 1 [university-hosted copy](https://eclass.uoa.gr/modules/document/file.php/MATH855/Evans%20L.C.%2C%20Gariepy%20R.F.%20-%20Measure%20theory%20and%20fine%20properties%20of%20functions-CRC%20%281992%29%20%282%29%20%281%29.pdf#page=248). This theorem concerns finite convex functions on Euclidean space, holds almost everywhere with a quadratic Peano expansion; it does not itself imply positive curvature. Source internal proof at src/Lib/Convex/Alexandrov.lean (3fb43a96eccd0774aadb4869f81e662f77f17cc5) not independently kernel-checked.

## 2. Grid averaging lemma (independent proof)

Let V be a real vector space and nu a seminorm. Let A be a translation-closed class of pseudometrics on V. Assume for any finite indexed family p_b,v_b, b=1,...,m, one metric d in A satisfies
    sum_b d(p_b,p_b+v_b) >= sum_b nu(v_b) - m c
for a fixed finite c>=0. (A negative c may be replaced by zero.) Then for every epsilon>0 the same statement holds with c replaced by epsilon, **without** assuming any d translation invariant or convex; a translated metric may be chosen.

For m=0 nonemptiness suffices. For m>=1 choose integer N>=1 with c/N<=epsilon. For k in {0,...,N-1}^m put a_k=sum_b k_b v_b. For each b and fixed k_j, j!=b, use a long segment starting at p_b+sum_{j!=b} k_j v_j with displacement N v_b. Apply the original property to the m N^(m-1) indexed long segments simultaneously. Their total d-length is at least
    N^m sum_b nu(v_b) - m N^(m-1)c.
By triangle inequality their sum is no greater than the sum of lengths of the N short pieces of each. Reindex the pieces by k, including labels even if shifts coincide or some v_b=0:
    sum_k sum_b d(p_b+a_k,p_b+a_k+v_b) >= N^m (sum_b nu(v_b)-m c/N).
Thus some k achieves at least the right-hand mean. Translate d by a_k. No division by a vector or linear independence assumption. This is a full abstract proof of the metric component of IsLong.of_pos, assuming source translation-closure and the simultaneous lower bound. It does not prove those premises.

Exact rational finite test of the grid counting, triangle chain, long-segment estimate and selected-shift bound: V=integer lattice, nu=taxicab, d(a,b)=||phi(a)-phi(b)||_1 with phi(x)_i=x_i+(x_i mod 3)/4, so |d-nu|<=1. The class of translates meets the input lower bound with c=1. Families include repeated/zero/dependent directions. Output 512 checks, all passed.

```python
from fractions import Fraction as F
from itertools import product
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(k,a): return tuple(k*x for x in a)
def norm(a): return sum(map(abs,a))
def phi(a): return tuple(F(x)+F(x%3,4) for x in a)
def dist(a,b): return sum(abs(x-y) for x,y in zip(phi(a),phi(b)))
def sub(a,b): return add(a,mul(-1,b))
vs=[(0,0),(1,0),(-1,1),(2,0)]
ps=[(0,0),(1,2),(-1,0),(3,-2)]
checks=0
for vv in product(vs,repeat=3):
    for pp in (ps[:3],ps[1:]):
        for N in (1,2,3,4):
            grid=list(product(range(N),repeat=3))
            shifts=[tuple(sum(k[i]*vv[i][j] for i in range(3)) for j in range(2)) for k in grid]
            short=sum(sum(dist(add(p,a),add(add(p,a),v)) for p,v in zip(pp,vv)) for a in shifts)
            long=F(0); chunks=F(0)
            for b in range(3):
                other=[i for i in range(3) if i!=b]
                for rr in product(range(N),repeat=2):
                    a=tuple(sum(rr[l]*vv[i][j] for l,i in enumerate(other)) for j in range(2))
                    start=add(pp[b],a)
                    end=add(start,mul(N,vv[b]))
                    L=dist(start,end)
                    assert L>=N*norm(vv[b])-1
                    chain=sum(dist(add(start,mul(j,vv[b])),add(start,mul(j+1,vv[b]))) for j in range(N))
                    assert chain>=L
                    long+=L; chunks+=chain
            assert short==chunks and short>=long
            assert long>=N**2*sum(N*norm(v)-1 for v in vv)
            best=max(sum(dist(add(p,a),add(add(p,a),v)) for p,v in zip(pp,vv)) for a in shifts)
            assert best>=sum(norm(v) for v in vv)-F(3,N)
            checks+=1
print(checks)
```

## 3. From averaged lower length to exact metric (conditional proof)

Assume the source midpoint and compactness properties: every admissible functional f has an isometric mean extension E to random points; with m_v(p)=the random point equally p or p+v, E distances have the exact midpoint property and Busemann convexity, while tensor log bounds are preserved under pulling E back along m_v whenever both endpoint translates satisfied the bound. These are precisely cited source properties of RandomPoint and Convexity, still upstream dependencies.

Suppose U contains the upper bound d0 for displacement v and U together with a bound 2x for displacement 2v has loss c. For a finite target family choose f witnessing c for the augmented U. Put g=E pulled back along m_v. The two midpoints m_v(p),m_v(p+v) share endpoint p+v, so their distance is <=(1/2)f.dist(p,p+2v)<=x. Thus g obeys the new displacement-v bound in every translate. Every old bound in U persists because each random outcome is the corresponding translate of f, and the mean of two quantities bounded by the same log bound remains bounded. For all p,q triangle inequality and the displacement-v bound give
    f.dist(p,q)<=g.dist(p,q)+d0,
since each endpoint moves by <=d0/2. Thus new lower loss is c+d0. Replace d0 by a nonnegative upper bound if needed (admissible classes are nonempty). Apply the grid lemma to return the loss to any positive delta.

If original U contains a bound nu(w)+e for every w, with finite e>=0 (can enlarge negative e to zero), induct on n to adjoin a bound nu(v)+e/2^n for any v at the same arbitrarily chosen positive loss delta. In the inductive step apply the nth bound to 2v (its bound is 2[nu(v)+e/2^(n+1)]), halve by the midpoint construction, and then average by the grid lemma. No single functional needs to realize an infinite succession of midpoint operations. Repeat for finitely many distinct displacements, keeping already-added bounds in U; they persist by the same two-outcome argument.

For target m>=1 segments and requested error epsilon, choose delta>0 with max(1,2m-1)delta<=epsilon and n with e/2^n<=delta. After adding the m displacement bounds, one f obeys U and has errors r_b=f.dist(p_b,p_b+v_b)-nu(v_b)<=delta, and sum_b r_b>=-m delta. Thus r_b>=-m delta-(m-1)delta=-(2m-1)delta, giving simultaneous pointwise accuracy epsilon. This sharpens the simple 2m delta bound on individual negative errors. m=0 is automatic.

Finally assume the original admissible functional class is compact and wire-distance evaluations continuous (source Compactness:71: pointwise control at basepoint from nu+e, closed bound constraints). For every finite set of pairs and epsilon>0 the corresponding closed approximate-equality set is nonempty. Their finite intersections are nonempty by taking the finite union of pairs and the minimum tolerance. The finite-intersection property gives one f for all pairs and all tolerances, hence exact equality, and all original log bounds still hold. This uses product-topology compactness, not a countable sequence or uniform convergence in all segments. The source concludes even all translates of this f obey U, stronger than merely f obeying U.

**Counterexample to dropping midpoint/structural premises:** on R^2 take d(p,q)=nu(q-p)+1 for p!=q, zero otherwise, nu an ordinary norm. This is a pseudometric (indeed a metric), translation invariant, singleton class compact in pointwise topology. Every finite family has lower loss zero and upper excess one, yet no member realizes nu. It lacks the requisite approximate/midpoint closure; distances between distinct points have infimum 1. Therefore the logical conclusion is conditional on the actual source extension and convexity theorems, not on bounded errors alone.

## 4. Independent near-straight-path lemma, with weaker classical input

Seminorm.exists_nearly_straight_paths uses second-order differentiability, but first order is sufficient. Let nu be any seminorm on finite dimensional real V, X finite, v fixed, eta>0. For v=0 the following proof also works; for nu identically zero the inequality is trivial. Choose a differentiability point u with nu(u-v)<eta/4, using density of such points by Rademacher (all finite-dimensional seminorms are Lipschitz in a Euclidean norm). Classical [Encyclopedia of Mathematics, Rademacher theorem](https://encyclopediaofmath.org/wiki/Rademacher_theorem), referencing Ambrosio–Fusco–Pallara (2000) and Evans–Gariepy (1992); no modern candidate theorem needed. The derivative g= Dnu(u) is linear, norming g(u)=nu(u) by homogeneity, and |g(w)|<=nu(w) by the seminorm triangle inequality and directional derivatives. Consequently
    0<=nu(v)-g(v)<=2nu(v-u)<eta/2.
For each fixed w, nu(Ru+w)=Rnu(u)+g(w)+o(1) as R->infinity by differentiability at u. Take s=-Ru, t=Ru. Then for each x in X,
    nu(x-s)+nu(v)+nu(t-x-v)-nu(t-s)=nu(v)-g(v)+o(1).
Choose R so the two first-order remainders sum to at most eta/2 uniformly on the finite set of w=x and w=-(x+v). The total <=eta simultaneously. No uniformity over all possible X is asserted. More quantitative if nu is second-order differentiable at u: with Hessian B, the remainder sum is (B(x,x)+B(x+v,x+v))/(2R)+o(1/R) uniformly over fixed finite X. This independently proves the exact finite-path statement needed at Segments.lean:396, not the weaving estimate.

## 5. Non-tree to curved-minimal: checked conditional implications

The non-tree seed (src/New/Seed/Main.lean, 8022616a73f5cf2a9b8df1010061312ce08728ed, theorem 116) yields four distances with strict four-point violation. The corresponding Gromov-product inequality at point 3 is equivalent by cancellation: d02+d13 greater than both d01+d23 and d03+d12 iff (0|2)_3 < min((0|1)_3,(2|1)_3). In the extended random point metric, choose rho strictly between left and right. The lower polar-coordinate bound in Existence:211 asserts radial points on rays to 0 and 2 at rho are apart by at least 2[rho-(0|2)_3]>0. By triangle inequality at least one is apart from the rho point on ray to 1. Take c that corner. The interpolating geodesic from c to 1 stays at distance >=(c|1)_3 from the common origin, by triangle inequality. Its radial strips around rho have height eta=min(rho,(c|1)_3-rho)>0, with global upper bound L|dx|+|dy|, vertical lower bound |dy| inside the strip, L=3 d(c,1) as provided by the polar-coordinate estimate. The construction is conditional on those mean/polar-coordinate bounds but does not assume the rays remain apart or have a Euclidean metric a priori.

For such strips, compactness plus continuity gives a maximizer g of sigma=d((0,0),(1,0))>0. Class closed under magnifying a subinterval [u,w] with 0<=u<w<=1 about (u,0) (distance renormalized by 1/(w-u), strip height grows). Maximality gives d((u,0),(w,0))<=(w-u)sigma. The triangle inequality through u,w and the endpoint distance sigma force equality on every such subinterval. Blow up at (1/2,0) at scales tending to zero: compactness cluster point retains all global upper bounds, gains lower bound |dy| on every fixed finite-height strip and horizontal speed sigma for every pair on axis. This is a pointwise limit, no simultaneous bounded-height threshold needed. Source's sliding theorem Basic:62 makes vertical and then horizontal translations preserve the functional. From these two families, Busemann convexity gives N(rw)<=r N(w) for 0<=r<=1, where N(w)=d(0,w); triangle inequality extends to all r>0 (divide rw into n equal pieces), reverse inequality via 1/r gives equality. Symmetry supplies negative r. Vertical lower bound and positive axis speed ensure N(w)>0 for w!=0. Thus norm properties follow, conditional on the special geometric closure, polar estimates and sliding theorem; the actual existence of a non-tree tensor functional remains unverified.

For N a plane norm, Alexandrov supplies nonzero z with second-order expansion N(z+h)=N(z)+g(h)+(1/2)B(h,h)+o(||h||^2); g(z)=N(z)>0. Pick nonzero e in ker g and unit u=z/N(z); these are independent. Homogeneity gives
    y[N(xe+yu)-y] -> kappa x^2,  kappa=N(z) B(e,e)/2,
for each fixed real x (also x=0). The ordinary norm expansion alone only gives kappa>=0, e.g. N(x,y)=max(|x|,|y|) has kappa=0 at (0,1). Positive curvature is not a classical consequence of Alexandrov or strict convexity alone.

Use the source squared-distance estimate uniform_convexity:232, r=1/2, with endpoints +/- y u and candidate near-midpoints +/- e. Let k(y)=max(y[N(e+yu)-y], y[N(yu-e)-y]), so k(y)->kappa, and D=2(y+k(y)/y). Both points are within D/2 of both endpoints by norm symmetry, whose mutual distance is 2y. Then
    4N(e)^2 <= 32^2 D(D-2y)=64^2 [k(y)+k(y)^2/y^2].
Taking y->infinity yields **kappa>=N(e)^2/1024>0**. This is a quantitative conditional consequence of the source uniform convexity constant. Rescale e by 1/sqrt(kappa); pulled-back norm has N'(t,1)=1+t^2+o(t^2) from the same expansion (y=1/|t|, x=sgn(t); both signs covered). Independent algebra, not proof of the special squared-distance estimate.

Conditional minimality: the nonempty compact class of functionals realizing this exact norm is pointwise ordered. A descending chain has a lower bound in the class: closed sets defined by being <= each chain member have the finite intersection property and compactness. Dual Zorn gives a minimal F. No continuity in the order parameter beyond closed evaluations required. Log-convexity and value <=1 with coincident legs imply F(t y,a)>=F(y,a)^t for t>=1 (apply convexity from origin to t y with weight 1/t; zero values harmless). The magnified functional H(y,a)=F(y/t,a)^t has the same norm and H<=F. Provided the source magnification preserves all functional axioms, minimality gives equality and then F(t y,a)=F(y,a)^t; 0<t<1 via reciprocal. This completes the conditional curved-minimal normalization; it does not validate the tensor-functional axioms of magnification, the seed, or the random-point duality.

## 6. Remaining arithmetic geometry step and next task

Segments.lean (a5bc64672731d81c09399b77468e84cd0b9f8858), isLong_adelicLogBounds:366, assumes contrary simultaneous deficit >2 per segment, uses rel_of_forall_lt to obtain a cheap product of wires, then near-straight paths (proved above) and sum_dist_le_sum_sub_one:309 contradict the choice m eta<1. The latter theorem is the outstanding substantive weaving/adelic step, not a formal corollary of triangle inequality. Its exact word mechanism is in Segments:89–165: positionwiseLogBounds and wordBounds record a **fixed finite set of alternatives C** at each coordinate, use isAsympRestriction_massCoeff_of_adelicLogBounds, divide all log bounds by #A to reduce lambda to lambda/#A, project via of_outcomes, then recover the power root via of_nsmul_of_finite. Need check that finite C is independent of word length, the scale and root operations respect the coefficient-mass exponent, and why of_outcomes yields asymptotic relations, not merely pointwise numeric bounds. Combinatorial Weave.lean (dea76b3b7fd46446a78253a5d4fb5fc6cd93ba08) imports Mathlib alone; card_nsmul_sum_colour:92, card_nsmul_sum_le_sum_jumps_add_moves:103 quantify balanced arrangements. Next bounded task: reconstruct the finite weave identity and the mass-coefficient/root step, then audit the non-tree functional seed and tensor duality/polar/uniform-convexity dependencies; proceed to spreading and rank limits, upper/lower heights, [ACH] and BSD local bridge.

This increment proves grid averaging and the near-straight-path lemma, with 512 exact checks, and independently reconstructs the conditional error removal, curvature and strip/maximality reasoning. Neither Lean nor lake available locally; no kernel certification obtained. No decisive mathematical contradiction and no decision required. No historical baseline promotion, paid services, or cryptographic target work.
