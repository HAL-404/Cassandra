# Audit 181 — limiting flag space, flat criterion and lattice representation

Date 2026-12-29 (America/Chicago). Base main 74723cd33e7f0804073648e47e635239edd842ce. Read charter, current log and audit 180 first.

## 1. Sources and a corrected cross-reference

Newer candidate: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). Scope §6.4.1 pp.392–395, Definitions 6.35–6.41, Lemma 6.38, Proposition 6.39; read through p.397 to locate next obligations. Definition 6.6 p.356 specifies a nonprincipal ultrafilter along dyadic epsilon decreasing to zero; bibliography p.895 identifies [34], [36].

**Specific citation mismatch:** p.392 attributes the common-grid segment inequalities to [36] Lemma 7.8. At the pinned public openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex, blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521, Lemma 7.8 (label st:7.8, lines 40495 onward) is instead Additional charges and Gaussian estimate, with hypothesis (7.9). It is not the claimed segment result. The matching statement is **Lemma 7.2, Geometry of flags**, label st:7.2, lines 39836–39887, especially clause 1 and (7.1)–(7.2), for flags in the completed rank lattice. Treat this as a citation correction to the pinned version, not proof of failure of the segment inequalities. In addition [34] (same commit, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52) lines 11840–12015 (§7.3.6 common grid/concavity/CAT) and 12409–12595 (§7.3.8 Lipschitz/hinges/overflow) give the relevant conditional arguments directly. These dependencies still assume valid lengths, rank lattices, legal diagrams and their realization. No assertion that [36] RH or [34] finiteness is proved.

Historical pre-2026-12-19 comparators: I. Goldbring, *Ultrafilters Throughout Mathematics* (AMS 2022), Theorem 11.3.2, p.199, countably incomplete ultrafilter gives complete pointed metric ultraproduct even with incomplete factors, https://people.dm.unipi.it/dinasso/ULTRABIBLIO/Goldbring%20-%20Ultrafilters%20throughout%20mathematics%20%282022%29.pdf#page=218 ; Kapovich, *Geometric Group Theory* lecture notes, Corollary 10.58 (nonprincipal on countable set is countably incomplete), https://www.math.ucdavis.edu/~kapovich/EPR/ggt.pdf#page=369. S. Kakutani, *Concrete representation of abstract (M)-spaces*, Ann. Math. 42 (1941), 994–1024, DOI 10.2307/1968778 (bibliographic record checked https://www.jstor.org/stable/i307208); below reconstruct its required order-unit special case rather than assume the hypothesis. Riesz–Markov–Kakutani for locally compact Hausdorff spaces and density of C_c in L^p of regular measure: TU Darmstadt 2018 lecture notes Appendix A.41, p.280, https://www.mathematik.tu-darmstadt.de/media/analysis/lehrmaterial_anapde/hallerd/ISem21complete.pdf#page=288 ; N.L. Carothers, *A Short Course on Banach Space Theory* (2004), Ch.16 Thm 16.1, https://doi.org/10.1017/CBO9780511614057.017 (Baire-measure variant). Historical baseline files unchanged.

## 2. Completeness and retained uniform integrability

For each tangent index assume genuine metric flag quotient in finite standard-distance component of base, allowing changes on a non-ultrafilter-large set. All standard part metric inequalities assumed from [34] and corrected [36] reference. Define distance between sequences by ultralimit; finite limit from base permits replacing terms far from base on a small set. Dyadic indices are countable, so free ultrafilter is countably incomplete. For any Cauchy sequence of classes choose representatives X^j. Pick nested sets A_m in filter with empty intersection, and refine them so for i in A_m all distances between X_i^j,X_i^k with j,k<=m differ from their ultralimits by <1/m. This only intersects finitely many large sets at each step. Let N(i)=max{m:i in A_m} (zero outside A_1), define Y_i=X_i^{N(i)} or base for N=0. For fixed j large and i in A_j, N>=j and d_i(Y_i,X_i^j)<=sup_{k>=j}d(X^k,X^j)+1/j. Thus Y has bounded limiting distance from base and converges in ultralimit distance to the Cauchy sequence. This is exactly Goldbring's hypothesis, not an assumption of factor completeness. Without countable incompleteness a principal ultrafilter on one incomplete metric space gives incomplete limit.

