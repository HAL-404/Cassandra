# Audit 201 — proximal minimization, contraction, and invariant recovery

2026-12-30 Central. Continued audit 200 at §7.5.3–4, printed pp.454–458, Defs.7.35–36 of uploaded BSD candidate. Also read §7.5.5 opening pp.458–459 to locate next obligation. PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Ordinary lemmas proved below; arithmetic internal realization, degree comparison and legality remain conditional. No change to pre-Dec-19 historical baseline.

## 1. Proximal lemma in an ordinary CAT(0) space

Let (M,d) complete CAT(0), q real, geodesically convex and L-Lipschitz, t>0, random input F with finite second moment (in particular any finite probability distribution). Define Ψ_F(X)=tq(X)+E d(F,X)^2/2. Strong convexity:
Ψ_F([X,Y]_s)≤(1−s)Ψ_F(X)+sΨ_F(Y)−s(1−s)d(X,Y)^2/2.
Lipschitz q and triangle/Cauchy bound Ψ below by a quadratic in d(X,basepoint) minus a linear term, so inf finite. At midpoints a pair of δ1,δ2 near minimizers satisfy d(X,Y)^2≤4(δ1+δ2). Thus minimizing sequence Cauchy, continuous objective attains min at unique P(F). Taking s↓0 along segment from P to any Z gives exact gap Ψ_F(Z)−Ψ_F(P)≥d(P,Z)^2/2. In the candidate ordered residue completion one needs precisely this estimate at every inverse power, not just standard parts. For finite-moment laws, squared distance term continuous locally by difference-of-squares and Cauchy.

Let Y=P(F), Z=P(G) on coupled inputs with the same index probability weights (not necessarily same marginal laws). Sum two gap inequalities and cancel q:
d(Y,Z)^2≤(1/2)E[d(F,Z)^2+d(G,Y)^2−d(F,Y)^2−d(G,Z)^2].
The CAT(0) four-point Cauchy–Schwarz bounds the right by d(Y,Z) E d(F,G). Hence d(Y,Z)≤E d(F,G)≤sqrt(E d(F,G)^2), including Y=Z. This is slightly stronger than the RMS-input bound claimed p.455. Derivation of the four-point inequality without inner products: call C the half mixed difference above for deterministic F,G,Y,Z; choose cross geodesics [F,Z]_s,[G,Y]_s, apply CN inequality twice. Nonnegativity of their squared distance yields a²(1−s)²+b²s²−2s(1−s)C≥0 where a=d(F,G), b=d(Y,Z). Choose s=a/(a+b) when a,b>0, get C≤ab; switch endpoints for lower bound, zero cases immediate. Thus no flat embedding assumption.

Historical sources: I.D. Berg and I.G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geometriae Dedicata 133 (2008), 195–218, doi:10.1007/s10711-008-9243-3, abstract characterization and bibliographic metadata at https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ ; Karl-Theodor Sturm *Probability measures on metric spaces of nonpositive curvature* (2003), Thm.6.3 fundamental W1 contraction for ordinary barycenters q=0, https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf#page=25 ; Bačák arXiv:1206.7074 (2012), standard prox in complete CAT(0). These do not establish the candidate's non-Archimedean residue, legal attainment or arithmetic flag space.

## 2. Completion, clamp, and ordering (pp.454–456)

For normalized length-one finite flags, d1≤d, and on cap B, d²≤2B d1. Therefore convergence at every inverse power of f agrees for both when B moderate at f. Fixed joins/meets and grading contraction from audit 199 give continuous extension, order characterized by d1(X,X∧Y)=0; for ordered limiting pair, meet first approximant with second to restore order without loss of convergence. Moderate-length sums and expectations preserve arbitrary inverse-power accuracy if individual approximation is uniform (not pointwise with unchecked number of terms).

On inputs bounded in score by B0, pairing with F is Lip≤B0 in d1: for each cut h(S) from fixed flag F, h(S)−h(T) for T⊂S lies between −B0 ℓ(S/T) and B0 ℓ(S/T), by layered intersections. Extend to incomparable cuts via intersection, then integrate. Expanding Ψ gives half squared norm plus a functional Lip in d1 with constant L'=t Lip_d1(q)+B0. Clamp X to constant scores in [−C,C], C≥L'. If u=(|score|−C)_+, the squared norm decrease/2 is E(Cu+u²/2), while remaining functional increases by at most L'E u. Hence objective cannot increase, with strict loss ≥E u²/2 if nonzero. This derives a common moderate box for grid optimization, conditional on degree concavity and pair laws. If competitor rounded within uniform d-distance δ, objective error ≤t Lip_d(q)δ+δ E d(F,X)+δ²/2. Taking arbitrarily fine moderate grids and legal uniform maximizers yields Cauchy approximate optima by §1. This is not compactness of an internal flag alphabet: legal Q optimization and residue completion at all inverse powers are necessary.

