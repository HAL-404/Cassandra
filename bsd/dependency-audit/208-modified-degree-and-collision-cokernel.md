# BSD dependency audit 208 — modified-degree supermodularity and collision cokernel

Date 2026-12-31 (America/Chicago). Continuation of audit 207. Uploaded candidate *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed). §7.5.11 pp.471–473, Def.7.45 and (7.9). Earlier Defs.7.38–7.41 pp.461–464 and 7.43 p.466 are dependencies, not established premises in the generalized category. Historical baseline through 2026-12-18 remains unchanged.

## 1. Exact categorical lemma for the modified degree

Historical ordinary algebra checks: Stacks Project, Lemma 10.52.3, tag 00IV, https://stacks.math.columbia.edu/tag/00IV (length additive on short exact sequences); Section 33.44, tag 0AYQ, https://stacks.math.columbia.edu/tag/0AYQ (degrees on proper curves, Lemma 33.44.3 tag 0AYS, additivity on vector bundles; Euler characteristic and rank also additive on coherent sheaves). Historical course source MIT 18.781 Spring 2012, Lecture 5, Chinese remainder theorem, https://ocw.mit.edu/courses/18-781-theory-of-numbers-spring-2012/7b36e2ada32c5ed0638783d4e66af60c_MIT18_781S12_lec5.pdf. Ordinary exact algebra is proved directly below; these references do not validate the candidate's exact heart.

Assume an abelian category with additive rank and degree, degree nonnegative on torsion (rank zero), and every object of rank r has degree ≥−fr. Assume induced subbundles E_U⊂E indexed by generic subspaces have E_{U∩W}=E_U∩E_W, and E_U+E_W⊂E_{U+W} with equal generic rank. For a fixed map φ:E→B to torsion (the sum of core-record bar quotients), let M=ker φ and K_U=M∩E_U. Then rank K_U=rank E_U, by additivity and torsion of the image. By exactness
    d_mod(U)=deg E_U−len im(φ|E_U)=deg K_U,
where torsion length equals its degree. K_{U∩W}=K_U∩K_W, and K_U+K_W⊂K_{U+W} with equal rank (by rank additivity, preserving generic subspaces). Thus T=(K_{U+W})/(K_U+K_W) is torsion. The exact sequence 0→K_U∩K_W→K_U⊕K_W→K_U+K_W→0 gives
    d_mod(U+W)+d_mod(U∩W)−d_mod(U)−d_mod(W)=deg T≥0.
This proves supermodularity, including the saturation defect, not equality unless that defect vanishes. In ordinary vector bundles on a smooth proper integral curve, with φ a map to a torsion sheaf, the construction is intersection with a fixed elementary modification and the argument applies because torsion-free subsheaves are locally free and saturation preserves generic rank.

For U⊂W, monotonicity of im φ gives d_mod(W)−d_mod(U)≤deg E_W−deg E_U; using the quotient K_W/K_U and the assumed lower heart slope gives d_mod(W)−d_mod(U)≥−f(rank W−rank U). The last inequality is not automatic from a lower slope bound on the original induced subbundles alone: on a curve O→O_D of torsion length m the full modified line has degree −m despite original degree zero. The candidate explicitly invokes the lower bound on all heart objects preceding Def.7.38 p.461; transfer is conditional on that proof and the legality of φ, not a gap in this formal implication. If ordinary incremental slope is bounded above by g, layering gives a Lipschitz degree with constant max(f,g) in d1 by comparing arbitrary flags through their meet. Sign invariance requires φ equivariant with independent signs acting on each component's bar quotients, which follows if all core constraints are imposed independently on their own components. No invariance under arbitrary changes of basis is asserted.

Alternative proof of the supermodular sign: for any ordinary homomorphism φ, im φ(A+B)=im φ(A)+im φ(B), while im φ(A∩B)⊂im φ(A)∩im φ(B). Thus image length is submodular. Subtracting this from a supermodular ordinary degree preserves supermodularity, when the join is actual sum. For saturated joins the kernel proof above is safer because it accounts for the torsion defect.