Overflow triangle, without a simultaneous probability law for three flags: put H(X,Y;b)=E(x-y-b)_+, O_b^2=E(|x-y|-b)_+^2. Directed rank triangle at each cut gives H(X,Y;b+c)<=H(X,Z;b)+H(Z,Y;c) after threshold translation. Integrate both orientations using excess parameter r>=0 split as tr+(1-t)r with 0<t<1:
    O_{b+c}(X,Y)^2 <= O_b(X,Z)^2/t + O_c(Z,Y)^2/(1-t).
Optimization t=A/(A+B), A=O_b(X,Z), B=O_c(Z,Y), or limit if A or B zero, yields O_{b+c}(X,Y)<=A+B. This independently reconstructs [34] lines 12558–12581; no three-variable coupling used. On normalized probability mixtures one must integrate before optimizing, so the same splitting t works simultaneously. For each fixed b, |O_b(X,Y)-O_b(X',Y')|<=d2(X,X')+d2(Y,Y') by using threshold zero for each changed endpoint, hence passes to the metric quotient.

Retained condition lim_{b->infinity} O_b(X,base)=0: overflow triangle with thresholds b/2 on each leg gives pairwise UI, including after changing base to another retained point. Closedness: if retained X_n->X in d2, for fixed n O_b(X,base)<=d2(X,X_n)+O_b(X_n,base); first b->infinity, then n->infinity. Thus retained component complete. For each pair bounded second moments imply tightness and UI of first absolute moments (E|D|1_{|D|>K}<=E D^2/K); distributional ultralimit determined by hinge right derivatives, as in audit 180. The additional retained square UI implies convergence of second moments; on |D|>2b, D^2<=4(|D|-b)_+^2, so the overflow criterion is equivalent to square-tail UI in specified successive limits.

Quantitative separation: for all real w and b>=0,
    w^2 <= 2b|w|+(|w|-b)_+^2.
For |w|>=b RHS=w^2+b^2; otherwise elementary. Therefore d2^2<=2b d1+O_b^2. On retained space d1=0 implies d2=0 by b->infinity. Counterexample without retention: D_n=n with mass 1/n^2, zero otherwise, d1=1/n, d2=1. For fixed b the overflow tends to 1, not zero. A finite second-moment bound alone does not suffice.

Join/meet stability follows from the two-output sorting overflow contraction [34] 12480–12557 against the pair (base,base) (sum of squared overflows cannot increase). For interpolation compare (1-t)X+tY with (1-t)X+t base then base; pair addition contracts hinges and hence overflow, positive scaling scales both threshold and magnitude. Scalar shifts similarly use overflow triangle and bounded constant. Thus retained is closed under the operations. Relative trace and binary pairing bounded by d1 via the common-meet layer argument of audit 179, with cancellation before limit. Trace affine, pairing concave from conditional apartment laws. H(X,Y;0)=d1(X join Y,Y), so H=0 implies order by d1 separation. If ordered in limit, replacing Y by X join Y yields literally ordered representatives at zero d2 distance (both retained), so monotonicity of interpolation descends.

## 3. Lemma 6.38: coordinate isometry implies flat

Independent metric proof for a CAT(0) target. Restrict to finitely many basis directions e_i, speeds c_i>=0. The path bound d(X(x),X(y))<=sum_i c_i|x_i-y_i|. For a displacement h, distance between X(x+te_i) and X(x+h+te_i) is convex in real t since each traces a geodesic line (constant if speed zero) and CAT(0) distance between simultaneous geodesics is convex. It is bounded above for all t by path bound, hence constant. Repeating across coordinates gives translation-invariant distance; q(h)=d(X(0),X(h))^2.

