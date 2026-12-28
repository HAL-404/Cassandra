# Audit 150 — flag apartments, CAT(0) comparisons and word loss

Date: 2026-12-28 (Central). Continues audit 149. Historical baseline through Dec. 18 stays separate and unchanged.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.78–81, §3.6.2.3–4 and first objective-gap paragraph of §3.6.2.5; Definitions 3.54–3.59 pp.73–75. Recomputed PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec.19, 2026, pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L11771), lines 11771–11819 two-flag apartment, 11821–11894 masses, 11901–11947 supermodular degrees and pairing, 11949–12016 CAT(0) and four-point estimate. Packing/graded lengths checked in audit 149; probability-table corrections in 148.
- Pre-cutoff comparator: Christophe Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Mathematici 10(2) (2018), 3–49, DOI [10.5802/cml.49](https://www.numdam.org/articles/10.5802/cml.49/); [arXiv:1703.08047](https://arxiv.org/pdf/1703.08047), §2.3.6–2.3.9, Prop. 6 (PDF pp.11–12), Prop. 7 (p.12 onward). Read Prop.6 proof and beginning of Prop.7: pairing concavity implies CAT(0) comparison for filtrations of a finite-length modular lattice with rank. This is authoritative support for the finite theorem, NOT for existence or completeness of the manuscript's legal hyperfinite register state space. Direct proof below avoids importing finite completeness.

## 1. Two-flag apartment: independent reconstruction

Let V be an object of an abelian category and ℓ positive faithful additive length. For decreasing flags X_i,Y_j (with final zero cuts), put A(E)=sum of X_i∩Y_j over upper set E of the ordered index rectangle. In row i write j_i for its first included column, with final zero index if empty. The j_i are nonincreasing. Claim A(E)=intersection over i of (X_{i+1}+Y_{j_i}). Each summand lies in each term by row order. Conversely, for z in the intersection choose decompositions z=a_i+b_i, a_i in X_{i+1}, b_i in Y_{j_i}; start a_0=z,b_0=0. Consecutive differences b_i−b_{i−1}=a_{i−1}−a_i belong to X_i∩Y_{j_i}, and the last b_i=z. Their sum gives z in A(E). In abelian category use a common epimorphic cover for the decompositions (generalized elements); finite pullbacks of epimorphisms supply it. In the internal setting this uses legal short sums/products, exactness and the source's common-cover construction, not induction on arbitrary external assertions.

Unions correspond to sums by definition. Intersections replace each first-column threshold by the maximum of the component thresholds, so the second formula proves meet preservation. Thus A is a lattice map (not necessarily injective, since some cells may have zero length). Cell weights are positive additive mixed differences as in audit 148. For any finite upper set, adjoining points in decreasing partial order gives a successive quotient of the corresponding cell length, hence ℓ(A(E)) is its mass. This proves that isotone operations of **two** score functions have the expected pointwise pushforward law inside their common apartment. It does not give a joint probability law for arbitrary triples of flags.

Counterexample to global associativity/bilinearity: in a two-dimensional space choose distinct lines A,B,C and their indicator flags I_A,I_B,I_C (scores 0,1). Pairwise line intersection is zero and two lines span V, so I_A+I_B is constant score 1, as is I_B+I_C. But (I_A+I_B)+I_C is score 2 on C and 1 on its quotient, while I_A+(I_B+I_C) is score 2 on A instead. Pairing I_A+I_B with I_C equals ℓ(C)>0, whereas the two individual pairings are zero. Parentheses and superadditivity, not bilinearity, are necessary. Source explicitly observes parentheses p.79. This is not a counterexample to the stated two-flag construction.

## 2. Pairing concavity, CAT(0), four-point and error transfer

For fixed flag Z with ascending scores z_j, h(W)=z_1 ℓ(W)+Σ_{j>1}(z_j−z_{j−1})ℓ(Z_j∩W). Length modularity and (Z_j∩U)+(Z_j∩V)⊆Z_j∩(U+V) show h(U)+h(V)≤h(U+V)+h(U∩V), even for negative z_1 because its term is modular. On any short apartment define H(E)=h(A(E)), supermodular with H(empty)=0.

Choose a reverse topological enumeration of points, let P_k be its first k points and c_k=H(P_k)−H(P_{k−1}). For each upper set E, supermodularity applied to P_{k−1} and P_k∩E gives c_k≥H(P_k∩E)−H(P_{k−1}∩E) whenever the new point is in E. Summing gives Σ_{k in E}c_k≥H(E), equality for the full set. For isotone score function x with minimum x_min, summation by parts expresses its flag pairing as x_min H(full)+Σ_{threshold u>min} Δu H({x≥u}). All Δu positive, so the linear form Σc_k x_k majorizes the pairing. Ordering points by descending score, breaking ties topologically, gives equality at every threshold. The pairing is the minimum of these linear forms, hence concave and positively homogeneous. This reconstructs [34] 11911–11947 as a finite algebra lemma, with legal moderate sums/telescoping needed for the internal version.

Write ⟨X,Y⟩ for pair-law score product and ‖X‖²=⟨X,X⟩, D²=‖X‖²+‖Y‖²−2⟨X,Y⟩. In common apartment of A,B, the flag M_t=(1−t)A+tB satisfies exact Euclidean norm-square interpolation. Concavity against any C therefore gives
D(M_t,C)²≤(1−t)D(A,C)²+tD(B,C)²−t(1−t)D(A,B)².
As RHS nonnegative for 0<t<1, choose t=D(A,C)/(D(A,C)+D(B,C)) to obtain triangle inequality (zero distances handled by perturbing both by arbitrarily small positive numbers). Two-point apartment gives exact proportional endpoint distances; any competing geodesic with same endpoint distances agrees by the displayed inequality. These arguments use square roots in the residue field and arbitrarily small positive scalars, not completeness.

For four points A,B,C,F set a=D(A,B), b=D(C,F) and Q=D(A,C)²+D(B,F)²−D(A,F)²−D(B,C)². Applying the preceding comparison to both segments from A to F and B to C gives
0≤D([A,F]_t,[B,C]_t)²≤(1−t)²a²+t²b²+t(1−t)Q.
At t=a/(a+b), for a,b>0, this implies Q≥−2ab; interchanging C,F yields Q≤2ab. For either zero use the triangle inequality and distance-zero equivalence, giving Q=0. This is the absolute four-point bound. Using the same-order segments gives D([A,C]_t,[B,F]_t)≤(1−t)a+tb. Nonnegative weighted combinations hence Lipschitz coefficientwise; no formal vector subtraction outside shared apartments is needed. For arrays of labels with probability weights, average squared comparisons, then apply Cauchy–Schwarz to E(ab)≤sqrt(Ea² Eb²); no factor equal to label count.

For bounded scores |x|≤M, rounding monotonically by at most η moves a flag by D,D1≤η (scalar pushforward in its own chain). Rounding both inputs moves D by at most 2η by triangle inequality; if original score box diameter R the squared distance changes by at most 4Rη+4η². Pairing changes by at most 2Mη+η² by Cauchy–Schwarz/four-point with zero flag. This is compatible with audit 148's table-repair error. Uniform errors remain negligible under probability averages even with huge legal label counts. Sharp-threshold mass is NOT continuous: constant flags at scores u−η and u+η have D=2η but masses at threshold u are 0 and 1. Thus direct statements about cuts at fixed threshold cannot be inferred from s-residue metric convergence; source warns p.80. The internal legal realizations and score grids remain assumptions.

## 3. L1 order, pair submodularity and clipping

For two flags on a common score grid u_1<...<u_m on unit length, the pair-law identity gives
D1(A,B)=Σ_{j>1}(u_j−u_{j−1}) d_cut(A[u_j],B[u_j]),
where d_cut(U,V)=ℓ(U+V)−ℓ(U∩V). Each scalar pair contributes exactly the distance between its scores. Directed gaps contract under meet with a fixed W because restriction induces a subquotient of U/(U∩V); under join with W because quotient of U+W by (U+W)∩(V+W) is an image of U/(U∩V). Applying in both orders gives contraction of d_cut. Its triangle inequality follows from ℓ(U∩V)+ℓ(V∩W)≤ℓ(V)+ℓ(U∩W). Integrating yields D1 metric and lattice contraction; Cauchy–Schwarz gives D1≤D, bounded diameter R gives D²≤R D1. Without uniform R the implication from D1-small to D-small fails: a score N on mass N^-2 has D1=1/N but D²=1. For ordered flags the mean score difference equals D1; join/meet preserve sum of means by modularity.

For pairs (A,C),(B,F), replacement by componentwise join and meet preserves the sum of marginal upper tails by modularity. For thresholds u,v, write U=A[u], W=B[u], V=C[v], Z=F[v]. The joint tail of the join dominates ℓ((U∩V)+(W∩Z)), and the meet's tail equals ℓ((U∩V)∩(W∩Z)); the sum is at least the original total by modularity. On any finite common score grid, summation by parts expresses the expectation of a cost c(x,y) in terms of constant and one-coordinate terms plus joint upper tails times mixed differences Δ_xΔ_y c (explicit telescoping of c from its lower-left corner). The mixed differences for c=(x−y)² are −2(x'−x)(y'−y), and for c=|x−y| they are −2 length([x,x']∩[y,y']); the latter follows by writing the absolute distance as the integral of the disagreement of two upper-threshold indicators. Both nonpositive for ordered endpoints. Since marginal terms cancel and joint upper tails increase, the sum of costs cannot increase. This proves submodularity for **squared D** and D1, not a claim about D itself. Clipping to a score interval contracts both metrics by the scalar pair-law pushforward; common translations preserve them. These are finite exact algebraic proofs from the two-flag formulas, subject to internal legal moderate grids in the manuscript.

## 4. Word graph pairing and conditional cost properties

For invertible length-preserving A between equally normalized inputs and outputs, let H be graph flag +1 on Γ_A and −1 elsewhere on combined carrier with half weight to each side. Its mean is zero. At a common threshold of two amplified flags with cuts U,V, the cut Q=U⊕V has combined length (ℓ(U)+ℓ(V))/2 and intersection with graph has combined length ℓ(AU∩V)/2. The pairing with its indicator equals 2ℓ_combined(Q∩Γ_A)−ℓ_combined(Q)=−d_cut(AU,V)/2. Sum over thresholds with Δu to obtain ⟨H,combined flag⟩=−D1(transported input,output)/2. The constant minimum score contributes zero since H is mean zero. Invertibility/length preservation is essential to this normalization. The source uses already-verified conditional budget matrix and packing laws.

Given each amplification is an isometry for both flag metrics, preserves interpolation and lattice operations (packing common score grids, label shifts, offset translations), and transport is a lattice isometry, negative graph pairing proves cost convexity; triangle inequality gives Lipschitz constant 1 for D1 (two sides, each half); the pair submodularity just proved gives word-cost submodularity. For a constant input score, compatible offset filtrations make transported input equal output, so cost zero. Submodularity of cost against a constant-score state implies each join and meet has cost at most original (both nonnegative). Applying both clips to a box. Counterexample if offset compatibility omitted: one position, identity matrix, input offset 0, output offset 1, constant input; cost 1/2. Hence zero constant cost is not automatic. Common translation of underlying scores preserves cost and positive homogeneity holds with zero offsets; general offsets cannot be ignored. Weighted nonnegative sum of word costs has Lipschitz constant at most sum of weights and same convexity/clipping. This verifies the conditional derivations p.80.

Finally, if a minimizer X_* of F(X)=L(X)+1/2 E D(X,Y)² actually exists in a convex score box, the comparison and convex L give F([X_*,X]_t)≤(1−t)F(X_*)+tF(X)−t(1−t)D²/2. Minimality yields F(X)−F(X_*)≥(1−t)D²/2 for each 0<t≤1, hence ≥D²/2 by arbitrary positive t. Uniqueness at distance zero follows. This is only a gap bound **conditional on existence**; neither standard completeness of finite modular lattices nor this inequality proves legal nonstandard minimizer existence. The iteration on pp.81 onward is next.

## 5. Exact finite controls

Python 3 standard library. A 2-dimensional F₂ space and 12 flags on the grid −1,0,1, all ordinary finite algebra. Unnormalized integer dimension for squared comparisons; graph cost test normalizes the sides. No real cryptographic targets or floating point.

```python
from itertools import product
from fractions import Fraction as F
V=frozenset(range(4)); zero=frozenset([0])
S=[frozenset(x for x in V if b>>x&1) for b in range(1,16,2)]
S=[u for u in S if all(x^y in u for x in u for y in u)]
def dim(u):return len(u).bit_length()-1
def join(u,v):return frozenset(x^y for x in u for y in v)
# Flags: scores -1,0,1 with upper cuts V,U,W,0
flags=[(V,u,w,zero) for u in S for w in S if w<=u]
def masses(X,Y):
    return [dim(X[i]&Y[j])-dim(X[i+1]&Y[j])-dim(X[i]&Y[j+1])+dim(X[i+1]&Y[j+1]) for i,j in product(range(3),repeat=2)]
def cost(X,Y,p):
    return sum(n*abs(i-j)**p for n,(i,j) in zip(masses(X,Y),product(range(3),repeat=2)))
def jf(X,Y):return tuple(join(u,v) for u,v in zip(X,Y))
def mf(X,Y):return tuple(u&v for u,v in zip(X,Y))
counts=[0,0,0,0]
d2={(X,Y):cost(X,Y,2) for X,Y in product(flags,repeat=2)}
d1={(X,Y):cost(X,Y,1) for X,Y in product(flags,repeat=2)}
for A,B,C,D in product(flags,repeat=4):
    for d in (d1,d2):
        assert d[jf(A,B),jf(C,D)]+d[mf(A,B),mf(C,D)]<=d[A,C]+d[B,D]
        counts[0]+=1
    q=d2[A,C]+d2[B,D]-d2[A,D]-d2[B,C]
    assert q*q<=4*d2[A,B]*d2[C,D]
    counts[1]+=1
# midpoint score grid -1,-1/2,0,1/2,1; use doubled integer scores
for A,B,C in product(flags,repeat=3):
    M=[]
    for k in range(-2,3):
        u=zero
        for i,j in product(range(3),repeat=2):
            if i+j-2>=k:u=join(u,A[i]&B[j])
        M.append(u)
    M.append(zero)
    md=sum((i-2-2*(j-1))**2*(dim(M[i]&C[j])-dim(M[i+1]&C[j])-dim(M[i]&C[j+1])+dim(M[i+1]&C[j+1])) for i,j in product(range(5),range(3)))
    assert md<=2*d2[A,C]+2*d2[B,C]-d2[A,B]
    counts[2]+=1
# Graph flag indicator pairing at all common thresholds.
for a,b in product(range(1,4),repeat=2):
    if a==b:continue
    def f(x):return (a if x&1 else 0)^(b if x&2 else 0)
    G=frozenset(x | (f(x)<<2) for x in V)
    for X,Y in product(flags,repeat=2):
        pair=F(0)
        for U,W in zip(X[1:3],Y[1:3]):
            Q=frozenset(x|(y<<2) for x in U for y in W)
            pair+=F(2*dim(G&Q)-dim(Q),4)
        TX=tuple(frozenset(f(x) for x in U) for U in X)
        assert pair==-F(cost(TX,Y,1),4)
        counts[3]+=1
print(len(flags),counts,sum(counts))
```

Observed (exit 0): 12 [41472, 20736, 1728, 864] 64800. Counts: pair-cost submodularity checks, squared absolute four-point inequalities, midpoint CAT(0) inequalities, graph flag cost identities. Zero numerical rounding error. No Lean run.

## Disposition and next task

Independently reconstructed two-flag apartment, greedy supermodular pairing, CAT(0)/four-point comparisons, integrated order metric and squared/L1 submodularity, graph word cost and objective-gap uniqueness under named assumptions. Historical Cornut Prop.6 establishes finite geometric comparator; actual Deep legal families, internal apartment constructions and nonstandard minimizer existence are still dependencies. Counterexamples isolate false stronger associativity, threshold continuity, unbounded-score L1-to-L2 inference and incompatible offsets. No decisive global gap established. Next: BSD pp.81 onward §3.6.2.5, sampled proximal update, averaging/rounding error bounds, telescoping optimality and jointly legal existence. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD independently unestablished. No changes to other repositories, publication, cost or cryptographic-target tests.
