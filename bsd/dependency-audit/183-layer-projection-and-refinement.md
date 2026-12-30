# Audit 183 — layer closure, projection deficit, and sector refinement

Run: 2026-12-30 (Central). Continuation of audit 182, pinned private main 22824693f2fd91cbb8805c60ca90c966fa5f27d9. Read charter and latest research log before proceeding. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp. 398–399, end of §6.4.1, Lemma 6.50. SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

**Status: conditional reconstruction.** Assume the complete retained square-UI flag space, modular length and relative trace, order separation, velocity charts and compatible pairings from audits 180–182. In particular, assume all affine and concavity statements on the full L2 velocity vector space, not merely along the original finite-dimensional flat. No new arithmetic realization, rank theorem or BSD verification follows from these conditional lemmas.

## 1. Historical comparator (separate from newer candidates)

- L. Tomczak, *Advanced Probability – Lecture Notes*, Michigan 2022, §1.3 Theorem 1.1 and proof, pp. 3–4, https://math.berkeley.edu/~ltomczak/notes/Mich2022/AdvProb_Notes.pdf#page=3 . Public copy inspected: integrable conditional expectation exists uniquely up to null sets; square-integrable case follows from orthogonal projection onto L2 of the sub-sigma algebra. No claim of a uniform approximation rate for arbitrary L2 functions. The actual convergence needed below is proved directly.
- S. Sheffield, MIT 18.175 Lecture 27, conditional expectation properties (linearity, monotonicity, nested sigma algebras), slide 14, https://math.mit.edu/~sheffield/175/Lecture27.pdf#page=14 . Publicly retrieved historical comparator.
- Newer dependency [34], separated from baseline: openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, lines 12409–12595 freshly checked. Gives monotone trace-preserving translation argument for fixed-flag addition contracting directed hinges, then squared excess by integrating before standard parts; restriction/projection contraction and pairing d1 Lipschitz. This remains a new candidate dependency, not a pre-December-19 baseline theorem.

## 2. Closure of the first-layer chart, with a quantitative bound

Let nu be the velocity probability and lambda Lebesgue probability on [0,1]. Define M = L2(nu x lambda) functions having a nondecreasing representative along the layer for nu-a.e. velocity. It is a convex sublattice stable under shifts. It is closed: for an L2-convergent sequence in M choose an a.e. convergent subsequence; by Fubini, almost every velocity fiber converges for a full-measure set of layer points, where the limit preserves all pairwise order comparisons. Extend a monotone function from that full-measure set to the omitted interior points by one-sided limits (endpoints irrelevant). This yields a monotone representative a.s.

Take successively refining finite partitions with cutpoints from the prescribed dense index set, mesh tending to zero (no assumption that the index set contains actual dyadics). Average on each interval at fixed velocity. Jensen gives L2 contraction and successive ordered sections since all values in an earlier interval are at most those in a later one, a.e. For a bounded function with |f|<=B, on each interval I write its essential oscillation osc_I. Squared error on I is <=|I| osc_I^2, and the sum of osc_I over the ordered disjoint intervals is <=2B; hence
||f-A_pi f||_2^2 <= 4 B^2 mesh(pi).
This holds pointwise in the velocity before integration. For arbitrary f in M, clip at +/-B and use contraction to get
||f-A_pi f||_2 <= 2||(|f|-B)_+||_2 + 2B sqrt(mesh(pi)).
First take B large, then small mesh; no uniform rate over the unbounded L2 unit ball asserted. Each section average belongs to L2(nu) by Jensen (finite interval length >0). This establishes the desired closure without invoking an unproved martingale convergence theorem. Chart extends isometrically by completeness and finite-partition consistency from audit 182; min/max, trace and shifts pass to the limit by continuity.

## 3. Positive suffix addition and chart generation (p.398)

For H(t)=sum_i(P_i cap F_i(t)) in (6.11), with monotone sections, adding c times the binary flag of a suffix P_k (c>=0) has cut H(t)+(P_k cap H(t-c)), by the manuscript's earlier binary cut formula p.380 and the fixed-addition geometry in [34]. Modularity as in audit 182 gives P_k cap H(t-c)=sum_{i>=k}(P_i cap F_i(t-c)). Since F_i(t) is contained in F_i(t-c), the union replaces precisely the terms i>=k by the shifted cuts; the terms i<k remain unchanged. Thus on section labels the operation is f -> f+c 1_{xi>=a_k}. Refine first if a_k was not a breakpoint. For general f approximate by finite partitions including that breakpoint. Fixed-flag addition contracts both directed hinges (monotonicity, commuting with shifts, trace increasing by a fixed amount, as in pinned [34]), hence d2 by integration at representatives; addition by fixed bounded c retains UI by the triangle/overflow bound. Thus the identity extends continuously. Only positive steps used; arbitrary negative suffix addition would not preserve M.

