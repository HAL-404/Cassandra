# Audit 149 — radix register action and nonduplicating transfer

Date: 2026-12-28 (Central). Continues audit 148. Historical baseline through 2026-12-18 unchanged. No claims from the later manuscript are accepted as axioms.

## Sources

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, pp.71–78, Definitions 3.47–3.53, Theorem 3.50(1)–(2), §3.6.2.1–2. SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, recomputed. Subsequent proximal flag assertions deferred to next audit.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec. 19, 2026, public openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. [Pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L38463). Lines 38486–38562 (Vol/Unroll), 38648–38744 (packing theorem and proof), 38776–38807 (PP compatibility), 38922–38944 (grading), 39330–39403 (tape axiom and natural cuts).
- Classical comparator: [Stacks Project, Proposition 10.9.3, tag 00CP](https://stacks.math.columbia.edu/tag/00CP), localization extends a ring map when the inverted scalars are units (ordinary commutative domain, image central for endomorphism matrix extension). [MIT 18.03, 2018 course notes, p.82, eq.285](https://math.mit.edu/~dunkel/Teach/18.03/2018_CourseNotes.pdf#page=82), rank-nullity and pivot count for ordinary finite linear algebra. These verify classical components only, not nonstandard tape/Unroll realization.

## 1. Packing and admissibility, with error accounting

Vol assigns each comparable volume class a category, with |U|_v=(v'/v)|U|_{v'} for comparable units only. Unroll supplies existence of jointly legal solutions on internal acyclic diagrams of permitted depth, homogeneous additive relations and admissible objects; it specifically denies an induction principle for arbitrary *external* assertions along such paths ([34] 38519–38540). No inference of Unroll from standard finite PP logic.

For packing a tree with leaf count n, if a node with child counts p,q has length x=(p x_l+q x_r)/(p+q), exact weighted average yields the global mean. For two legal candidate packs, symmetric gap d(U,V)=|U+V|−|U∩V| is additive across biproducts and obeys the same weighted recursion. Legality of internal scalar representatives and moderate depth allow averaging by level; padding completed nodes leaves weight total one. If each normalized relation has error ≤δ, the root differs from mean by ≤Dδ for depth D. This is independent of total number of leaves; no direct transport across incomparable units. With equal leaves and faithful length the exact residue gives uniqueness; existence and cross-tree permutation equivariance use the source's Unroll and splitting/Benes argument (38716–38744). PP uses finite products, incidence, addition, images and intersections commuting with direct sums; by legal tree uniqueness these operations commute with pack ([34] 38776–38807). It is not a proof of legal hyperfinite sums in arbitrary categories.

## 2. Explicit matrix budget bounds and the radix congruence

For degree H number field with integral basis β_i and embeddings σ_j, set M=max(1,|σ_j(β_i)|). Embedding matrix E=(σ_j(β_i)) has determinant with |det E|²=|disc(β)|≥1, since discriminant is a nonzero integer for a separable extension. Cofactor bound (H−1)!M^(H−1) gives coordinates of β_iβ_k bounded by H! M^(H+1); coordinates of 1 bounded by H! M^(H−1). Thus log of positive coordinate magnitudes ≤H log H+(H+1)log M, and basis structure constants are integral. For rational matrix with N entries each numerator/denominator bit length ≤B, clearing by product of all denominators gives integral entries of bit length ≤(N+1)B+O(1). An r×r minor with integer entries bounded by 2^D has absolute value ≤r! 2^(rD), so bit length ≤rD+r log₂ r+2. Adjoints/cofactors and common denominators therefore bound inverses by polynomials in dimension and bit length; list products add bit lengths plus intermediate log dimensions after clearing denominators. If logs of these parameters are Small, fixed polynomial overhead remains Small; same for P-moderate log bounds. These are explicit elementary justifications for p.76's minor formulas.

Let R≥2 integer, J≥1, and Δ(z)=A(z)−A'(z) of degree <J with integer matrix coefficients entrywise bounded by M_Δ. If Δ(R)≡0 mod R^J, define
B_h=R^(−h−1) Σ_{i=0}^h Δ_i R^i, for 0≤h<J.
Every prefix sum is divisible by R^(h+1), since the remaining terms and R^J are. Thus B_h integral; Δ_h=R B_h−B_{h−1} (B_{−1}=0), so Δ=(R−z)B mod z^J. Moreover
|B_h|≤M_Δ(1−R^(−h−1))/(R−1)≤M_Δ/(R−1)
entrywise. Converse by evaluation at R is immediate. This independently proves the crucial carry identity, with coefficient bound (p.77). In square or rectangular matrices all estimates apply entrywise with matched dimensions.

Conditional categorical use: choose signed radix expansions of any bounded matrix modulo R^J. Convolve by the single wider tape matrix, split into radix output digits, shift each digit by its index and truncate. Under the tape axiom and compatible radix inclusions (39330–39386), multiplication by R followed by this normalization equals the lane shift z; thus the bounded carry B cancels and the normalized morphism depends only on residue. Composition reduces to convolution product mod z^J, using compatibility with widening, shifts and each digit inclusion; the number of summands in normalization is controlled by the finite charge, not a claim that J individual unnormalized summands may be added as a moderate list. Coefficients of polynomial products have at most J times the middle matrix dimension summands, and log J is Wide hence Deep-moderate, so charge bounds allow the additional exponential factor. This argument imports jointly legal wider-tape actions and radix operations; the polynomial identity alone does not establish them.

## 3. Inverting scalars and rank

With d positive infinite, G=exp((log d)^2), J dyadic nearest exp(d^.00003), and budget bit lengths B with log B≤d^.00002+o(1), for any fixed k>0,
log(B G^k/J) ≤ d^.00002+o(1)+k(log d)^2−d^.00003+O(1)→−∞.
Hence B/J is Deep-negligible; the same holds for any i≤B. The forward shift by i loses i/J source length and misses i/J target length by the lane mask rule. Its kernel/cokernel therefore vanish after Deep strictification, so it is an isomorphism. For scalar n≠0, its odd part is a unit modulo R^J (R=2^b); its inverse is represented by a J-digit residue, which must be allowed even if outside Small budget. The 2-primary factor 2^v divides R^i for i≤B, and since its product with the complementary commuting scalar is invertible, both factors are invertible. Centrality and cross multiplication give rational action independent of chosen denominator; this is the localization argument above. An isomorphism preserving a cut of the same normalized length on each side also has inverse preserving the cut: containment with equal lengths gives equality by faithfulness.

Important scope: for finite ordinary J, the shift is nilpotent and has nonzero defect i/J; it is NOT invertible. The manuscript uses internal infinite J and only external standard finite composition identities after negligible-rank quotient. One cannot take a nonstandard J-fold composite in the external category by ordinary induction. A supposed finite realization over Z/R^J with 1-digit object Z/R is impossible even before inversion: the additive group Z/R² is not the direct sum (Z/R)² (different exponents). This is a counterexample to naive digit-group modeling, not a contradiction to the stated tape axiom.

For rational or K-matrix rank r between m and n slots, finite-field-independent rank normal form follows by invertible row/column matrices from a nonsingular r-minor (Schur complement vanishes); actual matrices in budget by §2. Conditional action sends these to isomorphisms, partial identity to a projector onto r target slots; its target-volume image length is r/n. Over K the regular representation multiplies rational dimension and target dimension by H, so the same fraction holds. No actual construction of Deep tape is supplied by this scalar calculation.

## 4. Twenty colors — explicit strip bound

Let L=C/b positive integer, color(h)=floor(h/L) mod 20 for 0≤h<J. A shift by L moves a retained lane to the next color exactly, excluding the truncated terminal lanes. For a forward shift k≤jL+E (j=0,...,4, E≥0 integer), a lane with within-block remainder r<L−E satisfies floor((h+k)/L)−floor(h/L)≤j. The bad lanes are contained in the final E positions of each run (if E≥L the estimate remains trivially valid). Count ≤ceil(J/L)E; relative loss ≤E/L+E/J, including the last partial run. Thus if radix charge normalization adds at most one place and signed coefficient shifts have s-moderate excess E, the off-range block rank is bounded by this fraction, per target block for square matrices: restricting source to the good mask annihilates it, so it factors through the bad mask. Here L exceeds every standard power of s and log C is Tiny, while J has Wide log; E/L and E/J are s-negligible. Signed expansion is essential: using the positive residue of a negative small integer instead can fill all J digits and give a false locality claim. This verifies numerical support estimates conditional on the p.77 convolution support and natural register masks, not independent construction.

## 5. Nonduplicating DAG uniqueness and trimmed graph comparison

For cuts U,V in an object with faithful additive length, define δ(U,V)=ℓ(U)−ℓ(U∩V). Direct sums add δ in common volume units; isomorphisms preserve it. For grading by projection p:A⊕B→A with kernel B, rank-nullity yields ℓ(U)=ℓ(pU)+ℓ(U∩B). Since p(U∩V)⊆pU∩pV and (U∩V)∩B=(U∩B)∩(V∩B),
δ(pU,pV)+δ(U∩B,V∩B)≤δ(U,V).
This also holds for any morphism f and its kernel, as elementary exact sequences show. For a general projection alone equality need not hold (diagonal versus first summand gives both same image and zero kernel despite positive original gap).

In a finite DAG with leaf cuts, direct-sum/isomorphism gates and paired grading gates, write each gate's summed output directed gaps ≤ its summed input gaps +η_g. Treat both grading outputs as one gate accounting equation even if Unroll presents them separately. To bound a particular output, sum the gate inequalities on its ancestral subdiagram including unused outputs as nonnegative boundary terms. Each intermediate wire cancels once because output is used at most once. Thus its gap ≤Σ_leaf δ +Σ_g η_g. With M gates and representative error ≤η, bound ≤Σ_leaf δ+Mη. Reverse order gives symmetric bound, and exact agreed leaves imply gaps zero in both directions, hence equality. This proof uses only internal sums on moderate count and uniform scalar residue errors, no external induction along nonstandard depth; [34] 38539 explicitly forbids that induction. BSD size Small counting arities is indeed Deep-moderate, and tuple arities likewise make the volume ratios moderate. One cannot sum normalized lengths in inconsistent units; source specifies single-register units (p.73). If outputs may be duplicated, a single lost dimension repeated in two branches and then direct-summed yields twice the loss. The hypothesis is necessary for the stated unweighted leaf-error budget.

For graph comparison (BSD p.78): after exchanging hidden/external H and repeating width-a tape over J/a blocks (a dyadic Deep-moderate, so a divides J), radix split identifies natural leaves, constant signed permutations and ±1 shears by matrix-law on each digit. The only changes are graphs. If a graph matrix has trim 0, a charge-zero constant polynomial suffices. If 0<t<a and each coefficient is bounded by R^t exp(C), use a signed t-digit representation with the top digit allowed charge one: lower digits are bounded by R; top quotient bounded by R exp(C)+1. The source mask permits h≤a−t−1; coefficient index i≤t−1 implies h+i≤a−2, so the extra normalized digit at h+i+1 remains inside the block. Reassembling by radix gives on digit h the scalar matrix Σ_i R^(h+i) A_i, identical to the trimmed matrix on that digit. Therefore conditionally the trimmed graph embeds in full graph and has length deficit t/a. This uses actual radix/matrix law and graph packing uniqueness; finite scalar carry test below only verifies the algebra of reassembly. Sum directed gap inequalities in both orders: reverse gaps vanish, so trimmed cuts are contained in full cuts; forward gaps equal length differences and are at most Σ_q t_q/a. Thus the combinatorial error and uniqueness parts of Theorem 3.50(2) follow under its category/legality assumptions.

## 6. Exact finite controls

Python 3 standard library, deterministic seed. Integer arithmetic only; small finite vector spaces for rank identities, no cryptographic target, no attempt to model the nonstandard tape.

```python
from itertools import product
from random import Random
rng=Random(149)
counts=[0,0,0,0]
for R,J in product(range(2,9),range(1,6)):
    for _ in range(128):
        a=[rng.randrange(-3*R,3*R+1) for _ in range(J)]
        # construct a congruent representative via a signed carry polynomial
        B=[rng.randrange(-3,4) for _ in range(J)]
        b=[a[h]-(R*B[h]-(B[h-1] if h else 0)) for h in range(J)]
        D=[x-y for x,y in zip(a,b)]
        assert sum(D[h]*R**h for h in range(J))%(R**J)==0
        for h in range(J):
            z=sum(D[i]*R**i for i in range(h+1))
            assert z%(R**(h+1))==0 and z//R**(h+1)==B[h]
            assert abs(B[h])*(R-1)<=max(map(abs,D))
            counts[0]+=1
for R,a,t in product((2,3,4,5),range(2,9),range(1,8)):
    if t>=a:continue
    for _ in range(20):
        A=[rng.randrange(-R,R+1) for _ in range(t)]
        x=[rng.randrange(R) for _ in range(a-t)]
        out=[0]*a
        for h,xi in enumerate(x):
            for i,Ai in enumerate(A):
                assert h+i+1<a
                # exact signed two-digit decomposition of raw contribution if magnitude<R^2
                low=(Ai*xi)%R; high=(Ai*xi-low)//R
                out[h+i]+=low;out[h+i+1]+=high
        assert sum(v*R**i for i,v in enumerate(out))==sum(v*R**i for i,v in enumerate(A))*sum(v*R**i for i,v in enumerate(x))
        counts[1]+=1
# Directed-gap grading: projection and kernel of intersection embed in output intersections.
V=frozenset(range(8))
subs=[frozenset(i for i in V if (b>>i)&1) for b in range(1,256,2)]
subs=[u for u in subs if all(x^y in u for x in u for y in u)]
def dim(U):return len(U).bit_length()-1
def gap(U,W):return dim(U)-dim(U&W)
for a,b,c in product(range(8),repeat=3):
    def f(x):return (a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0)
    K=frozenset(x for x in V if f(x)==0)
    images={U:frozenset(f(x) for x in U) for U in subs}
    for U,W in product(subs,repeat=2):
        assert gap(images[U],images[W])+gap(U&K,W&K)<=gap(U,W)
        counts[2]+=1
# Exact strip counting for truncated forward shifts.
for J,L,j,E in product(range(1,49),range(1,9),range(5),range(5)):
    for h in range(J):
        if h%L>=L-E:continue
        for k in range(j*L+E+1):
            if h+k>=J:continue
            assert ((h+k)//L-h//L)<=j
    bad=sum(h%L>=L-E for h in range(J))
    assert bad<=((J+L-1)//L)*E
    counts[3]+=1
print(counts,sum(counts))
```

Observed output: [13440, 2240, 131072, 9600] 156352 (exit 0). Counts: carry-prefix identities, trimmed-block reconstructions, directed-gap grading inequalities, color strip counts/support tests. Zero numerical rounding error; no Lean run.

## Disposition / next task

Proved carry identity/bound, determinant/bit-budget bounds, quantitative color-strip estimate, nonduplicating DAG error and directed-gap uniqueness. Reconstructed conditional convolution/localization/rank/trim transfer of BSD Theorem 3.50(1)–(2); distinguished finite-model obstruction from actual nonstandard hypotheses. No decisive contradiction; Deep tape realization, jointly legal Unroll with its admissible objects and matrix law, source's earlier geometric/model assumptions remain unverified. Next BSD pp.78–81 §3.6.2.3–4: flag apartment, CAT(0) and quadrilateral inequalities, integrated directed-gap and L1/L2 submodularity, graph flag cost identity and clipping; then pp.81 onward proximal iteration existence, contraction and nonstandard joint execution. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No other repository modifications, public publication, spending changes or cryptographic-target tests.
