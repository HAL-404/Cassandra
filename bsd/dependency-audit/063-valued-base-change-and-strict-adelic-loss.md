# 063 — Valued base change, strict adelic descent and coefficient removal
2026-12-23 | Continuation of 062 | Addison James / Cassandra BSD independent reproducibility

Read charter, current log, audit 062 and earlier conditional audit 037. This run closes the specific base-change descent dependency left conditional in 037 §3 and sharpens the finite loss at the equality boundary; it does not re-count the weaving experiment. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No changes to historical baseline; no Lean/lake executable or kernel run.

## 1. Source map and historical comparator

Newer candidate pinned at [6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths relative to src/:
- Lib/Valuation/Gauss/Norm.lean (9c59021a41342b6beb7e8a36f1b5adf0bf349e7a), supTerms_mul and monoidGauss.
- Lib/AsymptoticSpectrum/Tensor/RealPowers.lean (dcb1cb7392969ca0bf6f03abdb199c3ce527221731), 35–74, valuation, real group algebra, zero seminorm and extension of coefficient values.
- Lib/AsymptoticSpectrum/Tensor/Classes.lean (fcf551590deb603899a19b22ca08b747eb639611), 236–262, scalar extension, push and images.
- New/Model/Geodesic/ValuedPoints/BaseChange.lean (9ecd4bc0a086ea5836f677f79d121a6131af0204), 49–62, 92–117, local log bounds and descent of witnesses.
- New/Model/Geodesic/ValuedPoints/AdelicLogBounds.lean (6ccaa23bb17ede1babd3dc6ec74d30920149953b), 46–68, 124–136, 148–174, 180–210.
- New/Model/Geodesic/RandomPoint.lean (b49e7b5570019f5434fd71b9307dec09309ac7e743), 47–77 (full blob SHA here corrects the truncated SHA in 037). 
- New/Model/Geodesic/ValuedPoints/Segments.lean (a5bc64672731d81c09399b77468e84cd0b9f8858), 123–162.
- New/Seed/Tensor/AsymptoticRestriction.lean (3011972b598a97b05960c1d308049d67a91c8da6), of_forall_pos, trans_add, of_nsmul_of_finite, scale; see audits 039 and 062.

Historical reference, separately dated: Piotr Achinger, *Introduction to Non-Archimedean Geometry*, lecture notes version November 22, 2020, [Lemma 3.2.2, p.29](https://achinger.impan.pl/rigid/notes-nov22.pdf#page=29), proves multiplicativity of the usual polynomial Gauss norm over a nonarchimedean field by reduction to the residue polynomial domain. That proof is not a ready-made theorem for arbitrary coefficient rings with valuation kernel and arbitrary real exponents. Reconstruct the required variant below. The selected-prime product formula for integral elements was already checked independently in 037 §3 against MIT arithmetic geometry notes.

## 2. Real-power Gauss valuation over a ring, including a valuation kernel

Let O' be a commutative unital ring with a multiplicative nonarchimedean real-valued valuation v:O'→[0,∞), v(0)=0, v(1)=1, allowed to vanish on nonzero elements. Define the real group algebra A=O'[R], formal finite sums P=Σ_r a_r Y^r with convolution multiplication (not convergent series or real-variable functions). Put G(P)=max_r v(a_r) exp(r) with zero for the empty support. Finite support is essential to attaining the maximum. Triangle and upper product inequality follow directly from the ultrametric coefficient inequality and the multiplicative character exp(r+s)=exp(r)exp(s).

If G(P)G(Q)=0, the upper product bound already yields equality. Otherwise take the largest real exponent r0 attaining G(P), and largest s0 attaining G(Q). In the coefficient at r0+s0 the term a_r0 b_s0 has weighted value G(P)G(Q)>0. Any other pair r+s=r0+s0 cannot have both weighted values maximal: if both maximal then r≤r0, s≤s0 and equality of sums implies r=r0,s=s0. All other weighted products are strictly smaller. Removing their shared positive exponential factor shows one coefficient summand strictly dominates every other in valuation. In an ultrametric valuation the value of a sum with one strictly dominant term equals its value, by applying the triangle inequality also to that term as difference; induction on the finite remainder suffices. Therefore G(PQ)≥G(P)G(Q), proving equality. This alternative to the candidate's UniqueSums abstraction uses only the total order on real exponents. It proves the source's needed Gauss extension even if O' is not a field, has zero divisors, or v has a kernel.

Embedding O' at exponent zero preserves v. The monomial Y^r is a unit, inverse Y^(-r), with G(Y^r)=exp(r); G is not bounded by 1 on the extended ring (nor is that required). Separately put the identically zero seminorm on A. Then every finite coefficient form over A has mass zero, and norm submultiplicativity and the bound on the unit seminorm hold trivially. This is NOT the Gauss valuation; distinguishing the two is necessary when using Hull's exponent on form mass. If O→O' is an algebra homomorphism it need not be injective, and its composite O→A has valuation bounded by 1 provided v≤1 on O'. Only the restriction to O is used for the descent.

## 3. Base-change images and forms (previously conditional in 037)

For a tensor representative with finite sample set Ω, weights μ:Ω→O, local partitions, merged along g, its image on output set I is given by a box E⊆I×Ω and fibre sum S(i)=Σ_{ω:(i,ω)∈E} μ(ω). Let f:O→A be any unital ring homomorphism. The set of admissible boxes depends solely on partitions, not on the coefficient ring or support of nonzero weights. For every E, f(S(i))=Σ f(μ(ω)). Conversely every image over A of this extended representative has just such a box, which defines the image over O. For tensor classes the same conclusion follows by using representative independence (the equivalence is sample renaming with matching weights and partitions, as in 039). Thus the exact image-set identity Classes:254 holds; injectivity, flatness and preservation of nonzero weights are unnecessary. Merging commutes with replacing weights; so does Kronecker product via f(μν)=f(μ)f(ν), and the scalar unit. The preservation of order follows from inclusion of image sets after all merges. If images were defined by arbitrary local matrices over A, rather than 0–1 boxes, descent would fail: the scalar unit over Z extended to Q can become 1/2 by a rational matrix, whereas integer matrices cannot produce 1/2. Thus the particular image definition matters.

Let H(δ,e;(f_*a,u),f_*B) hold at one valued point with A as above. For any fixed original image S of a, the extended image f(S) satisfies the local hull. Choose its finite witnesses (at most exp(e)) before any form or threshold. Each chosen alternative is the base change of an element (b_j,y_j)∈B; choose a preimage without assuming uniqueness. Each chosen image lifts to a valid original image R_j of that b_j by the exact box argument. This gives one finite lifted family independent of test form φ, c and threshold T. For φ:I→O, the extension fφ has mass zero; take c_local=0. Ring homomorphism distributivity gives (fφ)·fR_j=f(φ·R_j), and likewise for S. If φ·R_j=0 whenever y_j≤T, all local strict witness inequalities at threshold -T hold: for cheap j the value is 0<exp(y_j-T), and for expensive j the value is bounded by 1<exp(y_j-T). Consequently the local hull yields the STRICT estimate
    v(f(φ·S)) < exp(u+e−T).
BaseChange:92–117 states only ≤, obtained by weakening this very strict conclusion. The source notation v(f(z)) means the valuation on A extending v on O'; no nontrivial claim of injectivity. All δ disappear at c_local=0, including δ<0. If the bounded-on-O hypothesis is removed, the implication is false even for unit tensor with exact unit witness at price zero and e=0: use O=Q, the 2-adic valuation, threshold T=−1 and φ=1/8, giving value 8>exp(1), while cheap-witness condition is vacuous. The local hull with identical target/witness is valid irrespective of that form. Zero seminorm is the other distinct premise enabling c_local=0.

## 4. Improved finite adelic bound, exact equality boundary

Assume the source WeightedValuedPoints upper-bound product formula for all nonzero algebraic integers z, with finitely many places indexed by i=1,...,s, weights w_i of sum 1 and mass coefficient λ. Their nonnegativity follows by taking z=1, other upper bounds zero, and increasing a single bound; hence s≥1 and some weight is positive. Denote house by H_K to distinguish it from a hull. Given tensor mass≤exp h and form mass≤exp c (c≥0), one has H_K(φS)≤exp(c+h): expand the scalar pairing into sums of μ(ω)φ(i) over E, bound by the full product of the two masses using triangle and submultiplicativity. This works for complex and real embeddings, with no claim of house multiplicativity.

Allow place-specific log losses e_i and local prices u_i; combine the witness lists from §3. Write n_i for the actual number chosen, n=Σ n_i, and U=Σw_i u_i+λh. For a global loss E satisfying
    n≤exp(E),   E≥Σ w_i e_i,
claim the global trivial-valuation hull at price U and exponent λ holds. In particular a uniform choice independent of S is E=log(Σ_i exp(e_i)): it bounds n and dominates each e_i, hence their weighted mean. The simpler E=max_i e_i+log s also works. The source's common e case follows at the **exact** boundary E=e+log s, removing its strict surplus and the later +1.

Proof: test vanishing on all combined witnesses of price ≤T=U+E+λc. If z=φS were nonzero, §3 gives v_i(z)<exp(u_i+e_i−T) at EVERY place. Select any i0 with w_i0>0. Even if that local value is zero (the valuation may have a kernel), by strict positivity of the threshold a sufficiently small η>0 still gives v_i0(z)≤exp(u_i0+e_i0−T−η). Keep non-strict bounds u_i+e_i−T at other places. The product formula at these upper bounds and house exp(c+h) gives
    0 ≤ Σw_i e_i−E−w_i0 η <0.
Contradiction. The trivial-valuation threshold equivalence (062) yields the hull. This improves the proof even when E=Σw_i e_i and n=exp E, where the weakened ≤ estimates would only give 0≤0 (e.g. z=1 shows why that is not a contradiction). Empty witness lists pose no issue: the test is vacuous, and strict estimates apply all the same. No logarithm of a possibly zero valuation has been taken, and no uniform choice of η for all forms is needed; the witness list and E remain independent of the form. This is a paper-level refinement, not a change to the candidate's source.

## 5. Fixed finite alternatives and coefficient removal

For R_0(q,adelic(B)), choose its fixed finite witness family Y of adelic bounds. For each y∈Y and each i choose a local R_0 witness subset from the base-changed B; pull back each finite list (finite set choice) and union over finite Y and places to one finite Z⊆B. Fix each mass exponent h_y and price decomposition y.2=Σ_i w_i u_yi+λ h_y. For a product of k members of Y local prices and log masses sum. By finite-set aggregation from 039, for each place its entire finite family of base-changed y has a set relation to base-changed Z, not merely the independent singleton bounds. This ensures the constant D_i is independent of which product is chosen. At requested local rate ε, place i has loss e_i=εk+D_i. The preceding improvement gives E=εk+log Σ_i exp(D_i), or the source-style simpler εk+max D_i+log s with no +1. This proves R_λ(Y,Z), by increasing λ to λ+ε; compose with R_0(q,Y) using rate ε/2 at each stage to prove R_λ(q,B). λ is fixed, not yet removed by this step. All quantities are uniform in k. This supplies the previously missing descent and mass assumptions in 037 §3, conditional only on the stated local relations and relation laws (not on a proof of their desired geometry).

For the specific Segments:123–162 coefficient-removal implication, the prior 037 §4 derivation now has the following exact support map. Let N≥1, let each word alternative have coordinate prices y_a with total price, then scaling by 1/N gives their mean. Fix the finite lifted witness subset Z before the rate, and choose the N outcomes of each member as in RandomPoint:47–77. For every k-product of alternatives choose a single common coordinate with total coordinate price at most total of their means; projection fixes the diagonal target, and its choice depends only on the finite product, not the test form. The finite outcome union is inside {r:r≼C}. Reposition (039) applies to each product, followed by transitivity into C; final exponent λ/N. This is not an assumption that an actual functional on the word space has the sum metric. Taking a root of the possibly N-dependent positive power T with scalar-unit padding (039), one obtains R_δ(s,C∪{0}) whenever Nδ≥λ. For ALL δ>0 choose N large enough; although T nor the auxiliary finite witnesses need not be uniform in δ, C∪{0} is fixed finite. Thus of_forall_pos uses δ=ε/2 and internal rate ε/2 for each ε>0, enlarging witnesses to that same finite set and loss to εk+D; R_0 follows. This is the exact quantifier closure, not a continuity assumption across infinite alternative sets. All parts of this implication are now accounted for at paper level under the wordBounds hypotheses. Existence of long-word bounds for all required families, geometric minimality and the initial non-tree seed have their separate dependencies (037, 036, 060); no unconditional curved-functional or BSD theorem follows from the descent alone.

## 6. Exact reproducibility checks

Finite test of weighted Gauss valuations on Laurent polynomials (integer exponents as a subset of real exponents), p-adic and residue-field valuations over Z with kernel pZ, plus noninjective base change of 2×2 0–1 matrix images and pairings. No real cryptographic targets, floating point or external packages. Python 3:

```python
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
polys=[dict(zip([-2,0,3],a)) for a in product(range(-2,3),repeat=3)]
def conv(P,Q):
    D=defaultdict(int)
    for i,a in P.items():
        for j,b in Q.items(): D[i+j]+=a*b
    return D
def val(a,p,residue):
    if not a: return F(0)
    if residue: return F(int(a%p!=0))
    a=abs(a); r=0
    while a%p==0: r+=1; a//=p
    return F(1,p**r)
def norm(P,p,residue):
    return max((val(a,p,residue)*F(p)**i for i,a in P.items()),default=F(0))
products=0; zero=0; triangles=0
for p,residue in product((2,3),(False,True)):
    vals=[norm(P,p,residue) for P in polys]
    for i,P in enumerate(polys):
        for j,Q in enumerate(polys):
            n=norm(conv(P,Q),p,residue)
            assert n==vals[i]*vals[j]
            products+=1; zero+=not n
            assert norm({k:P[k]+Q[k] for k in P},p,residue)<=max(vals[i],vals[j])
            triangles+=1
images=0; pairings=0
for p in (2,3,5):
    for A in product(range(-2,3),repeat=4):
        for L,R in product(range(16),repeat=2):
            B=tuple(sum(((L>>(2*i+k))&1)*A[2*k+l]*((R>>(2*l+j))&1) for k,l in product(range(2),repeat=2)) for i,j in product(range(2),repeat=2))
            base=tuple(sum(((L>>(2*i+k))&1)*(A[2*k+l]%p)*((R>>(2*l+j))&1) for k,l in product(range(2),repeat=2))%p for i,j in product(range(2),repeat=2))
            assert tuple(x%p for x in B)==base
            images+=1
            for phi in ((1,-1,2,-2),(0,1,0,-1)):
                assert sum(x*y for x,y in zip(phi,B))%p==sum((x%p)*y for x,y in zip(phi,base))%p
                pairings+=1
print(products,zero,triangles,images,pairings)
```

Observed: `62500 6768 62500 480000 960000`. All assertions passed: 62,500 product checks including 6,768 zero-valued products, 62,500 triangle checks, 480,000 image checks, 960,000 form pairing checks. Exact zero arithmetic error. Using base p instead of exp for integer exponents corresponds to exponents r=i log p in the real group algebra. The experiments do not prove assertions for unbounded or noninteger exponent sets; the finite-support proof in §2 does.

## 7. Status and next task

Resolved base-change descent, Gauss valuation and mass coefficient removal at the stated paper-level interfaces; the equality-bound refinement avoids a strict slack in the finite loss bookkeeping. Earlier baseline/source version unchanged. Next: audit outstanding squared-distance/polar convexity interfaces and normed-plane magnification, then actual spreading gains and rank/analytic chain, keeping the previous finite-segment conclusions conditional on their geometric and seed premises. Independent unconditional non-tree seed, ERH and BSD remain unestablished. No decisive global gap proved; no professor decision needed.