## 2. Diagonal collision quotient and simultaneous lower bound

Let D be any finite-length module, U1,U2 submodules. The natural map δ:D/U1⊕D/U2→D/(U1+U2), (x mod U1,y mod U2)↦x−y mod (U1+U2), is well-defined and onto. Kernel equals the image of D under diagonal: if x−y=u1+u2 then d=x−u1=y+u2 represents both classes. The diagonal kernel is U1∩U2. In particular
    len coker(diagonal)=len D−len(U1+U2).
No splitting, semisimplicity or freeness of D is required. If the evaluations on two records agree after transport to D, their image lies in this kernel. Therefore their joint quotient map has a cokernel surjecting onto D/(U1+U2), giving the exact lower bound.

For a finite graph of collisions, write record quotient Q_v, edge quotient B_e=D_e/(U_{e,1}+U_{e,2}), and δ_e:⊕_v Q_v→B_e. Assume for each vertex the joint reduction Q_v→⊕_{e incident v} D_e/U_{e,v} is onto. This holds in the ordinary CRT model with disjoint local supports at each vertex; over the candidate heart it is precisely the disjoint support and good-cut reduction claim of Def.7.41. Then the product δ=(δ_e)_e is onto: for every edge choose representatives giving its desired difference, and independently lift the resulting tuple at each vertex by its joint reduction. If F:E_first→⊕_v Q_v is the evaluation map and all δ_e F=0, δ factors through coker F, hence
    len coker F ≥ Σ_e len B_e.
If δF is not zero but has finite length at most e0, the same argument gives len coker F ≥ Σ_e len B_e−e0. More generally without surjectivity, subtract len coker δ as well (assuming finite lengths), by exactness of im δ / im δF. This specifies what a quantitative approximate version must bound. Cokernel F is torsion when generic interpolation onto all record slots holds (number K of sampled sites ≤w, pairwise distinct).

Disjoint support is essential. Three records on the same F2 one-dimensional bar, with zero cuts, have diagonal image of length one in total length three. Actual cokernel length two, but summing the three pair deficits gives three. This is a counterexample to unrestricted pairwise summation, not to the manuscript assuming disjointness. The earlier overlap-deletion proof in audit 205 is therefore a genuine prerequisite. In the candidate computation, exactness after coarsening, simultaneous joint detection and uniform negligible residual overlap are needed, not simply equality of individual pair lengths.

## 3. Degree of the centered code and twist cancellation

Use candidate normalization N=2w, T=ηN, each component rank one. For each record a in packet i(a), let U_a be its high cut, c_a=rank(V/U_a), Q_a the quotient in the output twist of degree w r_i/T. Write d_a for the untwisted degree of V/U_a. By the ordinary twist formula or conditional Def.7.40,
    deg Q_a=d_a+c_a w r_i/T.
Assume projecting the graph code to its first half gives an integral isomorphism onto ker F (the core evaluations have bound zero, first-half projection integral); let G be degree of that half. Exact degree additivity gives
    deg ker F=G−Σ_a deg Q_a+len coker F.
This has a plus sign on the torsion cokernel; a minus sign would reverse the collision gain. The original entire core degree is 2G by repetition. For modified degree, write v_C for violation of the constrained code and v_E for violation of the whole core. Candidate asserts v_C negligible at R by transported graph compatibility on bar reductions. Under disjointness and the cut-length formula, v_E=Σ_a N c_a r_i/T, up to R-negligible error: N core sheets per record, each bar mass r_i/T times colength c_a. Therefore
    d_mod(1_C−1/2)=deg ker F−v_C−(2G−v_E)/2
                   =−Σ_a d_a+len coker F−v_C
                     +Σ_a (N/2−w)c_a r_i/T.
