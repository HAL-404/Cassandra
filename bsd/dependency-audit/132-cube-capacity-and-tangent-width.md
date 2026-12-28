# 132 — Cube capacity, normalized spectral extension and tangent width

2026-12-27 Central. Continued 131, main b4954c2b03e2eff28a2ca05e4d0cc66942832a44. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, current log 02de5acdeca7b6309a9a10b88f729f0368963a58, audit 131 blob 73f6b02b5116dae4b497cb345ca392d88937f504; compared 010, 011, 075, 128. Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, pp.11–12 reference [66,67] for [36,34] restriction families. Historical baseline untouched.

## 1. Sources and exact conditional scope

[36] Dec 19 2026 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521. Section 6.2.5, 13657–13975: resource measure 13691–13781, convex-region width 13782–13840, cube loss 13841–13965, asymptotic capacity 13966–13975. Section 6.2.6 begins at 13976. Strict comparison at 13345–13410, metric extension ending 13552. This increment audits the cube control tensor, not the entire branching induction.

Resolved the missing [HC] dependency in 131: [36] bibliography 47742–47747 explicitly identifies OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, Nov 24 2026. [prices.tex 202–246](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/prices.tex#L202), blob c4ba5f4af752f741aee3d6a53f0d0cb76092059c, contains convex-patch width derivation. [product.tex 51–91](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/product.tex#L51), blob a23099e8f89e0e9e2754c9776abe6dc96578fcc0, matches four-corner and exchange argument referred to in 131. [AR] [pinned main.tex 793–885](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L793), blob 0a77d073455e0aad605714aed0fc009598b633a6, Theorem 4.2 flat diagonal law and patch proof. These are candidate manuscripts even if dated before Dec 19; no promotion to established baseline or dependence on HC's circuit lower-bound conclusion.

Historical sources checked separately: Rademacher differentiability for Euclidean Lipschitz functions, Evans–Gariepy (1992) as cited in [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Rademacher_theorem) and [2017 University of Tennessee notes](https://web.math.utk.edu/~afreire/teaching/m448s17/Rademacher.pdf); Bridson–Haefliger (1999), *Metric Spaces of Non-Positive Curvature*, [II.2.13, p.182](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=205) gives comparison context for flat strips and bounded convex distance. We prove the needed flat-plus-point statement below directly, since a flat strip theorem for lines alone does not give it. Sturm (2003) midpoint inequality as in 131.

Assume countable trivially valued field K (source number field), an actual compatible ordinary tensor functional H on the old space containing an isometric whole Euclidean n-flat, n>=1, with binary log units, transport bounds, product and width-indexed direct-sum rules. Further premises: ordinary strict spectral comparison with subexponential direct-sum overhead (constant overhead as claimed at 13345–13410 suffices); spectral compactness and extension to complete CAT(0) spaces; joint geodesic convexity, width monotonicity, convex-hull invariance, intersecting submodularity, and preservation under rescaled pointed ultralimits; all-dimensional whole-flat Gaussian normalization. These are retained assumptions, not implied by the earlier verified planar normalization. A countable field is important to the single normalized spectral point argument. No adelic height condition is proved here.

## 2. Resource extension, including the zero-width sector

Let N=2^n, u_i the vertices (all signs)/sqrt(n), o origin. For positive integers a,b, define M as the supremum of H(V)/k, k>=1, on tensors V=sum_(c=1)^(2^(ka)) e_c tensor prod_i v_ic, v_ic in K^(2^(kb)), V nonzero. All coordinates finite. Unit extraction and wire transport give 0<=M<=Nb. At finite old party set containing cube and origin, introduce auxiliary parties y_i, and R the product of the a-bit diagonal on {o,y_i all i} and b-bit wires y_i to u_i. Let Delta be old full binary diagonal. Let S denote compact spectrum on enlarged parties with ordinary exact restriction preorder.

Every nonzero tensor has spectral value >=1 (unit extraction), upper bounded by a finite sum of units; logs continuous and bounded for each fixed nonzero test. Delta R supplies full enlarged binary diagonal: restrict the two shared indices of Delta and the a-bit diagonal to two values each, match them at their common origin by a local equality map, and fix the b-bit wire factors to unit entries. Thus g_Delta+g_R>=1 where g_T=log_2 phi(T), phi in S. In the space of finite nonnegative measures on S, impose int g_T=H(T) on all old tests and int g_R<=M. Including Delta equality bounds total mass by H(Delta)+M. If unsatisfiable finite intersection compactness already gives a finite subsystem. Encode equality by signed inequalities and retain positive Delta,R bounds.

For these finitely many test functions g_i let C={int g dmu+s: mu>=0, s in nonnegative orthant}. This convex cone is closed: along a converging sequence of bound vectors, the positive Delta and R coordinates bound mass uniformly, hence a subnet of measures converges weakly; continuous test integrals converge, and slack stays nonnegative. Strict separation of prescribed bound vector c outside C yields weights alpha_i>=0 (by slack directions), alpha·c<0, and sum alpha_i g_i>=0 at every spectral point (Dirac measures). Add sufficiently small positive increments on positive Delta and R coordinates, whose sum is uniformly >=1; strict negative alpha·c remains. Approximate by rationals preserving coefficient nonnegativity and uniform strictness using the finite bounded tests. Clear denominators. Positive coefficient of R now j>0; collect positive and negative old coefficients into old tensor products A,B. We have phi(R^j A)>phi(B) everywhere but jM+H(A)<H(B).

Apply strict comparison to obtain l-th power of B by restricting a direct sum of C_l copies of (R^j A)^l, with log C_l=o(l). At each new party each summand's local map is a covector on the common index and its wire factors, since the target has only dummy factors there. For each common index c it produces exactly a vector v_ic at u_i, so contracted R^(jl) is of the required V form with k=jl, or zero. Original-party maps then restrict V tensor A^l; restriction and sum bound give lH(B)<=jlM+lH(A)+W_old log C_l. Zero summands omitted. W_old fixed, so divide by l, contradiction. This does not assume that a moment measure is itself a single tensor functional.

Normalize w_phi=g_Delta and w0=H(Delta)>0 (the old cube has positive diameter). Reweight mu by w_phi/w0 to get probability Q. On w_phi=0 every old nonzero tensor T has g_T=0: T is supplied by an old full diagonal of some finite size m (sum of simple tensors), itself supplied by Delta^ceil(log_2 m); also T supplies unit. The normalized means of Z_T=g_T/w_phi under Q therefore equal H(T)/w0, even if the original mu has positive mass on zero-width sector. For old direct sum T⊕1, with tags at every old site, log phi(T⊕1)/w_phi=log_2(1+2^Z_T) using the intrinsic direct-sum law (which follows by finite power histogram argument of 010,130). Global H obeys same formula with width w0. Strict convexity then forces Z_T=H(T)/w0 almost surely (both expectations finite, no boundedness near w_phi=0 required). Countable K, finite parties and finite dimensions imply countable old tests. Intersect the full-Q-measure equalities. The nonnegative random variable Rvalue=w0 g_R/w_phi has Q-expectation int_(w_phi>0) g_R dmu<=M. Hence some point in that full-measure set has Rvalue<=M: otherwise its strictly positive excess over M would have positive expectation. The normalized enlarged functional w0 log phi/w_phi extends H exactly on old tests and has resource cost <=M. This accounts for the possible zero-width sector and the order of separation, normalization and selection.

Individual new-old distances bounded through R by M/b and old distances. For finite unions of old parties the same argument applies with same M; restricting enlarged functionals to a fixed test family yields bounded value intervals by transport and unit extraction. Closed finite-test constraints (including intrinsic direct sums with width zero interpreted as max) and product compactness therefore allow one extension over all old sites, then the assumed complete CAT(0) metric extension. This proves the conditional resource inequality:
    a W({o,y_i}) + b sum_i d(y_i,u_i) <= M.

## 3. Flat-patch width and exact tangent geometry

For a nonempty A contained in convex hull(S), W(S union {z})-W(S)<=W(A union {z})-W(A), because one may adjoin A to S at zero cost then apply intersecting submodularity. The convex patch formula at [36] 13782–13840 follows under whole-flat law: at relative interior y tangent limit contains entire affine-span flat, hence W(y+hE)/h tends to Gamma(E)=sqrt(2pi) E max_(x in E) g·x. This limit exists by convexity from coincident sites and transport; every ultralimit has that value. For distinct x_i centered at relative interior, f(t)=W({t x_i}) is convex, Lipschitz, f'(0+)=Gamma({x_i}). For fixed t in (0,1), add (t+h)x_i to tS, comparing marginal to t x_i+h R t(S-x_i). Divide by h and use tangent formula at t x_i. For fixed R, the bound is sqrt(2pi) E(g·x_i - R t max_j g·(x_j-x_i))_+. As R tends to infinity, dominated by (g·x_i)_+, only the unique maximizing vertex contributes; max g·x_i>=0 since 0 in hull. Sum gives f'(t+)<=Gamma(S). Convexity and endpoints yield exact patch law (no homogeneity assumption on original H). This argument still needs whole-flat normalization in every dimension, not only 128's plane.

Now let y_i be arbitrary in complete CAT(0) extension and x_i a common translate of u_i. Rademacher: z->d(z,y_i) restricted to flat is 1-Lipschitz, hence differentiable a.e. One common arbitrarily small translation avoids finitely many null sets and coincidences. Put l_i=d(x_i,y_i)>0 and a_i its Euclidean gradient (norm<=1); let x_i(h)=[x_i,y_i]_h. Take a pointed rescaled ultralimit at x_i, scale 1/h, along h->0. For each fixed z in flat, the CN squared-distance comparison and differentiability give
    d_lim(z,v_i)^2 <= |z|^2+l_i^2+2 l_i a_i·z,
where v_i is limit of x_i(h), the flat origin is x_i, and d_lim(0,v_i)=l_i. The two upper bounds at z,-z sum to 2(|z|^2+l_i^2). Applying CN at flat midpoint 0 yields the opposite bound on that sum. Both are therefore equalities separately. Distances to the full flat are precisely Euclidean for point p=(-l_i a_i, l_i sqrt(1-|a_i|^2)) in one additional dimension.

Here is a direct proof of the flat-plus-point hull claim. In any CAT(0) space with a flat F and point p having these Euclidean-model distances to all F, let P_s(z)=[p,z]_s, 0<=s<=1. The CN upper bound for d(P_s(z),z+w)^2 is the model squared distance. Applying it also to z-w, the sum must be equality by CN at their flat midpoint z and exact distance d(P_s(z),z)=(1-s)d(p,z). Thus distances to all flat points are exact. For fixed s, triangle inequality using a flat point tending to infinity along z-z' yields d(P_s(z),P_s(z'))>=s|z-z'| (difference of model distances tends to that number), and the reverse follows from geodesic convexity. For fixed 0<s<1 the function of t equal to d(P_s(z),P_t(z'))^2 minus model squared distance is convex by CN (segment speeds identical). It is zero at 0,s,1. Equality with chord at an interior point forces a convex function affine on whole [0,1]; so identically zero. Endpoints and coincident model points follow directly. Thus the hull closure is isometric to the Euclidean strip between F and p+F, including the degenerate flat case. This is not the assertion that an arbitrary point off a flat in CAT(0) has Euclidean distances to it.

