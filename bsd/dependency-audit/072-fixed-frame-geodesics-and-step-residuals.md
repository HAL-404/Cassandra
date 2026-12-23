# 072 — Fixed-frame geodesics, step lattice limits and exact residuals

Date 2026-12-23 Central. Read current RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research log (f6cb88440993d8f5c42aab25d11578430120d8ba) and audit 071 (55714bddf32d55900c24129482513d111f65a5ee). This continues the outstanding indirect analytic dependency of the candidate BSD manuscript, not a rank-equality proof. Uploaded manuscript SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; pdftotext -layout line 568 again identifies [66, Thm. 5.8] and [67, Thm. 1.3]. Historical baseline unchanged. Lean executable unavailable; paper-level conditional verification only.

## Sources and assumptions

Candidate source revision pinned to 6b1a33c1a32933e35fb9584b09ac00f74f4eea16 (public dependency, no upstream writes):

- [src/New/Model/Gaussian/LogVolume/Realization.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Realization.lean), blob f186cda5c2c209c678fe6e7447acf94ae2914d17.
- [src/New/Model/Gaussian/LogVolume/Convexity.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Convexity.lean), blob c241cd9817b924a765decb2b0a525834d26ebe74.
- [src/New/Model/Gaussian/LogVolume/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean), blob b4f36ec1516778a63456fb5d715861821072fe62.
- [src/Lib/Convex/Bounded.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Convex/Bounded.lean), blob 5f67ecb352e3df7a90f1b7adc55e69d721698d35.
- [src/Lib/ValuedLattice/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/Basic.lean), blob 8ecf67febe31013f813dbf6b509b4fca6a3a69f7.
- [src/New/Model/Gaussian/Model/Steps.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean), blob 2d5c28acd43e4be4d0356815d0f36256b924ef21.
- [src/New/Foundations/Place/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Basic.lean), blob 603aef174b54ebc78575fbe33d729e160328a437.
- [src/New/Foundations/Place/GenericFibre.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/GenericFibre.lean), blob f1a637d74a618dc8d7641598ce17ca834aa1ff64.