The last coefficient vanishes identically, not just in the standard part. If the whole violation has error e_E, output twist sum e_Q, graph degree e_G and evaluation violation v_C, then error in this identity is bounded by e_Q+e_G+|e_E|/2+v_C under corresponding absolute error bounds. This algebra does not prove the atlas transport: the core/record congruence at each bar and smaller gates with degree r_i/(ηj²), including legal lift of local scalar corrections, remain required. Uniform bound and integrality of all entries needed to pass from column congruences to whole input are explicitly separate.

## 4. Threshold expectation, pairing, and (7.9)

For an ordinary binary flag D_a (scores 0 on U_a and −1 on V/U_a), its flag degree equals −d_a. For two such flags, choose an apartment/basis splitting both subspaces by choosing their intersection, complements and remaining complement. Pairing equals normalized rank of the complement of U_a+U_b (both scores −1); this proves the colength identity independently. For reduced cuts on a bar, their sum lies in the reduction of generic join by inclusion, so its colength is at least mass times generic colength if good join reduction has exact normalized length proportional to mass. The direction is lower bound; excess intersection may enlarge it.

Threshold range for packet i has length n_i/T. For each score x in [−n_i/T,0], the integral of the binary score −1 on the intervals where q>x is x. Thus E[D_i] in an adapted apartment is (T/n_i)A_i; degree equality follows by layering, not by assuming an ambient vector sum of noncommuting flags. For pair A_i,A_j split both flags simultaneously (ordinary vector space); integrate the product of their binary scores using independent thresholds to obtain
    E⟨D_i,D_j⟩=(T/n_i)(T/n_j)⟨A_i,A_j⟩.
This also works for transported flags because the transport is independent of thresholds. The transport to common generic coordinates must be compatible with the full family of cuts; the candidate needs the gate/label identifications to replace paired A-flags by W-flags, with precision uniform in sites. Arbitrary per-cut isomorphisms are insufficient.

In the expected centered-degree identity divided by T, the n_i binary degrees sum to −H(A_i) (since H is negative degree and the range factor is T/n_i). For distinct charge packets there are n_i n_j record pairs, and each has nominal bar mass r_ij/T, hence total coefficient after division by T and double integration is exactly
    (1/T)n_i n_j (r_ij/T)(T/n_i)(T/n_j)=r_ij.
Sampling without replacement does not alter this cross-packet count; paired thresholds are independent, and uniform marginal site laws suffice once collision bounds and transport are uniform or have controlled mean errors. Thus, conditional on §§7.5.7–9 disjoint support, exact heart, good cuts, twist and gate bounds, (7.9) is
    E[d_mod(1_C−1/2)]/T ≥ −Σ_i H(A_i)+Σ_{i<j} r_ij⟨W_i,W_j⟩−ε.
Here ε≥0 must include the degree errors in §3 divided by T, residual cokernel errors divided by T, and transported pair errors. With K=Σ n_i=O(BT) and fixed finite packet count, a uniform absolute unnormalized degree error a per record and b per pair contributes at most (K a+K² b)/T. Since T≈R and B is power-separated below R, R-negligible a,b suffice; merely infinitesimal b need not suffice. Removed bar mass ζ contributes at most ζ/T for binary flags (normalized scores in {0,−1}, colength≤1); if using weighted flags directly, include the corresponding score product bound. A weighted transported pairing error γ_ij contributes at most Σ r_ij |γ_ij|. The manuscript's general legal approximation and R-negligibility assumptions need to ensure these controls. No independent certification of these arithmetic hypotheses or of (7.9) in the strict category is made.

## 5. Exact bounded checks

In the finite module (Z/4Z)^2 (nonsemisimple), enumerated all 15 additive subgroups by adjoining cyclic generators to zero until closed. 225 ordered subgroup pairs verify diagonal kernel, surjectivity, and exact cardinality; 57,600 matrix/subgroup-pair cases check image submodularity and modified kernel length supermodularity. Three-record model with pairwise distinct primes 2,3,5 checks simultaneous CRT surjectivity and exact colength, all 64 endpoint-cut choices. Total 57,889 parameter cases passed; also verified the three-way overlap counterexample. No floating error, no Lean run, no cryptographic targets. Reproduce with Python 3:

```python
from itertools import product
from math import prod
# All subgroups of the additive module (Z/4Z)^2, generated by adjoining elements.
D=frozenset(product(range(4),repeat=2));z=(0,0)
def add(x,y): return tuple((a+b)%4 for a,b in zip(x,y))
def neg(x): return tuple(-a%4 for a in x)
def plus(U,V): return frozenset(add(x,y) for x in U for y in V)
sub={frozenset([z])};todo=list(sub)
while todo:
    U=todo.pop()
    for x in D-U:
        G=frozenset(tuple(k*a%4 for a in x) for k in range(4))
        V=plus(U,G)
        if V not in sub:sub.add(V);todo.append(V)
S=list(sub)
def coset(x,U):return min(add(x,u) for u in U)
pair=0
for U,V in product(S,repeat=2):
    W=plus(U,V)
    Q1={coset(x,U) for x in D};Q2={coset(x,V) for x in D}
    diff={(x,y):coset(add(x,neg(y)),W) for x,y in product(Q1,Q2)}
    assert set(diff.values())=={coset(x,W) for x in D}
    diag={(coset(x,U),coset(x,V)) for x in D}
    assert {k for k,v in diff.items() if v==coset(z,W)}==diag
    assert len(Q1)*len(Q2)==len(diag)*(len(D)//len(W))
    pair+=1
# Test submodularity of image length under every 2x2 matrix mod 4.
mod=0
for a,b,c,d in product(range(4),repeat=4):
    image={U:frozenset(((a*x+b*y)%4,(c*x+d*y)%4) for x,y in U) for U in S}
    for U,V in product(S,repeat=2):
        assert len(image[U])*len(image[V]) >= len(image[plus(U,V)])*len(image[U&V])
        # Modified additive length, log2 |U| - log2 |image(U)| = log2 |ker restricted U|
        KU=len(U)//len(image[U]);KV=len(V)//len(image[V])
        J=plus(U,V);I=U&V
        assert KU*KV <= (len(J)//len(image[J]))*(len(I)//len(image[I]))
        mod+=1
# Three records, pairwise collision edges on distinct primes, independent choices
# of full/zero bar cut at each endpoint. Quotient represented by tuples of residues.
edges=[(0,1,2),(0,2,3),(1,2,5)]
crt=0
for bits in product((0,1),repeat=6):
    primes=[[] for _ in range(3)]
    for k,(i,j,p) in enumerate(edges):
        if bits[2*k]:primes[i].append(p)
        if bits[2*k+1]:primes[j].append(p)
    mods=[prod(P) for P in primes]
    active=[(i,j,p) for i,j,p in edges if p in primes[i] and p in primes[j]]
    outputs={tuple((x[i]-x[j])%p for i,j,p in active) for x in product(*map(range,mods))}
    assert len(outputs)==prod(p for _,_,p in active)
    diag={tuple(x%m for m in mods) for x in range(30)}
    assert prod(mods)==len(diag)*len(outputs)
    crt+=1
# Counterexample: same support at all three vertices, all zero cuts.
q=2;diag={(x,x,x) for x in range(q)}
assert q**3//len(diag)==q**2 < q**3 # actual colength 2, sum of 3 pair deficits 3
print("subgroups",len(S),"diagonal quotient cases",pair,"modified length cases",mod,"disjoint-prime cases",crt)
print("total",pair+mod+crt,"overlap counterexample confirmed")
```

## 6. Disposition and next obligation

Independent exact module/categorical identities and disjoint-support counterexample, twist and threshold scaling verified; conditional derivation of (7.9) pp.471–473. The remaining transfer to strict category depends on Defs.7.38–7.41, legal bar transport/reduction, uniform atlas coincidence errors and family detection. Next §7.5.12 pp.473–475: Jensen via inductive geodesic averages with finite variance, legal rounding and selection, bar excess pairing bound, and algebraic cancellation to (7.7); do not infer the full theorem from (7.9). Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished. No decisive global contradiction.