Given bounded sections f_i, |f_i|<=B, for i>0 let h_i=-B+2B 1_{xi>=a_i}; this is obtained from the zero-origin suffix step by positive amplitude and constant shift. On bin j the join of f_0 and all min(f_i,h_i) equals max_{i<=j} f_i=f_j; terms with i>j equal -B. Clipping arbitrary sections and the closure in §2 gives generation. If T is a continuous monotone transfer preserving shifts and relative trace and agreeing on generators with the prescribed chart, then T(f join g) is at least the join of their prescribed images. Equality of relative traces, computed against a common origin, forces equality by ordered trace separation. Analogous for meet (reverse order), and continuity for closure. This uniqueness argument needs monotonicity and trace preservation on the whole domain, not just on generators.

## 4. Lemma 6.50: projection and uniform error refinement

Let q:V->V/K be an abstract quotient with positive limiting length fraction alpha. For subobjects P,F, set
D_K(P,F)=l(qP cap qF)-l(q(P cap F)) >=0
in ambient length units (qP cap qF contains q(P cap F)). By modularity and length additivity:
- l(qP cap qF)=l(F cap (K+P))-l(F cap K);
- l(q(P cap F))=l(F cap P)-l(F cap P cap K).
Indeed the preimage of qP is K+P; intersecting with F and taking q gives exactly qP cap qF; its kernel is F cap K. This proves the four-term identity rather than assuming projection distributes over intersections. Also D<=l(K): the difference is the dimension of the obstruction mapping into K/(K cap P) (equivalently the modularity identity D=l(K cap (P+F))-l((K cap P)+(K cap F))). The latter symmetry follows by expanding both via l(A+B)+l(A cap B)=l(A)+l(B).

For a flag X with threshold cuts F(t), let A(X)=integral D_K(P,F(t))dt, an unnormalized, nonnegative integrated deficit. At actual finite representatives it is finite (cuts are full/zero outside finite range). Subtracting A(X_0) at the chart origin X_0 yields exactly
b_{K+P}(f)+b_{K cap P}(f)-b_K(f)-b_P(f)
where b_Q(f)=beta(Q,C(f))-beta(Q,C(0)). All terms are finite on the retained chart by the d1 pairing bound. K compatibility and P uniform pairing make b_K,b_P linear on the full L2(nu); the remaining terms are concave by the retained-space hypothesis. If A(X_0)=0 as assumed in Lemma 6.50, taking standard parts yields a finite concave nonnegative function A on the entire vector space, vanishing at zero. Thus A(f)=0: A(f)+A(-f)<=2A(0)=0 and each term is nonnegative. More generally, if the limiting base deficit delta is finite (not necessarily zero), A is constant delta: a concave function bounded below on an entire real line is constant, by the secant-slope inequality in both tails. Therefore a finite base deficit bound epsilon transfers uniformly as A(f)<=epsilon, without growth in ||f||. This strengthened statement requires exact linearity/concavity in the limit and a finite absolute origin deficit; merely finite relative trace differences or approximate affinity on a bounded region do not suffice. For example A(t)=1+t on [-1,1] is concave/nonnegative but not constant.

At a finite splice with finitely many suffixes, q preserves sums. Let A_i=q(P_i cap F_i), B_i=qP_i cap qF_i. Then A_i<=B_i, and l(sum B_i)-l(sum A_i)<=sum_i D_K(P_i,F_i) by sequential replacement and modularity. Integrate before passing to the limit: the unnormalized d1 error is <=sum_i A_i(deficit); normalized quotient d1 error <=sum_i delta_i/alpha in the limiting setting. Here delta_i means the integrated deficit at the base for suffix P_i, distinct from the subobject A_i notation. Exact Lemma 6.50 uses delta_i=0 and the retained UI of both sides (projection contracts overflow and quotient splice is retained); hence d1=0 implies equality. Do not infer d2 equality from d1 alone without UI. In general d2^2<=2b d1+O_b^2, where O_b is the root squared overflow, needs a uniform tail estimate for approximate errors.

For closure: by audit 182 the unnormalized quotient velocity law is w nu with 0<=w<=1, mass alpha. Hence ||f||_{L2((w/alpha)nu x lambda)}<=alpha^(-1/2)||f||_{L2(nu x lambda)} (bounded linear map, possibly with kernel, not necessarily injective). Projection itself contracts unnormalized squared hinges/overflow, so the same bound applies to chart distances. Equality on finite splices extends. No bound uniform as alpha->0.

## 5. Two independent layers and sector refinement

Assume first-layer suffixes P_a and second-layer suffixes K_b are each uniform on the base velocity chart. For every b>0 in the indexed dense subset require Lemma 6.50's hypotheses for projection modulo K_b (including base-cut commutation and uniformity of the projected P_a). Quotient fraction b and unchanged normalized velocity law follow from the second layer pairing: ambient quotient relative trace = b E f for every base label. By Lemma 6.50 projection of any first-layer f(v,xi) has ambient relative trace b E_{nu x lambda} f. Length/trace additivity subtracts to give beta(K_b,C(f))-beta(K_b,C(0))=(1-b)E f. Endpoints b=0,1 are trivial. Thus Definition 6.47 holds on the entire first-layer chart. The finite-splice construction uses only its convex sublattice, trace and uniform identities, not that its domain is a vector space, so can adjoin the second layer. The domain is the L2 cone of labels separately nondecreasing in the two layers (a.e. coordinate sections); interval averages in either layer preserve both monotonicities, and preserve the previous chart on labels constant in the new coordinate. Closure follows by applying the bound of §2 in each coordinate to bounded labels and clipping. On labels independent of the first layer, the cuts reduce exactly to the second-layer-only splice of the base chart, so both original charts are recovered.

