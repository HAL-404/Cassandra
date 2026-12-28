# Audit 148 — weighted slicing, flag laws, mesh wrappers and graph trimming

Date 2026-12-28 (Central). Continues audit 147. New claims dated Dec. 19 or later remain candidate arguments; pre-Dec. 19 baseline is unchanged.

## Sources and next obligation

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.70–71, §3.5.3 and beginning of §3.6, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed).
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec. 19, 2026, pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L40923). Read 40923–41128 (weighted product and flag laws), 41165–41293 (leaf transport), 41305–41539 (passage to real parameters), 24708–24738 (flag joint law), 29449–29491 (Ray Certificate), 37283–37411 (toolkit and slicing hypotheses), 38082–38164 and 38398–38440 (slicing proof), 7030–7063 (relaxation).
- Classical comparators: Stacks Project, [Lemma 12.10.6, tag 02MS](https://stacks.math.columbia.edu/tag/02MS), Serre quotient of an abelian category has exact quotient functor with specified kernel. [Optimal Transport and Wasserstein Distance](https://www.stat.cmu.edu/~larry/=sml/Opt.pdf), Carnegie Mellon lecture notes, §1 and coupling definition, refers to Villani (2003). Used only finite exactness/ordinary coupling calculus; neither establishes manuscript's WC or nonstandard legality. Historical standard theory kept separate from post-cutoff claims.

## 1. Conditional weighted product and component slicing

For an internal finite legal list of n components with nonnegative length ℓ_i, weights c_i>0, define ℓ_*=Σ c_iℓ_i. Write c_min=min c_i, c_max=max c_i. Then c_min max ℓ_i≤ℓ_*≤n c_max max ℓ_i. Thus in any scale with n,c_max,1/c_min moderate and an internal maximum, componentwise uniformly negligible lengths are equivalent to negligible product length. For faithful component lengths, exact zero product length implies each component zero. A zero weight would destroy this conclusion; without moderate reciprocals, a component of length 1 and infinitesimal weight is a counterexample after residue. The internal maximum, not a pointwise external estimate, is necessary. Additivity of length follows by summing component exact sequences; exactness of product category/family follows only when the specified legal subcategory is closed under these componentwise operations. Reindexing over component and parameter lists uses the already supplied legality, not existence of such lists by ordinary product-category theory. A uniform upper degree bound U yields ≤UΣ c_i if additive signed degrees are defined, with no cancellation of a −∞ degree by a +∞ term (upper bound required).

For each natural pair B_i⊆A_i, width-one volume v_i, interval length L_i∈(0,v_i], and π_i>0 with Σπ_i=1, use c_i=π_i/L_i, V*=Σc_i v_i≥1. First divide all lengths and degrees by V*, then divide by slicing fraction f=1/V*. These cancel; the final sliced length of cut U_i is Σπ_i ℓ_i(U_i)/L_i. This also applies to intersections, not just marginals. Prior to slicing, degree bounds per unit volume are weighted with probabilities c_iv_i/V*. After slicing, the critical degree is H_jΣπ_i u_ij as in audit 147. For 0<λ≤.56, λ≤log(2/λ) (since log(2/.56)>.56), so the constant term upper bound may be taken as 26000(C+1)tν log(2/λ) conditional on previous uniform minimax bound and canonical affinity. This is an explicit nonoptimized constant.

Audit 147's nonnegative increment hypothesis has a direct conditional justification BEFORE minimax: [34] 37387–37411 defines a natural pair and slicing theorem on each amplified component, not only on the final mixture. Lines 38117–38123 show critical evaluation induces isomorphisms on the cuts by strict fine length and equal proportions; 38148–38155 gives induced affine degree and integral critical evaluation on the interval. In particular the source slice has degree zero and evaluation is integral and an isomorphism on underlying objects. The WC integral-arrow inequality then gives nonnegative critical target degree; positive L_i and H_j imply u_ij≥0. This is conditional on the individual component module hypotheses, natural pair, degree rules and exactness, not circular use of the common weighted product. The proof of the local matching on sliced quotients is in 38398–38440; it explicitly requires lower-node surjectivity to correct a mismatched lift. This closes the scalar sign issue conditionally, not the module realization itself.

For Full semistability: if the original section V has degree zero and all its subobjects have nonpositive degree, and A⊆B⊆V both have degree zero, then deg(B/A)=0. Every subobject Z⊆B/A is P/A for A⊆P⊆B; deg(Z)=deg(P)−deg(A)≤0 (using induced subquotient degrees, not arbitrary alternate bundle structures). Thus slicing preserves semistability. Without both neutral endpoints this need not hold: a semistable degree-zero bundle can have negative-degree subbundles, and their quotients can have positive degree. Example on P¹, the surjection O²→O(1) given by the two homogeneous coordinates has kernel O(−1); positivity of the quotient also illustrates why the upper bound on the degree of a wrapper cannot simply be pushed to a quotient.

## 2. Independent flag-law and perturbation lemmas

Fix two descending flags V=X_1⊇⋯⊇X_{r+1}=0 and V=Y_1⊇⋯⊇Y_{s+1}=0 in an abelian category with positive additive length. For D_{jk}=ℓ(X_j∩Y_k)/ℓ(V), the mixed difference p_{jk}=D_{jk}−D_{j+1,k}−D_{j,k+1}+D_{j+1,k+1} is nonnegative: numerator equals the length of (X_j∩Y_k)/[(X_{j+1}∩Y_k)+(X_j∩Y_{k+1})], by modular dimension formula and intersection associativity. Telescoping gives total mass 1 and recovers every upper tail D_{jk}. Hence squared flag distances are linear functions of these probability masses, not of the individual distances. When component intervals are normalized and mixed with π_i as above, all tails, hence all joint cell probabilities and squared distances, are mixed with those SAME probabilities. The exact quotient functor preserves intersections, sums and incidence diagrams (finite limits/colimits in abelian setting). It need not preserve the originally defined degree without the separate WC rules.

For a computed signed table r with K cells, each r_j≥−δ, |Σr_j−1|≤τ<1, write N=Σ max(−r_j,0)≤Kδ and s=Σ max(r_j,0)>0. The correction p_j=max(r_j,0)/s satisfies exactly ||p−r||_1=N+|s−1|≤2Kδ+τ. If r_j comes from mixed differences of tail representatives with errors ≤η relative to a genuine table, then entry error ≤4η; clipping is nonexpansive against the nonnegative true table p*, and renormalizing gives ||p−p*||_1≤8Kη. If endpoints are anchored exactly, τ=0. For a score difference bounded in modulus by D, the squared-distance error for probability tables is ≤D² TV(p,p*)≤4 D²Kη (since cost lies in [0,D²]); the distance error is at most 2D sqrt(Kη). For any two probability laws on a finite grid of diameter D, common mass stays at the same point and leftover mass is coupled arbitrarily, giving W₂²≤D² TV. These estimates follow by direct construction and do not assume attained optimal couplings.

In [34] 29454–29456, scores are within [−f²,f²] on grid 2^(-ceil(20 log₂ f)); each axis has ≤4 f^22+1 points for f≥1, hence K≤(4 f^22+1)², D≤2f². These are Tiny (and e5-moderate), so if normalized tail errors are uniformly T=e17-negligible, correction and score errors remain e5-negligible even after multiplying by any fixed power of grid count or diameter. For the Ω average the errors are weighted by probabilities summing to 1; the cardinality of Ω need not itself be moderate, but joint representatives and internal maximum of errors are necessary. If L_i is divided out before computing tails, control of reciprocal L_i (audit 147) is needed; fixed raw precision alone would not suffice. This quantifies the correction step at 41082–41124.

For each fixed vector the target Gaussian G is identical across components. For ε>0 choose couplings γ_i of P_i and G with squared cost ≤W₂(P_i,G)²+ε. Their mixture Σπ_i γ_i couples Σπ_i P_i to G; taking ε→0 proves W₂(Σπ_i P_i,G)²≤Σπ_i W₂(P_i,G)². The same argument applies with matched varying targets but then the target is their mixture, not necessarily a Gaussian of the required variance. E.g. centered point mass and N(0,1) mixed equally gives an atom and is not a Gaussian. Also ordinary distance bounds do not imply arbitrary higher joint laws; here the Ray Certificate tests are exactly the pairwise squared distances, permutations and fixed-target marginals in 29449–29491, so the convexity argument suffices for those tests. If all component distances lie in [(z−ε)_+,z+ε] then their squared average lies between the squares of the same endpoints, giving exactly the original tolerance after square root. No assumption that distance itself is affine.

## 3. Leaf transport and wrapper reconstruction (conditional)

[34] 41165–41293: packed letters are cuts between the chosen endpoints. Invariance under generators passes to intersections and sums, and nonnegative submodular height forces both heights zero if the sum of the two original heights is zero. Section meet compatibility follows from repetition and prefix intersection; join compatibility follows from containment plus equal length using modular dimension identity and proportionality. Critical evaluation identifies these with slot cuts. Permutations reindex lanes; the intersection fraction follows by summing the component lengths with c_i and dividing by N. Matrices on the spectator index preserve the cuts only if the assigned letter is constant on that index, as in the theorem; swapping two different one-dimensional cuts in two lanes is an immediate counterexample to unrestricted invariance. Actual synchronization, block-graph uniqueness, PP legality and cost rules remain imported.

Wrapper: x=log a<y=log b, λ=y−x≤.54, t>0 standard. Round x down, y and t up to grid 1/B, obtaining x',y',t'. Then λ'−λ≤2/B, t'−t≤1/B, and
0≤t'λ'−tλ≤2t/B+λ/B+2/B².
For physical order floor(nt)/n, the upper bound increases by λ/n. Therefore the length loss tends to zero for fixed standard t,λ, and λ'≤.54+2/B<.56 for B>100. The comass difference likewise tends to zero: integrand exp(−s) on enlarged interval is ≤e^(1/B)/a, so 0≤ν'−ν≤(e^(1/B)/a)(2t/B+λ/B+2/B²), and adding the floor loss costs ≤λ/(an). This is uniform for a bounded away from zero and bounded t; not uniform over arbitrary shrinking a. Rounded endpoints retain inclusion and true disjoint bands can have overlapping wrappers, so disjointness tests must use true bands.

Provided the underlying restriction is epi and the length formula is faithful after strictification, its infinitesimal kernel is killed by the exact Serre quotient functor, making restriction an isomorphism. This does not ensure it is an isomorphism of bundles; the manuscript intentionally retains wrapper labels and transports them to true-slot underlying objects (41396–41402), avoiding the false quotient-degree inference above. At equal standard widths, integral prefix with equal degrees is a bundle isomorphism under the WC pole rule; on slots affinity yields inverse pole zero in the relaxation. For finite comparison paths, infinitesimal width deficits add at most path length times maximum deficit, so common enlarged targets identify finite composites. The degree relaxation theorem 7030–7063 is one-sided: upper degree or degree difference bounds survive if **every** induced quotient has a fixed lower slope bound (not a claim of equality). Toolkit 37316–37322 supplies conditional uniform lower quotient slopes for each fixed wrapper at bounded width and endpoints, including its slack t log2/a. With t bounded and a bounded below, λ log(2/λ) bounded even as λ→0, so whole degrees bounded above and quotient lower bounds suffice for uniform upper subdegrees. The Real WC construction, specialization on bars, degree relaxation and twist/lattice index identities in 41440–41539 remain dependencies.

## 4. First BSD §3.6 graph-trim loss, independent elementary lemma

For a morphism f:V→W in an abelian category with additive nonnegative length, and A'⊆A⊆V, let K=ker f. There is an exact sequence
0→(A∩K)/(A'∩K)→A/A'→f(A)/f(A')→0.
Indeed the kernel of the induced map consists of (A∩K)+A' modulo A', by taking a preimage in A' of the common image. This yields the exact identity
ℓ(A)−ℓ(A') = [ℓ(A∩K)−ℓ(A'∩K)]+[ℓ(f(A))−ℓ(f(A'))].
Each bracket nonnegative. For graph G of f and graph restricted to V' (prefix trimmed), projection onto source is an isomorphism, so if ℓ(V')/ℓ(V)=(a−t)/a with 0≤t≤a, the normalized loss is exactly t/a. Projection and kernel partition this loss by the identity, not two separate additive copies. When distinct outputs consume disjoint graph losses, sums are bounded by the sum of losses; reusing the same lost dimension twice can double the charged loss (f=id on a one-dimensional vector space trimmed to zero). This verifies the elementary sentence at BSD p.70 under actual graph existence, prefix and length axioms. It does not prove the tape-field action or Unroll uniqueness at nonstandard depth.

## 5. Exact finite tests

Python 3, standard library; finite vector spaces over F₂ used solely for elementary dimension identities, not cryptographic targets. All probability and grid calculations rational, no numerical rounding error.

```python
from itertools import product
from fractions import Fraction as F
from math import floor,ceil
V=frozenset(range(8))
subs=[frozenset(i for i in V if (b>>i)&1) for b in range(1,256,2)]
subs=[u for u in subs if all(x^y in u for x in u for y in u)]
def dim(U): return len(U).bit_length()-1
flags=[(V,u,v,frozenset([0])) for u in subs for v in subs if v<=u]
def table(X,Y):
    return tuple(dim(X[i]&Y[j])-dim(X[i+1]&Y[j])-dim(X[i]&Y[j+1])+dim(X[i+1]&Y[j+1]) for i in range(3) for j in range(3))
counts=[0,0,0,0]
for X,Y in product(flags,repeat=2):
    t=table(X,Y)
    assert sum(t)==3 and min(t)>=0
    for i,j in product(range(3),repeat=2):
        assert sum(t[3*k+l] for k in range(i,3) for l in range(j,3))==dim(X[i]&Y[j])
    counts[0]+=1
for a,b,c in product(range(8),repeat=3):
    def f(x): return (a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0)
    K=frozenset(x for x in V if f(x)==0)
    for U in subs:
        for W in subs:
            if W<=U:
                assert dim(U)-dim(W)==dim(U&K)-dim(W&K)+dim({f(x) for x in U})-dim({f(x) for x in W})
                counts[1]+=1
for a,b,c in product(range(-4,9),repeat=3):
    r=[F(a,8),F(b,8),F(c,8)]
    s=sum(max(x,0) for x in r)
    if s<=0:continue
    p=[max(x,0)/s for x in r]
    N=sum(max(-x,0) for x in r)
    assert sum(p)==1 and sum(abs(x-y) for x,y in zip(r,p))==N+abs(s-1)
    assert sum(abs(x-y) for x,y in zip(r,p))<=2*N+abs(sum(r)-1)
    counts[2]+=1
for B,x,y,t in product((4,8,16),range(-8,5),range(-3,15),range(1,6)):
    if y<=x:continue
    x,y,t=F(x,17),F(y,17),F(t,11)
    X,Y,T=F(floor(B*x),B),F(ceil(B*y),B),F(ceil(B*t),B)
    lam=y-x
    assert 0<=T*(Y-X)-t*lam<=2*t/B+lam/B+F(2,B*B)
    counts[3]+=1
print(counts,sum(counts))
```

Observed output (exit 0): [4356, 33792, 2072, 2970] 43190. Counts: pairs of flags with all tails checked, graph-loss identities, signed table corrections, mesh rounding bounds. Tests are controls for stated lemmas, not simulation of a WC or proof of nonstandard existence. No Lean run.

## Disposition

Conditionally resolved the sign requirement isolated in audit 147 directly from individual-component slicing. Established independent weighted positivity/coarsening, flag-cell, probability repair and W₂ mixture/perturbation, wrapper rounding, and graph loss lemmas. Actual categorical realization, natural cut existence and legality, local module surjectivity, and relaxation remain unverified; no decisive new global gap, no unconditional BSD claim. Next: BSD pp.71 onward Definitions 3.47–3.49, transfer theorem, PP graph/packing admissible comparable units, nonstandard-depth Unroll uniqueness and matrix-operation clipping error. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No other repositories, publication, spending or cryptographic target tests.
