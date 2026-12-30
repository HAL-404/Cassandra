# Audit 197 — width return, balanced masks and quotient equivariance

2026-12-30 | private BSD rank reproducibility. Continue audit 196 at §7.2.6, pp.428–430 of uploaded candidate *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*. SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked. This completes the conditional line-by-line reconstruction of Prop.7.7; it does not independently instantiate the generalized-category premises. Historical baseline through 2026-12-18 unchanged.

## 1. Return and degree comparison

Write Q=2^floor(nW/log 2), W'=log Q/n, 0≤W−W'<log 2/n. In the notation of p.428, W is the increased-width parameter, w the original common width. Audit 196 established, conditional on the degree, tower and prime-count inputs, radial splitting and invariance of any finite paired cut under powers of two of cost ≤2W in strictification at f. Both Q and Q^(−1) fall in this range. Pull back the paired and corrected degree by X↦QX in the cold coordinate (leave mask unchanged). This preserves the degree rules without changing the main reductions on finite subbundles: for two cold cuts A,B and a bar of duration h, order preservation and length scaling imply Δ(reduce A,reduce B)≤h Δ(A,B), by comparing the reduction of A∩B with the intersection of reductions. Thus equal cold cuts at f have identical main reductions at that precision for f-moderate bars. Separation rebate and legal PP expressions transport under the commuting width-return operators, using the retained operator/degree axioms. This is not equality of raw degrees before translation. Specialization is now S(X)=n(QX) normalized by T.

Write b(X)=d_raw(QX), L=L(QX), P=optimal mask penalty evaluated on QX, and Mloss=width modification loss, so d_orig(X)=b(X)−Mloss and d_corr(X)=b(X)−P. From audit 196 slice bound, Mloss≤W L+ε_mod, and from (7.2) and mask lower bound, P≥W L−W ε_node; ε_mod and ε_node vanish at W when assumptions hold. Hence d_corr−d_orig=Mloss−P≤ε_mod+W ε_node, which vanishes at f. If the corrected subdegree is −∞ the upper comparison is automatic; if finite, original degree must also be finite given its upper bound and the inequality. Width rounding changes the idealized linear term by at most (log 2/n) times the total inverse-frequency capacity. Does not apply the deep-cut equality to arbitrary cold cuts.

## 2. Unit lifting and leakage calculus (independent algebra)

For a commutative ring A with finitely many maximal ideals, each residue field of cardinality >2, every a∈A is a sum of two units. In each residue field choose b avoiding 0 and a. CRT lifts these b values simultaneously; neither b nor a−b lies in any maximal ideal, so both are units. This applies to O/(p^q O), O the ring of integers of a number field, q=nT integer, p>3 (actually p>2 suffices). No need for unramifiedness for this elementary semilocal result. In characteristic 2 the field F₂ gives a counterexample: 1 cannot be a sum of two units. The ordinary CRT source is Stacks Project Algebra Lemma 10.15.4, tag 00DT, https://stacks.math.columbia.edu/tag/00DT, verified this run; length additivity Lemma 10.52.3, tag 00IV, separately classical.

For an integral basis e_1,...,e_d of O, lift each residue to a=Σ a_j e_j with 0≤a_j<p^q. If B=max_embeddings Σ_j|σ(e_j)|, then ||a||_∞≤p^q B, and normalized logarithmic scalar cost ≤T log p+log^+ B/n. For remote p<R² this is at most 2T log R+log^+ B/n, J-moderate by p.420 (basis costs and log n moderate, R below n), uniformly over all residues and simultaneous prime components. This chooses a unit class representative, not necessarily a global unit in O, and does not assume a moderate arithmetic cost for the inverse. Legal internal coefficient selection and arithmetic realization remain necessary.