For order and L1 contraction, on ordinary modular flags assume q is submodular under meet/join (q(X∧Y)+q(X∨Y)≤q(X)+q(Y)), and affine under simultaneous score shift with slope κ, q(X+s)=q(X)+κs. In particular H=negative flag degree with supermodular degree has these properties; leakage r_a(U)=ℓU−ℓ(U∩aU) is submodular by modularity and the joint intersection inequality (audit 200), Lip≤1 in ∆ since r_a(U)=∆(U,aU)/2 for length-isometric a. Integrated r_a equals d1(X,aX)/2, so fine cost d1/(4η) has Lip≤1/(2η).

Negative squared pair distance is jointly supermodular: squared marginal scores are modular under join/meet (layer by score after common translation into nonnegative box), and the joint upper intersection increases under simultaneous join/meet by the inequality of audit 200. Integrate to obtain −d² joint supermodular; no triple common splitting required. If F≤G pointwise, joint submodularity of Ψ and q shows replacing Y,Z by Y∧Z,Y∨Z cannot increase the respective sum of objectives. Unique minimizers force Y≤Z. For arbitrary input pairs, set W=P(F∧G); W≤Y∧Z. Vary constant shift s of Y: the objective change is s(trY−EtrF+tκ)+s²/2, so trY=EtrF−tκ. Thus using d1(X,Y)=trX+trY−2tr(X∧Y),
d1(Y,Z)≤trY+trZ−2trW = E d1(F,G).
The shift cancels exactly, including nonzero κ. For nonnegative leakage q vanishing at constants, constant input c minimizes at c, hence order preservation pins all bounded-input outputs to same cap. This explains manuscript's (2).

For invariant grid optima (3), add positive ε times sum of squared cut lengths to maximized grid objective. On each cut of X and its image aX under objective-preserving length-isometric automorphism a, equal lengths l imply
ℓ(X∨aX)^2+ℓ(X∧aX)^2−2l² = 2(ℓ(X)−ℓ(X∧aX))².
All terms nonnegative, strictly positive if differing in faithful strictification. Supermodularity forces equality, hence invariant cuts. If two optima only within δ of sup combined, then 2ε times weighted squared leakage is ≤2δ; each cut with positive grid gap Δ gives leakage ≤sqrt(δ/(εΔ)). Approximate affine tangents to square on mesh h give uniform extra error ≤ε h² per weighted cut. To conclude exact residue invariance must use fine precisions or legal exact maximizers; small standard perturbation alone not enough. The finite lattice greatest-optimizer alternative (audit 200) also gives invariance, but may not be legal for internally huge families.

## 3. Simultaneous costs and height bounds (p.456)

