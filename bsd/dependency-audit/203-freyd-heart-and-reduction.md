# Audit 203 — Freyd heart, additive degree length, and reduction exact sequences

2026-12-30 Central. Continue audit 202 at candidate §7.5.6 pp.460–461 (Defs.7.37–38), and formal parts of §7.5.7 pp.462–464 (Defs.7.39–41). Read charter, daily log, preceding proof audit, and uploaded manuscript pp.460–465. SHA256 independently verified 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This increment separates ordinary categorical lemmas from the arithmetic realization and does not assert a BSD theorem.

## 1. Historical dependencies (pre-Dec-19 baseline)

Candidate [17] P. Freyd, *Representations in abelian categories*, in Proceedings of the Conference on Categorical Algebra (La Jolla 1965), Springer 1966, pp.95–120, especially theorem 1.4 and proof pp.100–102 (weak kernels and projective realization). Public historical scan: https://pages.jh.edu/rrynasi1/FoundationsOFMath/Literature/Eilenberg%2BEtAl%28eds%291966ProceedingsOfTheConferenceOnCategoricalAlgebra.LaJolla1965.pdf#page=108 . Also Sebastian Posur, *A constructive approach to Freyd categories*, arXiv:1712.03492 (2017), published Applied Categorical Structures 29, 171–211 (2021), doi:10.1007/s10485-020-09612-y, https://link.springer.com/article/10.1007/s10485-020-09612-y : abelianness iff weak kernels. Candidate assumes actual kernels, sufficient and stronger. Candidate [19] P. Gabriel, *Des catégories abéliennes*, BSMF 90 (1962), 323–448, doi:10.24033/BSMF.1583, http://www.numdam.org/item?id=BSMF_1962__90__323_0 (bibliography verified). The Serre quotient theorem checked independently in Stacks Project Tags 02MP, 02MS, https://stacks.math.columbia.edu/tag/02MS : exact quotient by a Serre subcategory, kernel exactly that subcategory. These historical statements are not assertions of admissibility of the candidate's internal bundle categories.

## 2. Explicit Freyd presentations (proved)

Let C be an essentially small additive category with kernels (so finite biproducts and split idempotents). Write h_X=Hom_C(-,X). In the abelian functor category of additive contravariant functors to abelian groups set F_a=coker(h_A→h_B) for a:A→B. All h_X projective by Yoneda and objectwise exactness; every finitely presented functor has this form. Natural transformation F_a→F_c, c:C0→D, lifts to a map h_B→h_D by projectivity. Let b:B→D be the lift. Since its restriction to h_A lies in im h_c, lift that restriction through h_C0 via projectivity of h_A. Thus there exists u:A→C0 with b a=c u. Conversely such a square induces a map, and it is zero exactly when b factors through c (evaluate the transform on the class of id_B). This criterion is on the target map, not on both legs of the square; different relation lifts are harmless.

Cokernel presentation is F_[c,b]: h_(C0⊕B)→h_D. For kernel set K=ker([b,−c]:B⊕C0→D), projection q:K→B; L=ker([q,−a]:K⊕A→B), projection l:L→K. Then kernel is F_l. Indeed for every X, a class [x] in F_a(X) lies in the kernel iff b x=c y for some y:X→C0. By universal kernel property (x,y) is induced from a map into K. This map's class [x] vanishes iff q k=a z for some z:X→A, precisely the image of h_L(X). All identifications natural in X and use no arbitrary global choice. The cokernel argument is analogous by adding b(X) to relations. Hence the finitely presented subcategory is full, additive, closed under pointwise kernels and cokernels and is abelian, with exact inclusion. For a smallness objection, the ordinary theorem requires a set of objects up to equivalence or a suitable universe; legality of the internal category cannot be inferred from ordinary category theory.