Marginal uniformity does NOT establish independent layers: on ([0,1],lambda) let xi=zeta=t. Each has uniform law but P(xi>=1/2,zeta>=1/2)=1/2 rather than 1/4. (For finite fair binary layers same discrepancy.) This illustrates why quotient compatibility and projected uniformity cannot be omitted, and does not contradict Lemma 6.50.

For fixed finite dyadic jitter-sector split into genuine simultaneous direct summands, relative traces add with normalized sector weights. Pair laws are mixtures since the cuts are direct sums and intersections computed componentwise, hence d2^2 is the weighted sum of squared sector metrics. If compatible refinements carry the identical velocity chart and suffixes in each component with the same laws, uniqueness in Cor. 6.44 plus literal sums/intersections in (6.11) identifies the coarse chart with its refined copy for all finite sector labels. This is a hypothesis on actual splitting, not implied solely by equality of weighted marginals. On [-1,1] with uniform probability, averaging across dyadic intervals contracts L2. For general labels, finite sums g(v,xi,zeta) 1_I(u) for dyadic intervals I are dense by rectangle indicators/pi-lambda and simple approximation. Once a simple sum is fixed, all finer averages fix it, so by contraction the approximation error is <=2 times the initial simple approximation error. Averages preserve both layer monotonicties a.e. since the inequality holds across u almost everywhere. Thus the consistent charts extend isometrically to the product law with independent u. This is a conditional chart law, not evidence that the actual sectors split this way. Radial splitting with variable velocity laws gives a weighted mixture rather than an independent velocity unless conditional laws coincide.

## 6. Exact finite controls

Run using integer-only Python 3 over all 16 subspaces of F_2^3: 4,096 projection-deficit identities and bounds, 2,752 splice projection bounds, 32,400 positive suffix shift cut comparisons on two velocities and three bins; all passed. Reproducer:

```python
from itertools import combinations,product
from fractions import Fraction as Q
V=frozenset(range(8)); Z=frozenset([0])
S=[frozenset(c) for n in (1,2,4,8)
   for c in combinations(range(8),n)
   if 0 in c and all(a^b in c for a in c for b in c)]
def j(A,B):return frozenset(a^b for a in A for b in B)
def r(A):return len(A).bit_length()-1
def defect(K,P,F):
    return r(j(P,K)&j(F,K))-r(j(P&F,K))
n=0
for K,P,F in product(S,repeat=3):
    d=defect(K,P,F)
    assert d==r(F&j(K,P))+r(F&K&P)-r(F&K)-r(F&P)
    assert 0<=d<=min(r(K),r(P),r(F))
    n+=1
P=[V,frozenset(range(4)),frozenset(range(2))]
C=[c for c in product(S,repeat=3) if c[0]<=c[1]<=c[2]]
def sum_(x):
    o=Z
    for y in x:o=j(o,y)
    return o
m=0
for K,c in product(S,C):
    a=j(sum_(p&f for p,f in zip(P,c)),K)
    b=sum_(j(p,K)&j(f,K) for p,f in zip(P,c))
    assert a<=b and r(b)-r(a)<=sum(defect(K,p,f) for p,f in zip(P,c))
    m+=1
rows=[z for z in product(range(-1,3),repeat=3) if z[0]<=z[1]<=z[2]]
n2=0
for f,g in product(rows,repeat=2):
    for a in range(3):
        for c in (1,2,3):
            for t in range(-2,7):
                H={(v,i) for v,z in enumerate((f,g)) for i in range(3) if z[i]>=t}
                L={(v,i) for v,z in enumerate((f,g)) for i in range(a,3) if z[i]>=t-c}
                R={(v,i) for v,z in enumerate((f,g)) for i in range(3) if z[i]+c*(i>=a)>=t}
                assert H|L==R
                n2+=1
print(n,m,n2)
assert Q(1,2)!=Q(1,4)
```

Expected stdout: 4096 2752 32400. Zero floating-point approximation error; no Lean or cryptographic testing. Suffix shift test uses coordinate-split labels, not arbitrary arithmetic flags; analytic/abstract proofs above separately address the conditional setting.

## 7. Next proof obligation

Proceed to §6.4.2 p.399 onward, coordinates for registers and Definition 6.51. Audit actual slot quotient compatibility, shear linearization and velocity law with joint second moments, independent jitter sectors, phase common origin and marker, then finite comparison averaging for clip_C. Verify the two-sided error and degree-loss inequalities, and order of the tangent/sector limits. The generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global gap identified here. Historical baseline unchanged.