The contracted points c_ij(R,h)=[x_i(h),x_j(h)]_(Rh) are defined for fixed R>=0 and h small. Rescaled distance to x_i+h R(x_j-x_i) is <=(1-Rh)l_i+Rh l_j by convexity; rescaled distance for parameters R,S tends to |R-S||x_j-x_i|. In tangent limit they trace a ray from v_i, bounded distance from R(x_j-x_i) in flat. The Euclidean ray v_i+R(x_j-x_i) lies in strip closure (take s down to zero and appropriate unbounded flat z in P_s(z)). Two rays starting at same point at bounded mutual distance have convex distance as function of parameter; on [0,infinity) a bounded convex function vanishing at zero and nonnegative must vanish. Hence they coincide. All these steps use actual geodesics and metric/functional ultralimit, not just a finite distance table.

## 4. Sharper cube loss with an explicit rate

Use joint convexity for F(h)=W({x_i(h)}): F(0)-F(1)<=-F'(0+). Monotonicity gives an upper bound on -F'(0+) by limsup_h [W(S(h) union S(0))-W(S(h))]/h. Apply marginal inequality at each i using c_ij(R,h) (convex hull of S(h)); choose common h sequence realizing limsup and a single ultrafilter, then fixed R tangent geometry above. The patch law bounds incremental quotients by
    sqrt(2pi) E(-g·v_i-R max_j g·(x_j-x_i))_+.