For a coordinate displacement k, midpoint of X(-k),X(k) is X(0). CN inequality with X(h) gives q(h+k)+q(h-k)>=2q(h)+2q(k). For reverse apply CAT(0) quadrilateral inequality to 0,k,h+k,h: diagonal distances q(h+k),q(h-k), sum of sides 2q(h)+2q(k). This quadrilateral inequality itself follows by applying CN from each of two opposite vertices to the midpoint of the other diagonal, then triangle and (a+b)^2<=2(a^2+b^2). Thus equality. Subtract c_i^2 x_i^2 from q as function of x_i holding other coordinates fixed; it becomes midpoint-affine for all coordinate increments. Continuity from path bound implies affine. Iterating in coordinates expresses q as polynomial sum_i c_i^2 x_i^2 plus a multiaffine polynomial (e.g. interpolate affine residual on the 0/1 cube). The global path bound O(||x||^2) along every real ray forces all homogeneous parts of degree >2 to vanish, since any nonzero polynomial coefficient of highest degree is nonzero on some ray. Evenness q(-x)=q(x), q(0)=0 force constant and linear parts zero. q>=0 gives positive semidefinite quadratic. Zero speeds allowed and infinite dimension follows on finite spans with compatible restrictions. This proves the abstract criterion. Without CAT(0), identity in max-norm R^2 has all axis speeds one but fails parallelogram equality at e1,e2.

## 4. Proposition 6.39: maximal-flat lattice structure

Assume retained complete CAT(0) flag space and sorting, monotonicity, trace and overflow rules above. Quotient each flat's parameter space by quadratic kernel; its image is inner-product space, geodesic interpolation agrees by uniqueness. Inclusions for flats through the same origin preserve midpoints, hence are affine and linear (isometries are continuous). Chain union is a vector space with compatible inner product, so Zorn gives maximal flat. Closure is the image of Hilbert completion by ambient completeness and is again a flat, hence maximal is complete.

Adjoin shifts: map (x,t)->X(x)+t. For fixed x shift is unit-speed geodesic and for fixed t common shift preserves old coordinate speeds. Lemma 6.38 applies. Thus maximal flat contains shifts and shift t is vector translation by t1. Likewise for any v in maximal flat define L(x,t) to be join of x-tv,x+tv if t>=0, meet if t<0. On interval [-T,T], representatives of x±Tv in a common two-flag grid have scores A,B. Sorting interpolants yields score (A+B)/2+t|B-A|/(2T) for BOTH signs of t. For each t this passes to limit by join/meet Lipschitz in d2 (two-output sorting contraction). Hence t->L(x,t) is geodesic with original speed ||v||. At equal t the sorted paths for x,y stay within sqrt(2) d2(x,y) by the two-output sorting contraction applied to x±tv and y±tv (sign selects join or meet). The distance is convex in t and globally bounded, hence constant, equal to d2(x,y) at t=0. Thus old coordinate lines retain speeds at fixed t; Lemma 6.38 gives enlarged flat through origin. Maximality means joins and meets of any pair are in it. All operations use only common grids of pairs.

If x<=y, the point z=2y-x satisfies x<=z since pair hinge scales along the single longer segment containing x,y,z; its hinge at zero doubles from zero. For any c, take midpoints of x,z respectively with w=x+2c. Monotonicity gives x+c<=y+c. This proves translation invariance; dilation by positive lambda follows from the single-line scaling of hinge relative to zero and translation. Hence a vector lattice with closed positive cone (hinges continuous in d2). Order is not being identified with any three-way probability law yet.

## 5. Order-unit special case of Kakutani and recovery of law

