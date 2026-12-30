# Audit 186 — clipping path, sector ordering and finite averaging

Run 2026-12-30 (Central). Continuation of audit 185; starting private main b0296944614ba0a5f5e2ba657777b1414bb10f0e. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §6.4.2 pp.402–404, clipping path through the paragraph establishing Thm.6.8(1). Read p.405 for context, but arbitrary-input comparator estimate is left for the next audit. SHA-256 unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

**Status:** conditional reconstruction of path and finite implementation, including an explicit resolution of the outside-clipping-range active-order concern raised in audit 185. Assume the chart/metric and actual probe primitives of audits 182–185, in particular the repaired bin exchange and Lemma 6.55 and the candidate degree estimate. No new validation of arithmetic realization, BSD or cryptographic implications.

Historical comparator (pre-December-19-2026, distinct from newer claims): M. R. Bridson and A. Haefliger, *Metric Spaces of Non-positive Curvature* (Springer 1999), Prop. II.2.2, printed p.176, public University of Edinburgh copy https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=199 . Checked proposition and proof: distance between two constant-speed geodesics in a CAT(0) space is convex in the common interpolation parameter. Unconditional only for genuine CAT(0) spaces. Here the manuscript's flag metric is conditional, with pinned newer [34] common-grid and four-point estimates already inspected in audit 184. This citation supports the interpolation-error propagation below, not the existence of the underlying arithmetic chart.

## 1. Exact clipping path identities

Fix C>0, 0<eta<0.1, N>=1, K>=N^2, real normalized time t in [0,1] in round j=1,...,N; s=j-1+t. Set k(v)=clip_C(v), b(v)=min(1,C/|v|) with b(0)=1, z in [-1,1] a sector center. Write
h_c(v)=sign(v)(eta |v|-c min(|v|,C))_+ = v(eta-c b(v))_+, c>=0.
The two principal labels at p.403 are f=(j+2)v-t k(v)+z h_t(v), g=s k(v)+z h_s(v), plus common layer term (2C/K)s(xi-1/2). Storage's formula uses elapsed time s and is literally continuous at round boundaries; main j starts from (j+2+eta z)v, with additional layer initialization (2C/K)(j-1)(xi-1/2).

Away from the finitely many activity breakpoints in each finite velocity bin, differentiate:
f_t=-k(v)(1+z 1_{t b(v)<eta}), g_t=k(v)(1-z 1_{s b(v)<eta}).
For v=0 these derivatives are zero even at a breakpoint. Each absolute principal derivative <=2C; layer derivative <=C/K, so each register speed <=3C (aggregate <=3 sqrt(2) C). All labels separately nondecreasing in xi. At t=1, the principal displacement of main is
-k(v)+z[h_1(v)-eta v]=-clip_C(v)-eta z clip_{C/eta}(v).
The identity follows directly from h_1(v)=sign(v)(eta|v|-min(|v|,C))_+; for |v|<=C active contribution is zero since eta<1, and the residual is sign(v) min(eta|v|,C) for all v. Add layer term (2C/K)j(xi-1/2) relative to the original ideal main label.

Initialization: let A=(2C/K)(j-1)>=0. A(xi-1/2) can be approximated by interval averages (error <=A mesh/2 for equal bins, or <=A mesh generally). Such a zero-mean increasing staircase is exactly a sum of centered suffix steps with coefficients the consecutive nonnegative jumps: the sum has the correct jumps and mean, hence is the same function. Total duration = last minus first section <=A<=2C, and these additions are the positive step operations reconstructed in audit 183. No negative suffix move required.

## 2. Sector crossing and active ordering (including tails)

The temporary scalar shifts depend on x in (-C,C) and z, but not on v/xi: add (j-1)x-f(x,z) to main and (j-1)x-g(x,z) to storage. At v=x scores coincide in both registers (including common layer). For arbitrary main z and storage w, after these shifts the difference is
A(v)-A(x)+z[h_t(v)-h_t(x)]-w[h_s(v)-h_s(x)],
where A(v)=(j+2)v-(j-1+2t)clip_C(v).
On each linear piece A has slope either j+2 or 3-2t>=1. Thus A(v)-A(x)>=v-x for v>x, reverse for v<x. For c>=0, h_c is odd, nondecreasing and eta-Lipschitz: on nonnegative v it is (eta-c)_+ v on [0,C] and (eta v-cC)_+ for v>=C, continuous at C with slopes between 0 and eta. Hence all main values exceed all storage values by >=(1-2eta)(v-x) for v>x; reverse with absolute gap for v<x.