For an object of an abelian category with additive nonnegative length, define leakage e_f(M)=ℓ(fM/(fM∩M))=length of image of fM in V/M, for endomorphism f (not necessarily invertible). Then
e_(f+g)(M)≤e_f(M)+e_g(M),
e_f(M+N)≤e_f(M)+e_f(N),
e_f(M∩N)≤e_f(M)+e_f(N).
First use (f+g)M⊆fM+gM then map to V/M. Second use f(M+N)=fM+fN and quotient by M+N. Third use the injection V/(M∩N)→V/M⊕V/N and f(M∩N)⊆fM∩fN. For an arrow π commuting with f (or intertwining the endomorphisms), e_f(πM)≤e_f(M) because the induced quotient map sends the leakage onto the new leakage. These estimates telescope over any finite list, and over legal moderate lists if uniform error holds. Thus uniform unit leakage ≤ε implies all scalar residue leakage ≤2ε, and closure of balanced masks under meets, joins and lane projections commuting with the action. For automorphisms Δ(M,fM)=2e_f(M). These are length estimates; no semisimplicity needed.

## 3. Deep balance and matching error

Deep cut definition 6.1 p.353 and 4.4 p.119: invariance at Ω under scalar matrices of Ω-moderate cost and radial interval projectors, simultaneously on tuples. For a hit use arbitrary unit class a_p∈(O/p^(nT) O)^× and bounded lift above. At the node, p^(nT) annihilates the quotient (audit 194); thus the residue action agrees with the lifted action. With compatible reduction graphs, projection into the node and monotonicity of intersection give
e_(a_p)(n(X)_p) ≤ h_+(p) e_lift(X).
For example, reduce the intersection of X and lift(X) to obtain an included subobject of the local intersection, then project the resulting leakage to the node; exact length scaling gives the bound. This uses that lift is an invertible cold scalar and intertwines the quotient; cannot infer node action from arbitrary noncompatible graph.

Let ε_cold be uniform upper bound of the cold leakage on the legal list of all chosen lifts; since deep at Ω and the list admits internal uniform representatives, ε_cold is Ω-negligible. Audit 193's weighted count gives
Σ_hits h_+ = D(1+4δ) Σ (log p)/R ≤ D(1+4δ)(ν/t+E_R)
(ν/t per single slot). For moderate endpoints/t and D=TJ, this is J-moderate. Thus summed raw mask leakage ≤ε_cold Σ h_+ is J-negligible, in fact negligible at working scale with the power gap. The same argument for global cuts assumes J-negligible cold leakage, still gives J-negligible result when total depth is J-moderate; lengths use the correct normalization of the cold global object (include T factor if cold leakage stated after division by T). Uniformity with respect to simultaneous choices is essential: a pointwise estimate for only standard primes would not suffice.

In particular for every sampled 2^i (including exponents much larger than J-moderate cost) reduce modulo p^(nT) first and lift *that* unit class. All sampled images preserve N=n(QX) at working precision and the leakage is uniformly J-negligible on representatives. Deep Q-invariance holds already at working scale, so N balanced as above. In the mask penalty formula, taking N=n(QX) gives cost ℓN/m up to uniform negligible error, m=T/W; the lower bound in audit 193 is matching. This is precisely why one needs balance at the stronger scale, not just equality at f after normalization. Canonical mask lift preserves inclusion by monotonicity of the node maps; no raw exact lattice preservation claimed. Lane sector graph has the prescribed node graph, invariant under the scalar action, so inverse compensation for the whole graph and the source is the same; integral sector projections and balanced lifts follow conditionally from retained graph/pole rules and the commuting-image leakage estimate.