This is bounded by |g·v_i| times sqrt(2pi). Take R->infinity only after fixed-R tangent limit. Dominated convergence leaves event C_i that i uniquely maximizes g·x_j, with probability 1/N, determined by signs of n flat Gaussian coordinates. The extra coordinate stays independent standard normal. Conditional on C_i, g has mean with first n coordinates signs times sqrt(2/pi), and diagonal covariance 1-2/pi in flat, 1 normal. Let beta=2/pi, l=|v_i| and T=-g·v_i. Its mean mu<=l sqrt(n beta), and second moment
    E(T^2|C_i)=(1-beta)|v_flat|^2+|v_normal|^2+beta (sign·v_flat)^2
              <= l^2 (1+beta(n-1)).
Using E T_+=(mu+E|T|)/2<= (mu+sqrt(E T^2))/2 yields a stronger coefficient than the source's mean plus standard deviation bound:
    2 sqrt(n)-W({o,y_i}) <= C_n/N sum_i d(u_i,y_i),
    C_n=(2 sqrt(n)+sqrt(4n+2pi-4))/2.
Indeed translate x_i back to u_i after obtaining the estimate, using continuous distances, W(S(0))=2 sqrt(n) for every translate, and W({o,y_i})>=W({y_i}). The bound uses no assertion that all v_i share a single tangent flat; each vertex uses its own local tangent model. Source uses 2sqrt(n)+sqrt(2pi); new C_n<=2sqrt(n)+(2pi-4)/(8sqrt(n))<2sqrt(n)+1/sqrt(n) by rationalizing the square root and pi<4. This changes the relative slack in the next capacity estimate to O(1/n) instead of O(1/sqrt(n)).