Let tests a_j commute and act by length-isometric lattice automorphisms. Let q(X) be positive combination of their fine displacement costs. By uniqueness the proximal operator commutes with each a_j, since objectives are equivariant when both inputs and competitors transformed. Apply L1 contraction to F and a_j F: r_j(P(F))≤E r_j(F) after division by same fine scale. More generally this holds for any commuting test even if not in q. If all tests included in q also preserve clipped height (zero bound in both directions via audit 200, conditional), define Y=P_q(F) and Z=P_{sH}(Y) as H-prox at time s>0. H-prox equivariant for those tests, so their costs at Z≤costs at Y. Therefore q(Z)≤q(Y) and minimizing property yields E d(F,Z)^2≥E d(F,Y)^2. Averaged gap for H-step gives
sH(Z)+d(Y,Z)^2/2+E d(F,Z)^2/2 ≤ s E H(F)+E d(F,Y)^2/2.
Subtract yields H(Z)≤E H(F). Gap with competitor Y itself gives d(Y,Z)²≤s(H(Y)−H(Z))≤s Lip_d(H)d(Y,Z), hence d(Y,Z)≤s Lip_d(H) (stronger than manuscript's 2s Lip). Let s→0 at residue precision, H continuous, yields H(Y)≤E H(F). This uses actual isometry of degree for tests in q, not mere commutation or length-isometry. Without it, analogous bound is false even on real line: test reflection commutes with itself, q(x)=|x−(−x)|=2|x|, F=1 and large time gives Y=0; H(x)=|x−1| then H(Y)=1>H(F)=0. The example deliberately lacks H invariance.

## 4. Countable saturation and slowly growing penalty (pp.456–458)

Conditional reconstruction of Def.7.24 standard-part relaxation from fine completion: choose rapidly Cauchy subsequence F_i with limiting d gaps to late terms ≤2^(−i−2); choose simple representatives on common mesh f^(−4) (H Lip f, test Lip O(1/η); resulting cost errors infinitesimal assuming R=1/η moderate below f). For every standard i impose d(rep,rep_i)≤2^(−i) and fine cost bound ≤C+2^(−i). Every finite set is realized by a sufficiently late recovery, since cost limsup≤C and metric gaps have slack. Countable saturation for this single internal bounded-type object and legal constraints gives representative of limit, cost standard part ≤C. For finite infimum at fixed flag use distance constraints to that flag and decreasing cost slack; for lower semicontinuity choose subsequence approaching liminf; omitting cost proves completeness. Required: uniform common cap, internal Q expressibility of all inequalities, legal simultaneous simple recovery, saturation of that structure. Ordinary functional analysis cannot supply these hypotheses. Countable saturation alone does not enforce invariance under an uncountable external field of scalars; manuscript uses legal invariant optimizers.

For finite ordered list of tests, suppose current fine invariant representative X and individual recovering representative U of same limiting flag (not necessarily invariant); e=d(X,U) infinitesimal. Pick positive infinitesimal t with e²/t infinitesimal (e.g. max(e,1/f) where both fine residue infinitesimal). Apply prox q for selected test to X. Comparing with U gives q(Y)≤q(U)+e²/(2t), d(X,Y)^2≤e²+2t(q(U)−lower_bound q); hence same limiting flag and recovered relaxed cost. Earlier commuting tests don't increase by §3; H also preserved when test has zero bound and invariant H. Invariance under scalar actions preserved by equivariance and legal approximants if scalar-preserving objectives. Repeat for finite list; no need countable infinite iteration. Height step with large inverse time similarly if recovery U with e small; choose t as above so scaled penalty does not exclude U. This explains standard/infinitesimal order, conditional on existence of scalar-invariant height recovery below.

## 5. Scalar-invariant cut recovery — abstract transfer lemma and exact missing input (p.457)

Let Φ(U)=d0(U)+b ℓU+sum_i c_i ℓ(U∩C_i), c_i≥0 (finite or legal list); C_i fixed invariant benchmarks, d0 supermodular. Perturb maximum by εℓ², fix a maximizing X, α=ℓX, replace square by tangent. This gives linearized score Φ0 with Φ0(X)−Φ0(U)≥ε(ℓU−α)^2 (audit 199). Add δℓ for δ>0 and take maximizer Y. Comparing X yields ε(ℓY−α)^2≤δ(ℓY−α); so 0≤ℓY−ℓX≤δ/ε. Good even if original maximizing cut not unique.

Independent transfer lemma in ordinary modular subspace lattice. Suppose a length-preserving lattice automorphism, a(C_i)=C_i. For U=X,V=Y, set U'=U∩a^−1 V and V'=V∨aU. Let m=ℓU−ℓU'=ℓV'−ℓV. The benchmark loss ℓ(U∩C_i)−ℓ(U'∩C_i) is ≤ benchmark gain ℓ(V'∩C_i)−ℓ(V∩C_i): transport quotient of U∩C_i by a, inject into quotient of V'∩C_i modulo V∩C_i. Common bℓ terms cancel. By supermodularity of d0,
d0(U')+d0(V')−d0(U)−d0(V)≥[d0(aU)−d0(aU')]−[d0(U)−d0(U')].
If this quotient-degree distortion ≥−cm, then sum of original and δ-augmented objectives changes by ≥(δ−c)m. When c<δ, maximality forces m=0, i.e. aX⊂Y. It is enough to assume distortion bound for this transferred subquotient, not all subspaces. With approximate maximizing deficits δ1,δ2 one gets m≤(δ1+δ2)/(δ−c). If a=identity then X⊂Y, so for a with aX⊂Y and ℓaX=ℓX, leakage r(aX|X)≤ℓY−ℓX≤δ/ε. If for fixed X this holds for all arbitrarily small δ (at requisite precision), then r=0. Do not vary X along with δ.

The candidate needs exactly the quotient bound c≤δ/2 for integral scalars of cost≤δ/2; p.457 invokes enlarged width, suffix window ≤δ/(2s), and Prop.7.7 preserves denominator Y. Ordinary automorphism proof above identifies arithmetic burden: prove legal transferred subquotient with loss bounded by its own length times cost, rather than simply an upper bound on whole-object degree. Counterexample to whole-degree-only control: in F₂² take d0(0)=0, d0(V)=−1, d0(L1)=0, d0(L2)=d0(L3)=−1. Supermodular; Φ=d0+(1/4)dim has unique optimizer L1. Swapping L1,L2 preserves whole degree but not cut optimizer. Thus one cannot infer scalar invariance from whole degree alone.

Conditional digit step: for moderate-cost integral scalar, expand in integral basis and radix power of two of normalized log cost δ/4; if basis/carry errors negligible and number of digits moderate, each digit has cost≤δ/2. Each maps X into Y, and radix preserves Y (Prop.7.7), so all terms and their sum map X into Y, using legal recurrence/closure. Need uniform coefficient bit-length/basis estimates and power gaps to choose radix and bound every digit at all δ precisions. This is not an automatic consequence of height alone. If δ not arbitrarily small relative ε at residue precision, leakage only bounded, not zero. Exact finite lemma validates algebra but not width-window/digit arithmetic. For nonintegral scalar in k, audit 200 clearing writes a=v/u with integral moderate numerator and nonzero denominator; if both carry X into X and preserve strictified lengths, denominator image equals X by faithfulness, so inverse preserves X. This uses invertibility in strictification, not literal lattice equality. At invariant center, actual-height grid optimization (not clipped-height only) plus arbitrary slowly-growing penalty then yields invariant height recovery if all these transfer and legal selection hypotheses hold.

## 6. Newer source dependency

Pinned Dec-19 candidate [34], openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex. Rechecked lines 11929–12014: pairing supermodularity, CAT(0) CN comparison and four-point inequality over residue, arrays and completion. These identities can be proved for ordinary finite flags, but source assumes actual legal apartments/lengths, residue completion and allowed families. Prop.7.7 remains conditional from earlier audits. No use of [34] as established historical fact.

## 7. Exact tests

14 flags in ordinary F₂², normalized length-one metric R × metric tripod (three possible upper lines). Mean m and radius r=(high−low)/2; branch distance =|r−r'| on same ray or r+r' on distinct rays; d²=(m−m')²+branch_distance², d1=max(|m−m'|,branch_distance). For q=κm+α_j r with nonnegative slopes, exact proximal minimizing mean E m−tκ, optimal branch radius max(0,E signed radial−tα_j), choose largest radius; two strictly positive cannot occur. Thus no approximate grid minimizer used. 196 ordered input pairs, 4 cost choices; 10,976 gap checks, 153,664 contraction cases (RMS and mean-distance stronger via exact squared inequality, and L1), 8,100 order cases, 392 commuting rotation tests, 196 invariant height bounds. Additionally 1,125 finite transfer cases (806 with positive quotient-cost bound). Total 174,453 parameter cases, no floating rounding. Toy finite flag models only, no cryptographic target.

```python
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
# Normalized flags of F2^2: mean m, radius r, upper line j;
# r=0 has unique label -1. Three rays, length d_T.
def flag(m,r,j):return (Q(m),Q(r),j if r else -1)
def radial(x,y):
    return abs(x[1]-y[1]) if x[2]==y[2] else x[1]+y[1]
def d2(x,y):return (x[0]-y[0])**2+radial(x,y)**2
def d1(x,y):return max(abs(x[0]-y[0]),radial(x,y))
def le(x,y):return y[0]-x[0]>=radial(x,y)
def cost(x,a,k):return k*x[0]+(a[x[2]]*x[1] if x[1] else 0)
def prox(F,a,k,t):
    m=sum(x[0] for x in F)/len(F)-t*k
    rs=[max(Q(0),sum((1 if x[2]==j else -1)*x[1] for x in F)/len(F)-t*a[j]) for j in range(3)]
    assert sum(r>0 for r in rs)<=1
    j=max(range(3),key=lambda j:rs[j])
    return flag(m,rs[j],j)
def obj(x,F,a,k,t):return t*cost(x,a,k)+sum(d2(x,y) for y in F)/(2*len(F))
S=sorted({flag(m,r,j) for m,r,j in product((-1,1),(0,1,2),range(3))})
families=list(product(S,repeat=2))
cases=[((0,0,0),0,Q(1,2)),((0,2,2),0,Q(1,4)),((2,2,2),0,Q(1,4)),((1,2,3),Q(1,2),Q(1,2))]
# Include q=0, swap displacement, cycle displacement, and general trace shift.
gap=con=ordc=comm=hbound=0
for a,k,t in cases:
    P={f:prox(f,a,k,t) for f in families}
    for f,y in P.items():
        assert y[0]==sum(x[0] for x in f)/2-t*k
        for z in S:
            assert obj(z,f,a,k,t)>=obj(y,f,a,k,t)+d2(y,z)/2
            gap+=1
    for f,g in product(families,repeat=2):
        y,z=P[f],P[g]
        assert d1(y,z)<=(d1(f[0],g[0])+d1(f[1],g[1]))/2
        # stronger mean d2 contraction verified by squaring radicals exactly:
        x1,x2=d2(f[0],g[0]),d2(f[1],g[1])
        diff=4*d2(y,z)-x1-x2
        assert diff<=0 or diff*diff<=4*x1*x2
        assert d2(y,z)<=(x1+x2)/2
        con+=1
        if le(f[0],g[0]) and le(f[1],g[1]):
            assert le(y,z);ordc+=1
# Spectral commuting analogue: order-three branch cycle and its inverse,
# both q(x)=2r; invariant H=3r. Check simultaneous nonincrease.
def rot(x,n):return flag(x[0],x[1],(x[2]+n)%3)
for f in families:
    y=prox(f,(2,2,2),0,Q(1,4))
    for n in (1,2):
        z=prox(tuple(rot(x,n) for x in f),(2,2,2),0,Q(1,4))
        assert z==rot(y,n)
        assert d1(y,z)<=sum(d1(x,rot(x,n)) for x in f)/2
        comm+=1
    assert cost(y,(3,3,3),0)<=sum(cost(x,(3,3,3),0) for x in f)/2
    hbound+=1
print(len(S),len(families),gap,con,ordc,comm,hbound)
# Independent cut-transfer lemma with ordinary subspaces of F2^2,
# all supermodular degrees in [-2,1], and transposition of two lines.
V=frozenset(range(4));O=frozenset({0})
L=[O]+[frozenset({0,i}) for i in (1,2,3)]+[V]
def dim(U):return len(U).bit_length()-1
def jo(U,W):return frozenset(u^w for u in U for w in W)
def a(U):return frozenset(((u&1)<<1)|((u&2)>>1) for u in U)
transfer=0;strict=0
for vals in product(range(-2,2),repeat=4):
    d=dict(zip(L,(0,)+vals))
    if not all(d[U]+d[W]<=d[jo(U,W)]+d[U&W] for U,W in product(L,repeat=2)):continue
    c=max([Q(0)]+[Q(d[U]-d[W]-d[a(U)]+d[a(W)],dim(U)-dim(W)) for U,W in product(L,repeat=2) if W<U])
    # Fixed invariant line {0,3}; only nonnegative intersection coefficients.
    for b,coef in product((Q(-1),Q(0),Q(1,2)),(0,1)):
        def phi(U):return d[U]+b*dim(U)+coef*dim(U&L[3])
        delta=c+Q(1,2)
        xs=[U for U in L if phi(U)==max(map(phi,L))]
        ys=[U for U in L if phi(U)+delta*dim(U)==max(phi(W)+delta*dim(W) for W in L)]
        for U,W in product(xs,ys):
            U1=U&a(W);W1=jo(W,a(U))
            m=dim(U)-dim(U1)
            assert dim(W1)-dim(W)==m
            assert phi(U1)+phi(W1)+delta*dim(W1)-phi(U)-phi(W)-delta*dim(W)>=(delta-c)*m
            assert m==0
            transfer+=1
            strict+=c>0
print("cut-transfer",transfer,"positive-cost",strict)
```

## 8. Disposition

§7.5.3–4 conditionally reconstructed, stronger mean input metric contraction and explicit scalar-transfer quotient lemma proved, invariant recovery reduces to uniform arithmetic width-window/digit cost and legal optimizers. Next §7.5.5 pp.458–459: elliptic test independence, regular functions/finite patches, leakage and degree-two pencils, same-sum class comparison, simultaneous recovery for all degree-two tests; then §7.5.6 onwards barycenter interpolation (7.7). Arithmetic generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain unestablished independently. No decisive global contradiction. No historical baseline changes.