The intra-register slope with respect to sector index z is h_c(v)-h_c(x), where c=t or s. The exact sign claim needed on p.403 is
sign(h_c(v)-h_c(x)) = sign(v-x) 1_{c b(v)<eta}, for |x|<C and v!=x.
Proof by two cases:
- c<eta: h_c is strictly increasing everywhere (slopes eta-c inside and eta outside), and c b(v)<eta for every v.
- c>=eta: h_c(x)=0 since |x|<C; h_c(v)=0 if c b(v)>=eta; otherwise active implies |v|>C, h_c(v) has sign v=sign(v-x). This includes c=eta and all clipped tails. Thus the concern flagged in audit 185 is resolved, not a counterexample. Activity boundaries have zero time measure except trivial zero derivatives, and are removed from the finite implementation schedule below.

Within a register, active sectors are increasingly ordered in z for v>x, decreasingly for v<x; inactive sectors tie exactly. Since x avoids each finite velocity representative, the two register intervals are strictly separated. A uniformly random ordering of tied sectors gives mean offset zero within that register. It can be achieved by a single uniform random permutation of the 2m' sector perturbation ranks, independent of v; its restriction to any tied group is uniform. No velocity-dependent literal projectors are needed. On any finite compact time set away from breakpoints the positive strict gaps in all comparisons (over finite samples/representatives) have a positive minimum by continuity. Choose distinct perturbations with total span less than half this minimum and arbitrary small, preserving all strict orderings and giving a positive minimum gap even for ties. The original shifts satisfy |shift|<4C: on |x|<C, b(x)=1, main principal shift (t-3)x and storage -tx, sector term magnitude <=eta C. Perturbed shifts may be kept <10C as manuscript requires.

## 3. Exact averaged full-sector endpoint

Let m=m', each register has m sectors centered at z_i=(2i+1)/m-1, i=0,...,m-1. Sort increasing by shifted score, so low-score register occupies [0,1], high-score register [1,2]. For either register let e=+1 main, -1 storage, c=t or s. For fixed x!=v the expected midpoint of a sector (expectation over tie permutations) is
1 + (1/2) sign(v-x) [e+z_i 1_{c b(v)<eta}].
Indeed the register midpoint is 1+e sign(v-x)/2; an active within-register offset is sign(v-x) z_i/2 and a tied offset averages zero. Right endpoint q1 is midpoint +1/(2m).

For fixed right endpoint q1 in (0,2], layer xi in [0,1], W1(d)=1_{d>=q1-xi/K}, d in [-1/K,2]. Its integral over d is 2-q1+xi/K. The p0(d) in audit 185 is the mean of 1_{d>=y-r/K} with independent uniform y in [0,2], r in [0,1]; integrating in d yields 1+1/(2K). Thus exactly
integral (W1-p0) dd = 1-q1+(xi-1/2)/K.
For x uniform on (-C,C), E sign(v-x)=k(v)/C, even outside the clipping interval. Hence averaging x and tie permutations and multiplying by 2C gives
2C E integral (W1-p0) dd = -k(v)[e+z_i 1_active] - C/m + (2C/K)(xi-1/2).
This reproduces the desired derivative (both signs) with deterministic bias -C/m in each register, not a vanishing-per-step unquantified error. The accumulated bias in a round has aggregate norm at most sqrt(2) C/m. The bias need not be canceled by a separate shift; it tends to zero in the specified outer sector limit.

## 4. Finite sampling and rigor of the time/gap schedule

For finite velocity representatives v_i, partition [-C,C] at the distinct v_i strictly inside, each interval given probability length/(2C), and choose its midpoint x. This gives exactly the same sign probabilities simultaneously for all v_i and avoids equality, including v_i=+-C. Finite uniform distribution on permutations realizes the tie means. Neither number of samples nor minimum gap is required uniform as m->infinity.