Choose explicit integers a=N n^2 and b=ceil((2n+1)n^(3/2)), so bN/a=b/n^2>=2sqrt(n)+1/sqrt(n)>C_n, and <=2sqrt(n)+2/sqrt(n). Multiply loss inequality by a and combine with resource estimate:
    M>=2a sqrt(n)+(b-a C_n/N) sum_i d(u_i,y_i)>=2a sqrt(n).
Pick a nonzero V within a/sqrt(n) of supremum per k (no maximum claimed). Then
    H(V)/(N log_2 d) >= (2n-1)/(2n+2)=1-3/(2n+2),
    log_2 D/(N log_2 d)=a/(Nb)<=1/(2sqrt(n)).
The first inequality follows from H(V)/k>=2a sqrt(n)-a/sqrt(n); second from b/n^2>=2sqrt(n). Tensor powers preserve common-index form and both ratios exactly, so d can be arbitrarily large at each fixed n. The required field independent integer choice is explicit; neither the initial near-maximizer nor tensor sizes k are effective. Improved rate is conditional on the same resource/geometry premises. No claim of height compatibility of V, or a branch-permutation functional.

## 5. Exact bounded checks

Python standard library. The rational parameters beta=7/11 and 2/3 bracket actual 2/pi by elementary bounds on pi; these are tests of the quadratic inequality, not evaluation of Gaussian integrals. Tangent checks use Euclidean model only, not proof of arbitrary CAT(0) geometry.
```python
from fractions import Fraction as F
from itertools import product
from math import isqrt
moment=0
for n in range(1,6):
    for v in product(range(-2,3),repeat=n+1):
        norm2=sum(x*x for x in v)
        if not norm2:continue
        for beta in (F(7,11), F(2,3)):
            a=v[:-1]; b=v[-1]; mu2=beta*sum(a)**2
            var=(1-beta)*sum(x*x for x in a)+b*b
            assert mu2<=beta*n*norm2
            assert mu2+var<=(1+beta*(n-1))*norm2
            moment+=1
params=0
for n in range(1,1001):
    z=(2*n+1)**2*n**3
    b=isqrt(z); b+=b*b!=z
    assert (b-1)**2<z<=b*b
    assert b*b <= (2*n+2)**2*n**3
    assert F(2*n-1,2*n+2)==1-F(3,2*n+2)
    params+=1
def d2(x,y):return sum((u-v)**2 for u,v in zip(x,y))
def mix(x,y,t):return tuple((1-t)*u+t*v for u,v in zip(x,y))
p=(F(1),F(2),F(3))
points=[(F(i),F(j),F(0)) for i,j in product(range(-2,3),repeat=2)]
steps=[F(i,4) for i in range(5)]
cn=0; cross=0
for x,y,z in product(points,repeat=3):
    for s in steps:
        a=mix(p,x,s)
        assert d2(a,z)==(1-s)*d2(p,z)+s*d2(x,z)-s*(1-s)*d2(p,x)
        cn+=1
        for t in steps:
            if z!=y:continue
            assert d2(a,mix(p,y,t))==(s*x[0]-t*y[0]+(t-s)*p[0])**2+(s*x[1]-t*y[1]+(t-s)*p[1])**2+((t-s)*p[2])**2
            cross+=1
print(moment,params,cn,cross)
```
Observed stdout: 39040 1000 78125 15625. All assertions passed, zero rounding; no Lean/kernel check.

## 6. Next obligation and status

Conditional cube resource and width-loss step reconstructed, with improved finite-n rate and matched previously missing HC citation. Next: [36] §6.2.6 from 13976, audit sparse bundle lists, replacement by multiples of q under power, per-page permutation constraints, additive tensor and direct-sum law, and then height-condition preservation under folding. Need keep all-dimensional H and CAT(0) spectral extension premises; no implication from planar AH/SA laws alone. In particular no premise of [36] Thm 3.5 or BSD Prop 3.43/4.108 is thereby unconditionally verified. AR seed, all-dimensional modular comparison, AH/SA, ERH and BSD remain unestablished independently; no decisive global gap found. No security targets or cryptographic experiments.