Let E be the maximal flat, now Hilbert vector lattice, e=1 unit shift. Principal ideal I={z: -ce<=z<=ce for some finite c}, norm p(z)=inf c. Closed cone gives exact bounds at infimum. Order implies support of relative score law in [-c,c] (both directed hinges vanish at c), so Hilbert norm <=p(z). A p-Cauchy sequence converges in Hilbert E and closed cone passes order bounds on differences to limit. Thus I complete in p, a real AM-space with order unit e, since for positive x,y, p(x join y)=max(p(x),p(y)). No global strong order unit for all E assumed.

State set S={positive linear phi on I with phi(e)=1}; such functionals bounded of norm one. It is weak-* compact by Banach–Alaoglu. For upper gauge u(z)=inf{t:z<=te}, Hahn–Banach gives a dominated functional attaining u(z) at z (sublinear u, u(z)+u(-z)>=0). Domination forces positivity and value one at e. Thus states attain upper gauge, and the face of maximizers is compact convex and has extreme points by Krein–Milman.

Extreme state phi is lattice homomorphism: if v,w>=0 disjoint and both phi values positive, define psi(x)=sup_n phi(x meet nv) for x>=0. For x,y>=0,
    (x+y) meet nv <= (x meet nv)+(y meet nv) <= (x+y) meet 2nv.
First inequality follows by translating meets: middle equals meet of x+y,x+nv,y+nv,2nv, each >= (x+y) meet nv; second from the two separate upper bounds. Taking limits proves additive psi, and rescaling n proves positive homogeneity. Extend linearly by differences; 0<=psi<=phi, psi(v)=phi(v)>0, psi(w)=0. Since w disjoint from every nv by vector lattice order, phi-psi nonzero too. Normalize at e, whose state value is positive for every nonzero positive functional on I, giving nontrivial convex decomposition, contradiction. Thus disjoint positive parts cannot both have positive state values. Applying to z_+,z_- yields phi(|z|)=|phi(z)| and hence lattice preservation.

Set K of lattice-preserving states is weak-* closed in S (coordinate evaluations continuous), compact Hausdorff, and contains all extreme states. Evaluation I->C(K) is linear lattice map, with sup norm p(z) because upper gauges of z and -z attained by extreme states. Its image is closed by p-completeness, contains constants, separates K by definition. Lattice Stone–Weierstrass gives equality with C(K) (finite maxima/minima approximate each continuous function via local interpolation and compactness). Relative trace linear since affine on Hilbert flat with tr(0)=0; positive by order and tr(e)=1. Hence Riesz–Markov produces regular Borel probability mu on compact K. This checks the required representation hypotheses, not assuming external realization of flag lengths.

Hinge identity H(X,Y;b)=tr(X join (Y+b))-tr(Y+b) in a two-flag apartment. Under representation on I this equals integral (f-g-b)_+; varying b recovers law by its right derivative. UI identifies squared distance with second moment and thus L2 distance of represented functions. I dense in E: clip z to ±ce, in grid of z and origin the d2 error is O_c(z,0) tending to zero by retention. C(K) dense in L2(mu) by regularity/Urysohn approximation of indicators; no countability/metrizability of K needed. The isometry extends linearly onto L2 by completing both sides. It preserves joins/meets by Lipschitz, trace by d2 continuity. For unbounded labels use clipping approximation and hinge d1 Lipschitz followed by density; the distributions of differences thus preserved as well. This reconstructs Proposition 6.39 under the metric/order/length assumptions. It does not prove those assumptions for the actual candidate's generalized spaces.

## 6. Exact finite controls

Python standard library, all 21 complete flags of F_2^3 with scores 0,1,3; compute 441 pair laws by mixed differences of intersection dimensions. All 83,349 triples/threshold pairs passed directed hinge and squared overflow triangle tests (twice that many inequalities, no common three-flag coupling). Also 2,205 UI separation checks, 99 escaping-mass counterexamples and 405 signed sorting-line identity checks. Exact Fraction arithmetic, no floating error and no Lean/CI. These tests are finite lattice/probability examples only.