For d, let D=2+1/K. Both W1(d) and p0(d) are monotone increasing [0,1]-valued functions, so equal-mesh quadrature with k_d intervals has error <=D/k_d for either integral (oscillations telescope), <=2D/k_d for difference, uniformly over xi, velocity bins, sector and permutation. After multiplying by 2C, uniform per-register derivative error <=4CD/k_d. Midpoint samples can be used; fixed-rational weights and a finite binary interpolation tree implement any finite convex mixture in the chart, with metric error bounded by the same weighted average via CAT convexity (Bridson–Haefliger II.2.2). For arithmetic interpolation trees the coefficients must be legal real coefficients in the already assumed candidate setup, or approximated finitely at fixed tolerance.

Delete small open neighborhoods of the finitely many times at which c changes activity for any v_i, and the endpoints if needed, with total deleted measure <=rho. On each remaining closed interval the finite strict comparisons are continuous and nonzero, while inactive ties are identically zero. Choose the fixed perturbation and positive minimum gap as in §2. The derivative of each prescribed label is constant in time there (f and g affine between breakpoints). In a step of size dt take duration a=B dt, B=2C D, which is <=6C dt since K>=1, and choose dt<gap/B. All comparisons stay strict on the prescribed input at the step start including ties. W1 selected sectors preserve monotonicity and gap hypothesis of Lemma 6.55 (audit 185). The averaged target increment is a times the quadrature average W1-p0. Interpolate updates of equal duration and use Lemma 6.55 to incur aggregate error <=a/sqrt(m) (not multiplied by the number of alternatives). Comparing the output to the exact prescribed next point gives error <=a/sqrt(m) + sqrt(2)(C/m+4CD/k_d)dt. On deleted times use identity; path displacement <=3 sqrt(2) C rho aggregate. Since each actual update is nonexpansive in aggregate RMS, at each step distance to the prescribed next point is at most previous error plus this local error; strict gaps need hold only on prescribed input. This is the key induction; no assumption that actual approximations maintain the order.

With initialization error e_init, the per-round accumulated dimensionless aggregate error, in addition to error inherited at start, is bounded by
e_init + B/sqrt(m) + sqrt(2) (C/m + 4CD/k_d + 3C rho).
The bound uses total retained time <=1 and no Euler discretization error on the retained affine subintervals; time deletion accounted separately. For N fixed sum over N rounds. Set e_init,rho,1/k_d small for each m (and choose finite dt after positive gap fixed); then m->infinity makes the errors vanish. Total duration per round <=B+2C<=8C; skipped times only lower it. Thus with conditional H from audit 185 the literal cumulative displacement/degree bounds in Thm.6.8(1) follow from audit 184: on each participating register threshold slack <=8C delta in a round; total degree loss <=8CN delta H in slot-length units. This counts the two-register probe degree in H as in the candidate definition; if normalized per participating mean, the copy factor must be included in H. No extra paid/CI jobs used.

## 5. Quantization and order of limits

V in L2 by audit 184. For any m choose a bounded finite interval quantization v(V) such that ||V-v||_2<=1/m, by clipping tails and finite mesh; choose m dyadic sector centers z(u) with |u-z|<=1/m. For each c>=0, h_c is eta-Lipschitz and |h_c(V)|<=eta|V|. Thus on t in [0,1], j<=N,
||f(V,u)-f(v,z)||_2 <= (j+2+t+eta)||V-v||_2 + eta||V||_2/m.
The corresponding bound for g is (s+eta)||V-v||_2 + eta||V||_2/m. This holds via splitting the difference at h_c(V) and |z|<=1; no pointwise boundedness of actual V required. The layer term does not depend on V or u. Finite path labels on bins are bounded at fixed m. Aggregate error to ideal initial flags from this quantization is O_N((1+||V||_2)/m), and final main displacement converges in L2 to
-clip_C(V)-eta u clip_{C/eta}(V)+(2C/K)j(xi-1/2).
This is the dimensionless label in delta units; multiply by delta/epsilon to obtain the displayed (6.3) displacement if the slot chart is valid. The proof uses first standard parts at fixed real epsilon and fixed m, then tangent along dyadic epsilon->0 for fixed m and chosen finite schedule (allowed to depend on fixed inputs/parameters, not arbitrary future flags), and only then m->infinity. No growing-sector uniform gap or diagonal limit asserted.

## 6. Exact finite controls