Pre-2026-12-19 background, separate from proof claims: R. T. Rockafellar, *Convex Analysis* (Princeton 1970), §8, [book record](https://www.jstor.org/stable/j.ctt14bs1ff); D. P. Bertsekas, *Convex Optimization Theory*, §1.4.1, pp. 50–52, [author's MIT text](https://web.mit.edu/dimitrib/www/Convex_Theory_Entire_Book.pdf#page=63) describes constancy directions of closed proper convex functions in finite dimension. We do not import a finite-dimensional theorem into the potentially infinite-dimensional frame: the direct algebraic proof below requires real-valued convexity on the entire vector space and works without a topology.

Let L be a metric lattice with strictly increasing real modular value v, d(A,B)=v(A∨B)-v(A∧B), and E a real vector space. For a fixed frame let u:E→L, v(u(a))=h(a) linear, and F(a0,a1,a2,a3)=v(join_i u(ai)) convex on E^4. These assumptions are conditional on the convex log-volume and realization axioms of 070–071. They do NOT assert a common basis or distributivity.

## 1. Translation in a convex function (Bounded 23–68)

For a real-valued convex function f on the whole E, suppose f(tw)≤tc for every real t. Then g(t)=f(x+tw)-tc is convex and g(t)≤f(2x)/2 by the midpoint inequality at 2x, 2tw. A convex function on the whole real line bounded above is constant: for a<b, compare b to a and a+s(b-a), s>1, yielding g(b)≤g(a)+(M-g(a))/s; let s→∞ and reverse a,b. Thus f(x+tw)=f(x)+tc for all t. No continuity on E is assumed. Both signs of t and global convexity matter; f(t)=max(-t,0) is zero on the nonnegative ray but not affine on the whole line.

Applied to F with w=(a,a,a,a), diagonal F(tw)=t h(a), so translating all four arguments by a raises F by h(a). Restricting to duplicated arguments proves the same for the join of two.

## 2. Segment theorem, stronger equalities and a residual estimate

(Convexity 37–52.) More generally let v(u(a)) concave and G(p,q)=v(u(p)∨u(q)) jointly convex. For r=(1-t)p+tq with 0≤t≤1 put A=u(p), B=u(q), C=u(r). Set J=A∨B, D=A∨B∨C, H=(A∨C)∧(B∨C). Convexity on (p,p),(p,q) and (p,q),(q,q) gives:

v(A∨C)≤(1-t)v(A)+t v(J),
v(C∨B)≤(1-t)v(J)+t v(B).

Concavity gives (1-t)v(A)+t v(B)≤v(C). By modularity, v(H)+v(D)≤v(C)+v(J). Since H≥C and D≥J, the two nonnegative differences both vanish. Strict monotonicity gives H=C AND D=J. In particular A∧B≤C≤A∨B (the first inequality follows from A∧B≤H). Moreover each of the two convex inequalities is equality, because the sum of their nonnegative slacks plus the nonnegative concavity slack must vanish. When v(u(a)) is affine this implies d(A,C)=t d(A,B) and d(C,B)=(1-t)d(A,B); restricting to any subsegment proves constant-speed geodesics. This strengthens the source's required one-sided meet statement, which did not need the speed formula.

Quantitative variant, independent of any approximate convexity of the entire family: suppose the two displayed convex inequalities have additive nonnegative errors ε1, ε2 and the displayed concavity inequality has error δ≥0. Then

0 ≤ d(H,C)+d(D,J) ≤ ε1+ε2+δ.

The triangle excess d(A,C)+d(C,B)-d(A,B) equals 2[d(H,C)+d(D,J)] by modularity and the distance formula, hence is at most 2(ε1+ε2+δ). No numerical or compactness hypothesis; the bound uses only those three inequalities and the metric-lattice axioms. With affine values and exact inequalities it is zero. This is a derived quantitative statement, not an assertion of novelty in the literature.

## 3. Anchored segment theorem and its dual

(Convexity 61–87.) Fix b,r and define w(a)=u(b-r+a)∨u(a). Translation lemma gives v(w(a))=v(u(b-r)∨u(0))+h(a) since its two arguments are translated together. The two-point join volume for w is a restriction of F along an affine map of E×E (duplicates not required). Apply section 2 to w(p),w(r),w(q); since w(r)=u(b)∨u(r), the exact upper meet inequality is

(u(b)∨u(p))∧(u(b)∨u(q)) ≤ u(b)∨u(r).

There is no unjustified distributive transformation. In the order dual replace v by -v: joint concavity of the meet of four and linear single values yield

u(b)∧u(r) ≤ (u(b)∧u(p))∨(u(b)∧u(q)).

Realization 186–243 supplies the convexity assumptions: express join of four as the relative image of a box of three with the row (1,1,1) and the fourth generator as target. The bordered matrix is surjective, and pulling back along the coordinate-selection linear map preserves convexity. For meet of four use the diagonal map to three copies and the relative-preimage operation; modularity expresses its value as the sum of four shifts minus a convex relative-image value. This is concave. It is valid even if the completed lattices are not concrete modules with a common basis. Realization 247–252: HasOrderGE(a,e) means the bordered image a o + B_e has value v(B_e) (Basic 77–79); since it contains B_e, equality holds, giving the asserted hom. This is not a claim that every scalar satisfies every order bound.

## 4. Layers, ray limits and exact conditions residual

Steps 63–192; Place.Basic 209–256. Write B_n=π^n o, U(a)=u(a), L_n(a)=(B_0∧U(a))∨B_n=B_0∧(U(a)∨B_n), with the second equality modular since B_n≤B_0. Apply the anchored meet estimate with anchor B_n then intersect B_0; apply the dual with anchor B_0 then join B_n. Thus L_n(r) lies between the meet and join of L_n(p), L_n(q). On a ray of nonnegative scalar multiples, for s≤t, s a is between 0 and t a; L_n(0)=B_0 is top of the interval, so L_n(t a)≤L_n(s a). All values lie in [-n,0]. Completeness from 071 gives a unique limit S_n(a): for η>0 choose a term within η of the infimum of the values; any two subsequent terms are comparable, with distance at most η. Order is closed (join is continuous). Exact depthwise residual:
    
d(L_n(t a),S_n(a))=v(L_n(t a))-inf_{s≥0}v(L_n(s a)).
    
Positive scaling of a does not change S_n because multiplication of t by a positive constant is cofinal. For right continuity in the shift β, if an object Z lies below S_n(x,β) for every β>α, it lies below each finite-t layer there. The finite-t layer is continuous in β (lattice shift distance equals shift difference, layer is contractive). Taking β↓α first, then t→∞, gives Z≤S_n(x,α). No exchange of uniform limits. For the ray identity, depthShift(s,l) applied to L at depth s+n+l equals L at depth n with shift increased by s (Place.Basic layer_layer and twist: exact). It commutes with the limit by contraction/continuity. For any β>α and t≥s/(β-α), the intermediate shift tα+s is between tα and tβ. Hence S_n(x,α)≤depthShift(S(x,α))_n≤S_n(x,β); apply the right-continuity just proved. This verifies the IsRay relation at every fixed triple of depths. Midpoint segment law passes to limits using joint contraction and closed order. For step rays this gives the interval law by pointwise order and the universal lower/upper bounds, not by assuming ray joins are computed pointwise.

Steps 280–305: at fixed v and D≥B_n in the target, v maps the source B_n into D (ball is respected by every coefficient matrix). Hence adding source B_n to integral input X leaves E_v(X,D) unchanged. Layers and boxes commute by their product universal properties. Product volume and join of boxes give d(box A_i,box B_i)=sum_i d(A_i,B_i); then the defect estimate in 071 bounds the finite-t conditions error by the sum of depthwise residuals above. In fact finite layers dominate step layers so the error is nonnegative. No uniform rate in t is implied.

## 5. Further explicit residual for homogeneous log-volume

Assume additionally GaussianLogVolume.homogeneous, Basic 138–144. For a fixed label p define M(r)=pairLogVolume(p,r). M is convex in r (fixed frame), nondecreasing, 1-Lipschitz: joining with U(0,r) is contractive and v is 1-Lipschitz. By Place.Basic 236–237, v(L_n(t p))=pairLogVolume(t p,-n)-pairLogVolume(t p,0). Homogeneity gives, for n>0 and t>0,

v(L_n(t p)) = t [M(-n/t)-M(0)] = -n q(n/t),
q(z) = [M(0)-M(-z)]/z.

Convexity and monotonicity give 0≤q(z)≤1 and q(z) increases as z decreases to 0. Let D_- = lim_{z↓0}q(z)=left derivative of M at 0 (finite, monotone limit). No differentiability at 0 required. Then

v(S_n(p))=-n D_-,
d(L_n(t p),S_n(p))=n[D_- - q(n/t)].

This gives a computable residual if the derivative is independently bounded. With GenericFibre.val_ray (93), dim step(p)=1-D_- at depth one. For n=0 the layer and step both equal B_0. For t=1 this recovers Steps.pairLogVolume_sub_le (266–274) and identifies its precise slack. Optional rate conditional on a separate modulus: if 0≤D_- -q(z)≤C z^γ for 0<z≤z0 then the residual is ≤C n^(1+γ)t^(-γ) whenever t≥n/z0. Neither a modulus nor uniform convergence over labels has been established. A centered diagonal two-coordinate toy label (-1/(2t),+1/(2t)) at n=1 has residual exactly 1/4 at scale t, independently of t. This rules out a uniform decay from these diagonal convexity/homogeneity facts alone, not a counterexample to the full Gaussian tail or seed premises. The toy model uses normalized sum of coordinate maxima/minima, NOT an asserted realization of the candidate GaussianLogVolume on every matrix.

## 6. Exact tests

Python 3 standard library; every value uses rational arithmetic. The coordinate lattice Q^k has join=max, meet=min, v=mean. Tests cover segment inequalities, both anchored directions and exact geodesic speed, the depthwise derivative residual, monotone decrease, and the centered toy obstruction. Initial test script diagnosed an accidental int/int float conversion in the mean and was corrected to Fraction before all recorded counts. Reproducer:

```python
from itertools import product
from fractions import Fraction as F
def join(*xs): return tuple(map(max,zip(*xs)))
def meet(*xs): return tuple(map(min,zip(*xs)))
def val(x): return F(sum(x))/len(x)
def d(x,y): return val(join(x,y))-val(meet(x,y))
def layer(x,n): return join(meet(x,(0,)*len(x)),(-n,)*len(x))
def step(x,n): return tuple(0 if a>=0 else -n for a in x)
def le(x,y): return all(a<=b for a,b in zip(x,y))
X=list(product(map(F,range(-2,3)),repeat=2))
ct=0
for p,q,b in product(X,repeat=3):
    for h in (F(1,4),F(1,2),F(3,4)):
        r=tuple((1-h)*a+h*z for a,z in zip(p,q))
        assert le(meet(join(b,p),join(b,q)),join(b,r))
        assert le(meet(b,r),join(meet(b,p),meet(b,q)))
        assert d(p,r)==h*d(p,q)
        assert d(r,q)==(1-h)*d(p,q)
        ct+=1
ct2=0
for x in product((F(-2),F(-1,5),F(0),F(1,5),F(2)),repeat=3):
    for n,t in product(range(1,5),range(1,8)):
        y=tuple(t*a for a in x)
        M=lambda s:val(join(x,(s,)*len(x)))
        D=F(sum(a<0 for a in x),len(x))
        sec=(M(0)-M(-F(n,t)))*t/n
        assert val(layer(y,n))==-n*sec
        assert val(step(x,n))==-n*D
        assert d(layer(y,n),step(x,n))==n*(D-sec)>=0
        assert d(layer(tuple((t+1)*a for a in x),n),step(x,n))<=n*(D-sec)
        ct2+=1
for t in range(1,101):
    x=(F(-1,2*t),F(1,2*t))
    assert d(layer(tuple(t*a for a in x),1),step(x,1))==F(1,4)
print(ct,ct2,100)
```

Observed stdout: `46875 3500 100`. 46,875 anchored/metric cases (four checks each); 3,500 residual cases (four checks each); 100 centered nonuniform examples. No approximation, curve targets, key material, or external computation. These do not substitute for the proofs above.

## 7. Scope and next task

Conditional PASS on fixed-frame segment geometry, the step-layer limit and ray identity with the stated place/metric axioms, and the quantitative residual formula conditional on homogeneity. The generic fibre construction and its image growth-rate dependency (GenericFibre.lean 33–67, 131–138 invoking IsRay.tendsto_val_mapSup_div), followed by the exact multidimensional depth scaling and variance/model comparisons (Steps 236–367 and downstream OfLogVolume), remain to audit. No claim of independent proof of non-tree seed, ERH, or BSD; no decisive global contradiction. Historical baseline untouched.