An additive functor T:C→C' preserving these kernels induces an exact functor on presentations by replacing a with Ta, acts on squares, and respects the zero-map criterion. Kernel formula commutes by T preserving biproducts and kernels; cokernel formula by biproducts. More generally to an abelian target D', use coker(Ta) directly if T preserves kernels. In the latter case, kernel formula follows from its same element-free exact sequences (or apply exact underlying Hom in an appropriate abelian embedding); explicitly ker coker-map is the image in coker Ta of ker[Tb,−Tc], and its kernel is im of the projected second kernel. This proves exact extension without assuming T faithful. Morphisms can be zero after applying underlying-object functor even when nonzero in the Freyd category.

## 3. Alternating degree and the Serre heart (proved abstractly under stated inequalities)

Actual kernels give a finite projective resolution 0→h_(ker a)→h_A→h_B→F_a→0. For any additive-on-biproducts, isomorphism-invariant object function c:C→G (G abelian group), define c(F_a)=c(B)−c(A)+c(ker a). To justify independence: for two projective resolutions lift id_F to a chain map by projectivity successively; augmented maps induce identity in homology, making its bounded mapping cone exact. Any bounded exact complex of projectives is split exact by starting at its lowest nonzero term: the surjection onto that projective splits, then its kernel is projective, repeatedly. The alternating even/odd direct sums are isomorphic. All original and cone terms are representables, and an isomorphism between their sums is an isomorphism of corresponding C objects by Yoneda. Thus the alternating difference is zero, with no need to assign degrees to arbitrary nonrepresentable projectives. The horseshoe construction for a short exact sequence gives a projective resolution of middle term with termwise direct sums of outer resolutions (up to degree 2); using independence proves additivity. Split idempotents could also be justified by kernels of 1−e and e; no hidden closure under arbitrary summands needed for the cone equality.

Now assume a kernel-preserving additive underlying-object functor C→D to an abelian category with nonnegative additive rank r, actual induced subbundle and quotient objects, additive degree d on those induced sequences, and for any integral a:A→B:
d(A)≤d(ker a)+d(I), I=underlying image with induced target structure.
Assume induced quotient Q=B/I satisfies d(Q)≥−f r(Q), where f≥0 lies in the ordered coefficient ring and all values finite in that ring. Then extended r(F_a)=r(Q)≥0 by exactness, d(F_a)≥d(B)−d(I)=d(Q)≥−f r(F_a). Thus L=d+(f+1)r≥r≥0. On rank-zero F, d(F)=L(F)≥0; an underlying isomorphism can have positive degree difference, so underlying zero cokernel does NOT imply F_a=0. Conversely if a integral iso on underlying objects with d(B)=d(A), then L(F_a)=0 (and [34] pole formula yields integral inverse). This identifies exactly where arithmetic integrality and clipped slope bound enter; plain rank formula alone cannot ensure nonnegative degree. If the inequality has an error e then L≥r−e; one must kill e in the ordered residue before using an exact Serre criterion.

Given any additive L into an ordered abelian group with L≥0, zero-length objects form a Serre subcategory since L(B)=L(A)+L(C) for 0→A→B→C→0. Quotient is abelian; additive r,d vanish on the zero subcategory as L≥r≥0. They descend: for any quotient isomorphism use roofs with kernel/cokernel killed, and the same additivity shows equality of values; short exact sequences in quotient can be represented by subobjects after replacement by equivalent objects, so the descended functions are additive. L detects zero objects there. This is a faithful ordered-group-valued additive size, NOT necessarily an integer composition length or a proof of noetherian/artinian properties (positive values may have no lower bound).

Yoneda h preserves kernels; localization exact, so representable of induced subbundle is mono in heart. For induced U⊂V and Q=V/U, sequence h_U→h_V→h_Q is exact at h_V (because U is kernel of V→Q); q:h_V→h_Q need not be epi in Freyd category. Its cokernel extended r and d are zero by induced additivity, thus killed in heart. Result: exact induced subbundle sequence in heart. It would be invalid to assume Yoneda itself preserves all cokernels before quotient.