For deep X the radial projector invariance at Ω gives radial splitting already in working strictification (apply uniformly over the legal cell family). For width return of cost W, suffix bounds on both sides give lower and upper prefix codimensions on each split subtower. For exact depths W/s_j these are exactly WℓG_j/s_j; with ranges [s_j,s'_j] and log mesh η=Cδ² the depth variation is ≤Wη/s_j. Hence total variation ≤Wη M/smin, M total ordinary mass; add negligible rounding and realization slack. Consequently Mloss=W L to precision W, not just an upper bound.

On the node side, on each hit the lower prefix h_− of the feed is a quotient of the node and a bar of depth h_+ suffices to present it (audit 194). Deep radial splitting and compatible projections imply lower and upper estimates by h_− times the length of the cold feed projection and h_+ times that length, up to endpoint slack. For the upper bound, count all feeds intersecting a cell of log length l_j≤η: p/R∈[1/s'_j,expδ/s_j]. Dropping the restriction that a feed be inside the entire slot is safe for an upper bound. With δ≤1/4 and η≤Cδ², the normalized continuous weight
(1+4δ)(expδ−exp(−l_j))/(δ s_j) ≤ (1+(6+2C)δ)/s_j,
since expδ≤1+δ+δ² and exp(−l_j)≥1−l_j. Weighted prime count error ≤(1+4δ)E/δ≤2E/δ, E uniform as audit 196. For boundary cells that intersect only partly, use full capacities for upper, omit them for lower. Their excess contributions, as also bounded by the two count intervals, are O(δ M/smin) plus the slot boundary loss O(kt(δ+η)/smin). Thus |ℓn(QX)/T−L|≤O_C(δ M/smin+kt(δ+η)/smin+M E/δ)+rounding/realization errors. This is W-negligible under the same hypotheses as (7.2), including the conditional power-error prime theorem; no claim of ordinary equality. P=W L plus negligible error now matches Mloss, so d_corr=d_pair(X,N)=d_orig at f for deep cuts. Conditional completion of Prop.7.7(1), and deep lift clause. The stronger precision does not follow just from audit 196 saturation at f.

## 4. Graph quotients: a sufficient algebraic lemma and a warning

The sentence on p.429 about small reduced cokernels implying an invertible action on the comparison space needs quotient compatibility. Here is an independent sufficient lemma, not an assumption that arbitrary projections preserve graphs.

Let G⊆A⊕B be a relation in an abelian category with finite additive length, stable under P⊕Q for endomorphisms P of A and Q of B. Let I=pr_A G, k=ℓker(pr_A|G), d=ℓ(A/I); similar k',d' on B. Let H be image of G in (A/PA)⊕(B/QB). Then source colength of H ≤d and kernel length of its source projection ≤k+d; target analog ≤d', k'+d'. Proof: the source image is (I+PA)/PA so cokernel is A/(I+PA). Put E=preimage of PA under G→A. There is exact E→I∩PA with kernel the source kernel of G. The image (P⊕Q)G lies in E, maps onto PI and becomes zero in H. Hence kernel of H's source projection is an image of E/(P⊕Q)G, whose length ≤k+ℓ((I∩PA)/PI)≤k+d. Last bound follows because PA/PI is a quotient image of A/I. Swap A,B for target. If both projections of G are exact isos, the resulting relation is exact graph of an iso as well. More generally small defects vanish in a faithful quotient/strictification. The stability hypothesis cannot be deleted: take A=B=F₂², G graph of coordinate swap, P=Q=projection onto first coordinate. Both projections before quotient are isos but image in quotient is the entire two-coordinate relation, not a graph; G is not stable under P⊕Q.

Application as alternative conditional justification on the global (high) bars: assume reduction of the cold vertical graph commutes with p-power actions, as asserted by scalar/matrix compatibility in the local model. If graph projection defects (both kernel and colength) have negligible summed lengths after normalization, the lemma transports these estimates to quotients by p^(nt±ceil(nD/p)). Audit 194 brackets the actual node between these quotients and bounds their length difference per hit by γ T[2ε_p+(t+ε_p)δ] up to local errors (γ=log p/R, ε_p=ceil(nD/p)/n), for the ambient global bar. Passing to a further quotient with kernel length ≤this difference changes each projection's kernel and cokernel by at most the sum of ambient quotient-kernel lengths. Indeed a relation's kernel over a quotient source is image of the inverse image of that kernel, whose length is bounded by old kernel plus source quotient-kernel length; cokernel cannot grow. Summing with audit 194's weighted count, errors vanish at f after normalization by T. This supplies a route to the common quotient graph without incorrectly relying on surjectivity alone. It requires both projections' defects and p-stability in the high bar; if the exact local graph is not known to preserve the node kernel, this is a conditional repair, not an independent proof of that realization.

## 5. Global closure, vertical equivariance, and metric control

Global space B at R<s<R expδ has ordinary length T and inverse-frequency mass ν_B=D(1−exp(−δ))/R≤T/R. If a nonsingular vertical endomorphism A of J-moderate cost c becomes integral after a width increment c, the width identities/return bound its pole by cν_B (up to the stated negligible width comparison error). This follows by factoring through wider bundle, using graph pole subadditivity and pole of inverse identity = increase in whole degree. This is J-negligible since R≫J. Inverse pole requires no separate bound on integral numerator/denominator size of A^(−1): graph reversal for isomorphism of the same bundle gives p(A^(−1))=p(A). Thus cut degree changes by at most that pole in either direction (by graph restriction inequality), and after dividing degree by T the maps preserve global degree. Do not infer arithmetic inverse cost merely from forward max row norm; the graph argument is sufficient given the cold isomorphism and legal graph reversal. Closure of finite-degree cuts under moderate meets/joins requires the weak-curve separation/supermodularity rules; scalar invariance is preserved by the elementary leakage inequalities section 2 and commutation with A and A^(−1). These prove closure and preservation in the stated category, not its realization.

For graph of A, separation via each coordinate projection on B bounds total colength on chosen local bars by corresponding pole; kernel length equals colength because reduced graph and target have equal length. Thus invoke section 4 or exact node compatibility to obtain invertible action on comparison nodes. Graph incidence gives n(A X)⊇A n(X). Global length scaling of audit 194 yields equality, since ℓ AX=ℓ X. Slot side: vertical A commutes with interval projection and preserves length, hence every interval projection of AX has same length as counterpart for X. By audit 196 horizontal increment bounds on radial splits, partition into cells of log mesh ζ at f, both weighted horizontal lengths lie between same sums with weights 1/s_left and 1/s_right. Difference ≤ζ M/smin, and ζ may be made smaller than any fixed inverse power of f by legal f-moderate partitions, with all earlier estimates uniform. Therefore lengths equal at f; containment plus faithfulness gives equality of images. No reliance on equality of coarse single-interval lengths for one partition. Legal realization of these graph/projector operations and node array maps is still required. Prop.7.7(4) reconstructed conditionally, plus global closure in (3).

Finally any monotone map S between lattices with ℓS(X)=νℓX for all admissible finite cuts and their meets, ν≥0, satisfies
Δ(S(X),S(Y))≤νΔ(X,Y).
Proof: S(X∩Y)⊆S(X)∩S(Y); use Δ=ℓX+ℓY−2ℓ(X∩Y). This gives the p.430 global contraction; does not imply meet or join preservation. For F₂² map all lines to a fixed line, zero to zero and whole to whole: monotone, length-preserving but collapses distinct lines; their meets and joins are not preserved. Slot map instead preserves meets and joins in strictification under audit 196's hypotheses and weights nested radial increments; thus joint tail law of two slot flags changes by the same radial horizontal weighting, and global squared-distance contraction for flags follows from the pairwise upper-tail inequalities by discrete summation (see pinned [34] below). This distinguishes local and global assertions.

## 6. Sources and scope

Newer [34], *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, source commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex. Rechecked lines 13280–13343 (pole reversal, restriction, comparison); 13660–13860 (weighted rebate, strictification contraction, specializing integral/rational graphs, PP compatibility, modification index/towers); 38000–38080 (ratio option, scalar shifts, exact local realization). Read BSD Defs.4.4 and 6.1 and §4.4.1 cost discussion (specific examples, not a general arithmetic inverse bound). These references are newer candidate claims; historical Stacks CRT and ordinary length separate. The power-error weighted prime theorem remains conditional. The graph quotient lemma in section 4 is independently proved; it specifies why a local compatibility input is needed, rather than identifying a contradiction in the candidate manuscript.

## 7. Exact reproducibility

Python 3 ordinary finite examples: 9,604 unit decompositions over products of odd prime-power residue rings; 1,280 addition leakage checks; 440 intertwining/image checks; 400 lattice pairs; 4,384 stable quotient-relation cases (12,768 nonstable cases excluded); 25 monotone contraction pairs (6 strict). Total 16,133 parameter cases. F₂ examples test ordinary finite subspaces/relations only; odd residue rings test CRT assertion, not actual O in the manuscript. No floating error, Lean run, paid service or cryptographic target.

```python
from itertools import product
from math import gcd
# CRT unit decompositions, products of odd prime-power rings.
unit_count=0
for m,n in product((3,5,7,9,25,49),repeat=2):
    for a,b in product(range(m),range(n)):
        u=next(u for u in range(m) if gcd(u,m)==gcd(a-u,m)==1)
        v=next(v for v in range(n) if gcd(v,n)==gcd(b-v,n)==1)
        assert gcd(u,m)==gcd(v,n)==gcd(a-u,m)==gcd(b-v,n)==1
        unit_count+=1
assert not any(u%2 and (1-u)%2 for u in range(2))
# Ordinary binary lattice leakage inequalities.
def subs(n):
    S={frozenset({0})}
    for x in range(1,1<<n):
        S|={A|frozenset(y^x for y in A) for A in S}
    return S
def dim(A):return len(A).bit_length()-1
def jo(A,B):return frozenset(a^b for a in A for b in B)
def r(A,B):return dim(A)-dim(A&B)
def app(f,A):return frozenset(f[x] for x in A)
V=frozenset(range(4)); S=subs(2)
maps=[(0,x,y,x^y) for x,y in product(V,repeat=2)]
sumcnt=latcnt=projcnt=0
for f,g in product(maps,repeat=2):
    fg=tuple(x^y for x,y in zip(f,g))
    for A in S:
        assert r(app(fg,A),A)<=r(app(f,A),A)+r(app(g,A),A)
        sumcnt+=1
    if all(f[g[x]]==g[f[x]] for x in V):
        for A in S:
            assert r(app(f,app(g,A)),app(g,A))<=r(app(f,A),A)
            projcnt+=1
for f,A,B in product(maps,S,S):
    e=r(app(f,A),A)+r(app(f,B),B)
    assert r(app(f,jo(A,B)),jo(A,B))<=e
    assert r(app(f,A&B),A&B)<=e
    latcnt+=1
print("unit decompositions, sum leakage, commuting-image, lattice pairs:",unit_count,sumcnt,projcnt,latcnt)
# Relation G subset A+B, stable under simultaneous P,Q. Quotient by their images.
# Use coset representatives only for the quotient-linear calculations.
def cosrep(x,S):return min(x^s for s in S)
def rel_dim(G):return dim(G)
relations=subs(4); rc=0; nonstable=0
for G in relations:
    src=frozenset(x&3 for x in G); tgt=frozenset(x>>2 for x in G)
    ks=dim(G)-dim(src); kt=dim(G)-dim(tgt)
    ds=2-dim(src); dt=2-dim(tgt)
    for p,q in product(maps,repeat=2):
        if not all((p[x&3]|(q[x>>2]<<2)) in G for x in G):
            nonstable+=1;continue
        PA=frozenset(p); QB=frozenset(q)
        H=frozenset(cosrep(x&3,PA)|(cosrep(x>>2,QB)<<2) for x in G)
        hs=frozenset(x&3 for x in H); ht=frozenset(x>>2 for x in H)
        assert dim(H)-dim(hs)<=ks+ds
        assert dim(H)-dim(ht)<=kt+dt
        assert 2-dim(PA)-dim(hs)<=ds
        assert 2-dim(QB)-dim(ht)<=dt
        rc+=1
print("stable quotient relation cases, excluded nonstable:",rc,nonstable)
# Length-preserving monotone specialization need not preserve lattice operations.
line=frozenset((0,1)); chain=(frozenset((0,)),line,V)
def F(A):return chain[dim(A)]
cc=0; strict=0
for A,B in product(S,repeat=2):
    assert dim(F(A))==dim(A)
    if A<=B:assert F(A)<=F(B)
    d0=r(A,B)+r(B,A); d1=r(F(A),F(B))+r(F(B),F(A))
    assert d1<=d0
    strict+=d1<d0;cc+=1
print("contraction cases, strict:",cc,strict)
```

## 8. Disposition and next obligation

Conditional reconstruction of all clauses of Prop.7.7 completed across audits 193–197, with independent CRT/leakage, graph quotient and contraction lemmas and precision estimates. Still contingent on generalized-category realization, earlier all-dimensional modular seed, AR/AH/SA, ERH and uniformity; no independent BSD proof, no decisive global contradiction. Next §7.3.1 pp.430–433, Prop.7.9 calibration: supporting inequality, scalar comparison of flag height, relaxed anchor height and marker quadratic estimate; locate exact arithmetic dependency Theorem 7.29 and separate from historical height theory. Do not assert calibration solely from conditional Prop.7.7.