```python
from itertools import product
from fractions import Fraction as F
# 21 complete flags on F_2^3, assigned scores 0,1,3.
subs={frozenset([0])}
for _ in range(3):
    for S in list(subs):
        for v in range(8):
            subs.add(S | frozenset(x^v for x in S))
dim=lambda A:len(A).bit_length()-1
O=frozenset([0]); V=frozenset(range(8))
flags=[(V,P,L,O) for P in subs if dim(P)==2 for L in subs if dim(L)==1 and L<P]
assert len(flags)==21
scores=(0,1,3)
# Cell masses via mixed differences of intersection ranks.
laws={}
for i,X in enumerate(flags):
    for j,Y in enumerate(flags):
        p={}
        for a,b in product(range(3),repeat=2):
            m=dim(X[a]&Y[b])-dim(X[a+1]&Y[b])-dim(X[a]&Y[b+1])+dim(X[a+1]&Y[b+1])
            assert m>=0
            z=scores[a]-scores[b]
            p[z]=p.get(z,0)+F(m,3)
        assert sum(p.values())==1
        laws[i,j]=p
hinge=lambda p,b:sum((w*max(x-b,0) for x,w in p.items()),F(0))
excess=lambda p,b:sum((w*max(abs(x)-b,0)**2 for x,w in p.items()),F(0))
H={(i,j,b):hinge(p,b) for (i,j),p in laws.items() for b in range(5)}
S={(i,j,b):excess(p,b) for (i,j),p in laws.items() for b in range(5)}
count=0
# All triples, including incomparable subspaces: no common three-flag apartment assumed.
for i,j,k in product(range(21),repeat=3):
    for b,c in product(range(3),repeat=2):
        assert H[i,k,b+c]<=H[i,j,b]+H[j,k,c]
        A,B,C=S[i,j,b],S[j,k,c],S[i,k,b+c]
        if C>A+B:
            assert (C-A-B)**2<=4*A*B
        count+=1
print("pair laws",len(laws),"hinge and overflow triangle cases",count)
# Uniform integrability separation estimate: squared norm <=2b*d1+S_b.
count=0
for p in laws.values():
    d1=sum((w*abs(x) for x,w in p.items()),F(0))
    for b in [F(0),F(1,2),F(1),F(2),F(3)]:
        assert excess(p,0)<=2*b*d1+excess(p,b)
        count+=1
print("UI separation cases",count)
# Counterexample to d1 separation if UI is omitted.
for n in range(2,101):
    p={n:F(1,n*n),0:1-F(1,n*n)}
    assert hinge(p,0)==F(1,n) and excess(p,0)==1
    assert excess(p,1)==F((n-1)**2,n*n)
print("escaping mass counterexamples",99)
# Product sorting line in a common finite apartment.
count=0
for a,b in product(range(-4,5),repeat=2):
    for t in [F(-1),F(-1,2),F(0),F(1,2),F(1)]:
        lo=(a+b)/F(2)-t*(b-a)/2
        hi=(a+b)/F(2)+t*(b-a)/2
        q=max(lo,hi) if t>=0 else min(lo,hi)
        assert q==(a+b)/F(2)+t*abs(b-a)/2
        count+=1
print("sorting line cases",count)
```

## 7. Status and next

Corrected actual [36] citation mismatch, supplied alternative conditional proof from [34], reconstructed complete retained metric space, criterion for flat and maximal-flat representation via order-unit state argument. Historical and newer proofs separated. Actual generalized category, law/length and legal realizations, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap here.

Next Corollary 6.44 pp.395–396: Cramer–Wold uniqueness and lattice generation of L2 velocity chart; then Definitions 6.45–6.48, sorting slack, compatible probe and restriction/projection conditional densities, uniform layer splice (6.11). Audit both positive length fraction normalization and lack of joint law outside flats.