An ordinary model illustrating torsion: increasing filtration F0⊂F1⊂F2=V, rank=dim, degree=−sum of weights 0,1,2, maps preserve filtration. Kernel/quotient induced, filtered degree additive on induced sequences; map from one-dimensional weight-2 to weight-0 space by identity is allowed, underlying iso, Freyd cokernel has rank zero and degree 2. Reverse map is not integral. Inverting degree convention gives negative degree for that same integral arrow and violates nonnegativity, demonstrating necessity of the sign/degree inequality. Finite experiments below check lower bound for all filtration-preserving maps in F2².

## 4. Family calculus and exact uniformity obstruction

For ordinary finite index I, C^I has component kernels; Freyd construction commutes with finite products (component presentations assembled into a single tuple presentation), and quotient by pointwise zero-length objects also commutes with finite products. More generally assume an internal legal family category with pointwise kernels, the two sum/repetition adjunctions, reindexing and legal unit/counit. Kernel preservation of sum follows because it is a right adjoint to repetition (left adjoint alone would only ensure cokernels). Induced exact functors on Freyd categories and adjunctions descend through presentations: lift maps to square, component unit/counit induce natural maps compatible with relations, and triangle identities hold as equality of induced maps. Degree/rank of a summed presentation = sums of degree/rank by alternating formula and preservation of kernel. To descend to quotient, both functors must send zero objects of the chosen Serre subcategories to zero. For ordinary finite sums, immediate. For internal moderate sums, needs uniformly zero residual size and legal summation at the same scale; cannot silently infer from pointwise convergence on standard indices. Example for n by n arrays with a_(n,i)=1/n for i≤n: each entry tends to zero uniformly, sum=1; even maximum→0 is insufficient absent rate vs cardinality. At residue modulo all inverse powers of f, a legal maximum of finitely many internal nonnegative lengths which is itself f-negligible and count ≤f^C does suffice: for any standard m, max≤f^(−m−C−1), sum≤f^(−m−1). If index set larger than moderate, or maxima only external pointwise, this inference fails. The candidate needs legal max/finite-type scalar bound and a compatible summation residue. No additional uncountable-family existence is proved here.

Exact evaluation functors on family hearts jointly detecting zero objects are jointly faithful: for two maps with identical evaluations, evaluate image of their difference using exactness, images zero pointwise, hence image zero globally and maps equal. This proves the claimed implication in pp.461, without assuming components can be assembled into arbitrary morphisms.

## 5. Candidate [34] requirements and twist perturbation

Pinned newer source [34] openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex . Rechecked lines 13259–13278 (interval presentations/induced quotient degree), 13280–13296 (pole and inverse), 13319–13333 (integral cut inequality), 13335–13348 (legal direct sums, PP kernels), 13379–13395 (modular degree, slope bound), 13510–13542 (degree clipping demands legal selection; separation and Lipschitz), 13562–13603 (tails and perturbation). This independently locates hypotheses, not a proof that [34] axioms hold in candidate category. Need exact induced kernel structure, underlying exact category, degree and slopes in ordered residue, common compatible scales and legal families.