Executed Python 3 rational arithmetic: 37,080 crossing/active-order cases across positive/negative, inside/outside clipping values and breakpoints; 8,400 averaged endpoint identities computed from actual shifted score ranks on finite x laws including ties; 2,340 main endpoint displacement identities. All passed, no floating error. These checks support the real-variable identities only, not arithmetic probe realization. Reproducer:

```python
from fractions import Fraction as Q
from itertools import product
def clip(v,C): return max(-C,min(C,v))
def sign(v): return (v>0)-(v<0)
def h(c,v,C,eta): return sign(v)*max(Q(0),eta*abs(v)-c*abs(clip(v,C)))
def b(v,C):return min(Q(1),C/abs(v)) if v else Q(1)
def f(j,t,v,z,C,eta):return (j+2)*v-t*clip(v,C)+z*h(t,v,C,eta)
def g(j,t,v,z,C,eta):return (j-1+t)*clip(v,C)+z*h(j-1+t,v,C,eta)
def shifted(j,t,v,x,z,C,eta,k):
    fun=f if k==0 else g
    return fun(j,t,v,z,C,eta)-fun(j,t,x,z,C,eta)+(j-1)*x
n=0
for C,eta,j,t,v,x in product((Q(1),Q(3,2)),(Q(1,16),Q(1,32)),
    range(1,4),(Q(0),Q(1,32),Q(1,16),Q(1,2),Q(1)),
    [Q(i,4) for i in range(-16,17)],[Q(i,8) for i in range(-11,12)]):
    if abs(x)>=C or v==x:continue
    for z,w in ((Q(-3,4),Q(3,4)),(Q(3,4),Q(-3,4))):
        a=shifted(j,t,v,x,z,C,eta,0)-shifted(j,t,v,x,w,C,eta,1)
        assert sign(v-x)*a >= (1-2*eta)*abs(v-x)
    for c in (t,j-1+t):
        active=c*b(v,C)<eta
        assert sign(h(c,v,C,eta)-h(c,x,C,eta))==sign(v-x)*int(active)
    n+=1
print(n)
n=0
for C,eta,j,t,m,v in product((Q(1),Q(3,2)),(Q(1,16),),range(1,4),
    (Q(0),Q(1,16),Q(1,2),Q(1)),(1,2,4),[Q(i,4) for i in range(-12,13)]):
    z=[Q(2*i+1,m)-1 for i in range(m)]
    cuts=sorted(set([-C,C]+([v] if -C<v<C else [])))
    means=[Q(0) for _ in range(2*m)]
    for l,r in zip(cuts,cuts[1:]):
        x=(l+r)/2; w=(r-l)/(2*C)
        vals=[shifted(j,t,v,x,zz,C,eta,k) for k in range(2) for zz in z]
        for i,score in enumerate(vals):
            low=sum(q<score for q in vals); eq=sum(q==score for q in vals)
            means[i]+=w*Q(2*low+eq+1,2*m)
    for k in range(2):
        c=t if k==0 else j-1+t
        for i,zz in enumerate(z):
            target=-clip(v,C)*((1 if k==0 else -1)+zz*int(c*b(v,C)<eta))-C/m
            assert 2*C*(1-means[k*m+i])==target
            n+=1
print(n)
n=0
for C,eta,j,v,z in product((Q(1),Q(3,2)),(Q(1,16),Q(1,32)),range(1,4),
    [Q(i,4) for i in range(-32,33)],(Q(-3,4),Q(1,4),Q(3,4))):
    assert f(j,Q(1),v,z,C,eta)-f(j,Q(0),v,z,C,eta)==-clip(v,C)-eta*z*clip(v,C/eta)
    n+=1
print(n)
```
Expected stdout 37080, 8400, 2340 on separate lines. No Lean run or cryptographic testing.

## 7. Next obligation

Continue pp.404–405, arbitrary-input comparator bounds and uniform filter set in Thm.6.8(2). Check smooth even matrix-log shear estimate with explicit parameter assumptions, centered pairing comparison (6.10), four-point comparator switch, aggregate duration and tail tau, and literal uniformity even with large beta_in. Then one-slot law and §6.5.1 common quotient Proposition 6.17. Actual legal arithmetic return/projector/probe hypotheses, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global gap found here. Historical baseline unchanged.