For twist Def.7.39, p.462: if raw functions d and d+φ have upper bounds U,U' and b(x)=max[d(y)−fΔ(x,y)], b'(x)=max[d(y)+φ(y)−fΔ(x,y)], with legal optimizers y,y', then
φ(y)≤b'(x)−b(x)≤φ(y'),
Δ(x,y)≤(U−b(x))/f, Δ(x,y')≤(U'−b'(x))/f.
Therefore if φ is S-Lipschitz, |b'(x)−b(x)−φ(x)|≤(S/f)max(U−b(x),U'−b'(x)). For clipped difference d_f(x)=b(x)−b(0), apply twice to bound error by sum of these two expressions at x and 0. If φ(x)=t ℓ(x)+ε(x) on relevant cuts, remaining error ≤|ε(x)|+|ε(0)|. This yields the twist slope d_f^D(x)−d_f(x)=tℓ(x) to R precision provided all maxima gaps and Lipschitz coefficient R-moderate, f outruns arbitrary R powers and ε R-negligible. In particular comparing only raw functions at x is insufficient without uniform control of maximizers. [34] 13588–13603 given exactly this perturbation mechanism; audit supplies normalized two-max error. Actual raw window via Prop.7.7, common archimedean/finite frames and scalar invariance remain conditional. Good cuts closed under meets/joins from supermodularity if upper degree bound uniform: each sum of two subdegrees has moderate lower bound, forces both new subdegrees moderate. No independent verification of arithmetic window is claimed.

## 6. Formal bar identities and excess intersection (proved in ordinary abelian setting; application conditional)

In abelian category with additive nonnegative length, for subobjects D⊂A∩B⊂X the diagonal map X/D→X/A⊕X/B has kernel (A∩B)/D and cokernel X/(A+B), via difference of representatives. Hence L(kernel)−L(coker)=L(X/D)−L(X/A)−L(X/B), with zero difference whenever proposed total divisor mass equals sum of component masses. If the RHS is negligible and coker negligible then kernel negligible with explicit upper bound L(kernel)≤L(coker)+|mass discrepancy|. If all killed exactly in strict length quotient, the map becomes iso. Binary statement telescopes for a finite list with summed defect bound; internal moderate prefixes require a uniform bound at least one power stronger than list size. This is the categorical part of pp.463–464, not proof of the disjoint-support arithmetic hypothesis.

For a common reduction functor taking subobjects to images in bar, let U,W be generic cuts with saturations iU,iW and i(U+W) (induced join, can be larger than categorical sum). Suppose iU∩iW=i(U∩W) (kernel rule), reduction of each good cut has length m r(cut) where m=mass. Then in bar, with bars denoting image, let J=overline{i(U+W)}. Length additivity and modularity of r give
L(barU∩barW)−m r(U∩W) = L(J)−L(barU+barW) = L(J/(barU+barW)).
This quotient is an image of i(U+W)/(iU+iW), because reduction and quotient maps are epis onto images. The latter is rank-zero torsion and has length d(i(U+W))+d(i(U∩W))−d(iU)−d(iW), by exact modulo sum and intersection. Thus 0≤excess≤degree supermodularity defect, with equality of first two expressions only at required precision; if individual reduction length errors ≤ε, four-term rearrangement adds ≤4ε to upper bound. Nonnegativity of actual excess measured relative to reduction of intersection is exact; relative to expected m r(U∩W) has at most its ε error. This establishes algebraic core of p.463–464. If disjoint supports identified bars, sum defects controlled by same whole quotient rather than separate degree errors per bar. Ordinary primitive integer lattice example: U generated by primitive (a,b), W by primitive (c,d) with determinant Δ≠0; saturated generic join Z², intersection 0. Each mod-n image has order n. By Smith normal form of two-column matrix (first invariant 1 by primitivity), image sum size n²/gcd(|Δ|,n), hence intersection size gcd(|Δ|,n). Log-order excess ≤log |Δ|, often positive: e.g. (1,0),(1,2), n=2 gives coincident mod-2 lines. Thus cannot replace the inequality by equality with generic intersection. Similarly ordinary CRT disjointness for coprime n,m, image of Z/nm→Z/n⊕Z/m has size nm/gcd(n,m). No claim that finite-prime or archimedean bars in generalized category follow from these finite examples.

The remaining arithmetic claim is precisely that V(D')/(A1+A2) has negligible length for disjoint divisor supports (including infinite places); manuscript uses 2/3-power window comparison on diagonal, then place approximation with scalar targets summing to one. It is not an ordinary CRT corollary for archimedean places; verify that perturbations cancel at R and that the finite/archimedean lift is legal with uniform bounds. Transport independence/composition also requires these lifts and compatibility with frame changes. Leave these as the next bounded proof obligation, before the upper second-difference estimate (7.8).

## 7. Exact reproducible checks

Python 3 ordinary models: 2,602 presentation maps of F2² satisfying b(im a)⊂im c; check kernel and cokernel cardinal identities. 1,179 filtered maps (324 rank-zero presentations), all positivity and slope inequalities. 22,080 primitive lattice reduction cases, 5,808 with positive log excess, and 900 CRT pairs. Total 26,761 parameter cases; exact integer comparisons, no floating error, no Lean run, no security targets.

```python
from itertools import product
from math import gcd
V=frozenset(range(4)); Z=frozenset({0})
subs=[Z,V]+[frozenset({0,i}) for i in (1,2,3)]
maps=[(0,a,b,a^b) for a,b in product(range(4),repeat=2)]
def dim(U):return len(U).bit_length()-1
def im(a,U=V):return frozenset(a[x] for x in U)
def ker(a):return frozenset(x for x in V if a[x]==0)
def jo(U,W):return frozenset(x^y for x in U for y in W)
# Presented functors on ordinary vector spaces, evaluate at the ground field.
squares=0
for a,c,b in product(maps,repeat=3):
    I,J=im(a),im(c)
    if not im(b,I)<=J:continue
    K={(x,y) for x,y in product(V,repeat=2) if b[x]==c[y]}
    L={(x,y) for x,y in K if x in I}
    pre={x for x in V if b[x] in J}
    assert len(K)*len(I)==len(L)*len(pre)
    assert len(K)//len(L)==len(pre)//len(I)
    cok=len(V)//len(jo(J,im(b)))
    assert (len(V)//len(I))*cok==(len(V)//len(J))*(len(K)//len(L))
    squares+=1
# Increasing filtrations F0<=F1<=V, weights 0,1,2; degree = -weighted rank.
flags=[(U,W,V) for U,W in product(subs,repeat=2) if U<=W]
def degree(F):
    return -(2*dim(F[2])-dim(F[1])-dim(F[0]))
def induced(F,U):return tuple(X&U for X in F)
cases=torsion=0
for F,G,a in product(flags,flags,maps):
    if not all(im(a,X)<=Y for X,Y in zip(F,G)):continue
    I,K=im(a),ker(a)
    deg=degree(G)-degree(F)+degree(induced(F,K))
    rk=2-dim(I)
    # coker induced by target filtration, dimensions of images modulo I
    dq=-(2*rk-(dim(G[1])-dim(G[1]&I))-(dim(G[0])-dim(G[0]&I)))
    assert deg>=dq>=-2*rk
    assert deg+3*rk>=rk
    if rk==0:torsion+=1
    cases+=1
# Primitive rank-one integer sublattices; compare reductions modulo n.
vec=[(x,y) for x,y in product(range(-3,4),repeat=2) if gcd(x,y)==1]
red=0; positive=0
for (a,b),(c,d) in product(vec,repeat=2):
    det=abs(a*d-b*c)
    if not det:continue
    for n in range(2,25):
        U={(t*a%n,t*b%n) for t in range(n)}
        W={(t*c%n,t*d%n) for t in range(n)}
        assert len(U)==len(W)==n
        excess=len(U&W)
        assert excess==gcd(det,n) and det%excess==0
        red+=1;positive+=excess>1
# Disjoint bars for rank one via CRT: modular pair map surjective iff coprime.
crt=0
for n,m in product(range(1,31),repeat=2):
    image={(x%n,x%m) for x in range(n*m)}
    assert len(image)==n*m//gcd(n,m)
    assert (len(image)==n*m)==(gcd(n,m)==1)
    crt+=1
print("presentation maps",squares,"filtered maps",cases,"rank-zero presentations",torsion)
print("reduction checks",red,"nontrivial excess",positive,"CRT",crt)
print("total",squares+cases+red+crt)
```

## 8. Disposition

Ordinary Freyd construction, rank/degree extension, conditional Serre length and exact family mechanism reconstructed; explicit uniformity rate and exact disjoint-bar/excess bounds proved. No new decisive contradiction found. The dependency on [34] legal kernels and arithmetic degree inequalities remains conditional. Next §7.5.7 pp.463–464: 2/3-prime disjoint support diagonal degree cancellation, scalar approximation at all places and transport of bars; then §7.5.8 pp.464–465 pencil second-difference (7.8), followed by lower interpolation (7.7). Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Historical baseline unchanged.
