# 044 — Plane substitution, whole-graph grouping, and certificate interface

Date: 2026-12-22 (America/Chicago). Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-22.md (9abbec87ea8d5e784b1cda08170ca7b298336bb5), audit 043 (87888eb96e34260d8fb4f74be0dd59b2bcec8d61) first. Uploaded BSD rank-equality manuscript hash unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (SHA-256). New bounded finite-mathematics increment; no BSD proof.

## Citation and dependency ledger

Candidate source revision lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16; files and immutable blobs:
- [PlaneGraphs/Substitution.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/Substitution.lean), 16a792629b85fbad7d6ba34f39eef787e273cf44, lines 71–131, 144–282.
- [PlaneGraphs/Discs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/Discs.lean), 2d289c3863a8501068226ead5a0685ad0af16f08, lines 48–111.
- [Uncrossing/PlanarContraction.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/PlanarContraction.lean), 5eedac542214805e567b0d9f5734ecf911aea102, lines 106–157, 179–233.
- [VertexReduction/DegreeReduction.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/DegreeReduction.lean), a592d10f70ad33e27b5933fb441e27310fd2c118, lines 77–206.
- [VertexModels/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Defs.lean), 585378fd503f267fc35e4a9dd407a94b85c5fa91, lines 189–266, 296–301.
- [SurfaceMap/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Defs.lean), cd76afbb819802ef705cab39a37308a538964e00, lines 87–139.
- [SurfaceMap/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Basic.lean), 0d8831bf9e0331824519f2613ef6912c68e57d9d, lines 214–284.
- [PlaneGraphs/PlanarityCertificate.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/PlanarityCertificate.lean), 945143de8dab22efdf7218fa7fc73631979e35b8, lines 55–165.
- [SurfaceMap/Run.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Run.lean), 8022c07c96f615acae6e12629dba95ff3cd143b1, lines 46–75, 121–151.
- [SurfaceMap/Tour.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Tour.lean), 3064722390501624ec6d4a6d13fc6dc7d1aef322, lines 44–74, 272–309, 324–432 and beyond.
- [VertexReduction/PatchReplacement.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/PatchReplacement.lean), f04d998efc0171bd87bfc79406a6c75c6cd70f5f, lines 46–115.

Historical literature check (separate from new claims): Feuilloley, Fraigniaud, Montealegre, Rapaport, Rémila, Todinca, *Compact Distributed Certification of Planar Graphs*, PODC 2020, [DOI 10.1145/3382734.3404505](https://doi.org/10.1145/3382734.3404505), [arXiv:2005.05863](https://arxiv.org/abs/2005.05863), abstract and published author page; Esperet and Lévêque, *Local certification of graphs on surfaces*, Theor. Comput. Sci. 909 (2022), 68–75, [DOI 10.1016/j.tcs.2022.01.023](https://doi.org/10.1016/j.tcs.2022.01.023), [arXiv:2102.04133](https://arxiv.org/abs/2102.04133), abstract. These establish existence of logarithmic-size local certificates in their graph setting. They do NOT provide uniqueness on used edge names, soundness over arbitrary multiset families with no vertex identifiers, or the candidate's algebraic genus relation. No use of generic existence to discharge this specialized lemma. Historical baseline files untouched.

## 1. Source algebraic genus; bridge for the grid

The source explicitly defines GenusLE in SurfaceMap/Defs:124–139 by universal group-word inequalities, and states no comparison with ordinary topological genus is proved there. Thus the geometrical intuition of 042 alone is insufficient. Work directly at genus zero. For each assignment of group elements to darts with inverse values on partners, let W(L) be the ordered product for a dart list L; C(g) its conjugacy class. Products of conjugacy classes are normal subsets. They commute as sets: st=(sts^{-1})s lies in TS if s in S, t in T, because T is normal; reverse inclusion similarly. Hence unordered products of these subsets are well defined. GenusLE zero means C(W(out)) is contained in the product of classes for all vertex lists. Since the product is normal, it suffices to check membership of W(out).

For one vertex whose ordered list is the boundary this holds trivially. Suppose the old boundary word is x w y and we attach a new vertex replacing a nonempty consecutive block w by m. New vertex word is w^{-1} m, using the reversed list of glued darts with inverse values, followed by the new darts in order. Then

    x m y = (x w y) [y^{-1}(w^{-1}m)y].

The bracketed factor is in C(w^{-1}m), so the new boundary lies in precisely the required product of conjugacy classes by the previous plane-graph hypothesis. All assignments on the new graph induce odd assignments on the old via the dart renaming (which respects partner flips). The new interior edge indices are fresh; the j old boundary darts in the block become one dart each of j new interior edges, the new vertex provides their inverse darts, and all external legs are distinct and ordered. Every old dart occurs once, so the new dart multiset has the required occurrences. The new vertex is connected to the old graph because j>=1, and has degree j+j'<=4; all old degrees unchanged. This gives a direct proof of the mathematical model of PlanarContraction:106–157. The equality of contractions follows by summing over the j new internal values and old internal values independently, and reading the new table with those j values reversed back (203–233). Thus the sequential local grid construction of 042 is compatible not merely with topological drawings but with this source's group-word definition and finite plane-graph axioms. No comparison theorem with topological genus needed.

## 2. Full-copy lemma and substitution

Let the old shape lists M(c) satisfy FormsDiscs (Discs:69–111): for every nonempty multiset of indices with equal inner partner counts and root-leg excess <=1, the family is an algebraic disc, i.e. genus zero with all legs in order and no repeated darts. This is a hypothesis about arbitrary multisets, not just distinct input sites. Every M(c) is nonempty: otherwise a one-element family with empty list has balanced inner counts and root excess zero, but cannot contain the root leg required of a disc.

For each c choose a finite nonempty connected plane graph G_c with one boundary leg for each ordered element of M(c). Its inner edge names after substitution are distinct pairs (c,a), disjoint from all old names. An individual new dart occurs exactly at its unique local vertex in G_c (even for loops), so in a multiset of substituted vertices its count equals the multiplicity of that vertex. If new partners pair up, the multiplicities of their two vertices agree. Connectivity propagates equality across every G_c, so the multiset must consist of k_c whole copies of G_c for some natural k_c. This proves Substitution:198–226, including multiplicities, no appeal to topology. Connectivity is necessary: take a disconnected graph with one component holding all boundary legs and a second closed isolated vertex with a loop, then the component with boundary alone can have balanced new partners but is not a whole graph. This is a counterexample to dropping a premise, not to the candidate theorem.

For whole copies the old dart multiplicities are exactly those of the multiset of original shapes with multiplicities k_c; new labels never collide with old. Thus inner balancing of the substituted family and its root excess <=1 imply the original shapes close, and this family is nonempty by the nonemptiness of the replacement graph. FormsDiscs forces the original family to be a disc, so all old darts occur once or not at all, and each k_c<=1 because each old shape is nonempty. New darts also occur at most once, by pair namespaces and k_c<=1. This proves Substitution:232–256.

For its genus relation, fix an arbitrary odd assignment on substituted darts in any group. The old shape's word under restriction is its boundary word, and the replacement graph's genus-zero property places its conjugacy class inside the product of the classes of its new vertex words. Substitute each of these normal-subset containments into the old family's genus-zero word inequality, using monotonicity of subset products and normal-subset commutativity. The containment is exactly the new family's genus-zero condition (Substitution:71–77, 258–265). The boundary multiplicities are the old ones; no duplicate darts and the ordered boundary list are preserved, proving IsDisc in the algebraic source model. This discharges FormsDiscs.substitute at mathematical level including the abstract genus assumption. If E_old is the finite set of old darts and each G_c has <=s vertices, there are at most |E_old| selected shapes, one distinct old dart per shape. Thus there are at most s|E_old| substituted vertices as at 271–282. This supplies the structural bound used for certificate sizes in 043; it does not by itself generate a canonical certificate.

## 3. Exact partition-function substitution, with no hidden multiplicity

In a configuration, the letters (dart, datum) pair with matching datum on the partner and the prescribed leg letters remain. Projection gives balanced underlying darts. Under the just-proved FormsDiscs property, no dart occurs twice; hence both used darts of any inner edge show exactly one common value, and every required external leg has its prescribed datum. Every local vertex has a dart (replacement graphs connected, nonempty, with nonempty boundary), so a shape cannot appear in multiple competing data variants with the same dart. A global assignment on unused alphabet names could have multiple extensions; count only actual site sets, not such extensions.

Allow a finite list of graph choices indexed by c=(h,nu) where h is the old shape and nu selects one summand. A closed substituted configuration contains whole graphs by section 2. The old shapes of the chosen graphs close; no h can repeat because old shapes are nonempty and their darts do not repeat. The local letters of each graph determine exactly one internal-edge assignment and exactly one boundary tuple, since its defined Edge set contains only edges that occur (PlaneGraph.dartsOf_eq). This partitions the configuration uniquely into a choice of one graph and its internal data for each old site. Conversely choose an old configuration, one summand graph for each site, and arbitrary values of its internal edges consistent with the specified boundary data: the union of their substituted sites is a configuration, since opposite new darts pair on their chosen values and old ones pair by the original configuration. Every chosen graph is represented once, so the two constructions are inverse. An empty summand set for a coarse site contributes no fine configuration, giving zero; the empty product convention works, though in the source at least one leg makes every closed configuration nonempty.

For a commutative coefficient ring and local table weights T, taking weighted products and summing over that bijection equals the old configuration sum of products of (sum over summand graphs, sum over internal values of the products of vertex weights). This follows by finite distributivity and the section bijection of 043; no positivity needed. It proves the mathematical content of DegreeReduction:132–206, independent of the particular Lean proof's grouping tactic. In particular a sign or dyadic weight is preserved exactly, not only modulo one. It closes the structural substitution/genus and degree-reduction partition-function portion of 043 in the model, under the source FormsDiscs and PlaneGraph hypotheses. The patch clustering itself and evaluator constructors are not proved by this result.

## 4. Planarity certificate: local progress and explicit residual dependency

The candidate's local certificate stores two natural pairs (face,age), one per dart of an inner edge, with time=face+age. The fixed leg states and definition of run are in Tour:44–74 and Run:46–75. A jump step has strictly increasing time by hypothesis. For a closing dart d, let partner state be (f,a), with partner time t=f+a. Then closing state is (t+1,0); current run state is (t+1,n), and after the step is (f,a+n+2). It advances time by exactly one. These two cases are mutually exclusive because in the closing case time(d)=time(partner)+1, not smaller. For a specified current state, dart and certificate, if any step exists the output is unique; a close fixes n from the current state, and a jump fixes the output as the partner state. Induction gives deterministic runs and strictly increased time along nonempty lists. Moreover own and partner recorded times of each read dart are at most that step's final time, hence at most the full run end. This reconstructs Run:121–136. For a valid nonroot entry d, the run on the other list letters starts at the partner state and ends at p; entry state is p+(0,2). So time(d)>time(a) and time(d)>time(a.flip) for every *other occurrence* a, and time(d)>time(d.flip). Its positive age means it is not a closing dart. Thus there cannot be two entry occurrences; a repeated entry dart in the rest would violate its strict maximum. This strengthens the local property behind Run:142–151 and helps rule out ambiguous local entry decompositions. It does not prove global unique certificates.

Conditional on PlanarityCertificate:139–142, all used certificates are determined on both darts of every occurring edge up to equivalent assignments on unused edges, and each nonnegative component is <= number of darts + number of legs. Hence if that upper bound is <N_c, there are at most N_c^4 possible two-dart labels per edge, and every unlabelled configuration has one unique *labelled site family*: unused edge labels never enter the family. Under PlanarityCertificate:115–133 (soundness even for arbitrary multiset families), replacing inner edge names by these labels keeps the candidate disc property. The original weights stay unchanged under the former bijection, which is enough for PatchReplacement:65–115. Merely knowing that at least one certificate exists would NOT justify the partition-function equality: if an original weight 1 configuration had two valid distinct label families it would contribute 2 instead of 1. Generic distributed certification literature neither guarantees this uniqueness nor the exact soundness hypothesis.

Residual obligation is now specific: independently audit Tour:272–309 (certified run implies algebraic disc and no repeated darts), Tour:324ff especially IsMapOfGenus.hasUniqueCertificate at 432ff, and their imported SurfaceMap/Contraction free-group lemmas. Roots and nonroot entry local checks alone are insufficient; no inference of global uniqueness from deterministic runs for already-fixed certificates. These obligations carry forward explicitly.

## 5. Exact bounded checks

Executed the following deterministic arithmetic and tiny finite graph examples. No external packages, no actual cryptographic targets. The multiplicity example has two alternative path replacements for the first coarse vertex and one for the second. The group example tests the insertion identity in the noncommutative symmetric group on three elements; the noncommuting transpositions also demonstrate why a purely abelian boundary-word check would miss a commutator.

```python
from itertools import product, permutations
from collections import Counter
# Coarse path L0 -- A -- a -- B -- L1.
# A has two alternative path replacements, B one.
lists=[
 [('L0',0),('u0',0)], [('u0',1),('a',0)],
 [('L0',0),('u1',0)], [('u1',1),('a',0)],
 [('a',1),('v',0)], [('v',1),('L1',0)]
]
inner=['u0','u1','v','a']
closed=0
for m in product(range(3),repeat=6):
    C=Counter()
    for mult,L in zip(m,lists):
        for d in L:C[d]+=mult
    if not any(m) or C['L0',0]-C['L0',1]>1:continue
    if any(C[e,0]!=C[e,1] for e in inner):continue
    assert m[0]==m[1] and m[2]==m[3] and m[4]==m[5]
    assert m[0]+m[2]==m[4]==1
    assert max(C.values())==1
    closed+=1
# Partition sums, all finite local weights are signed integers.
def weight(v,bits,mode):
    return (v+2*bits[0]-bits[1]+mode)%5-2
checks=0
for x,y in product((0,1),repeat=2):
    for mode in range(5):
        lhs=0
        for a,u,v,choice in product((0,1),repeat=4):
            j=2*choice
            lhs+=weight(j,(x,u),mode)*weight(j+1,(u,a),mode)*weight(4,(a,v),mode)*weight(5,(v,y),mode)
        rhs=sum(sum(weight(j,(x,u),mode)*weight(j+1,(u,a),mode)
                    for j in (0,2) for u in (0,1))*
                sum(weight(4,(a,v),mode)*weight(5,(v,y),mode) for v in (0,1))
                for a in (0,1))
        assert lhs==rhs
        checks+=1
# Noncommutative insertion identity in S3.
S=list(permutations(range(3)))
def mul(a,b):return tuple(a[b[i]] for i in range(3))
def inv(a):return tuple(a.index(i) for i in range(3))
def word(*xs):
    z=(0,1,2)
    for a in xs:z=mul(z,a)
    return z
groups=0
for x,w,y,m in product(S,repeat=4):
    assert word(x,m,y)==word(x,w,y,inv(y),inv(w),m,y)
    groups+=1
a=(1,0,2); b=(0,2,1)
assert word(a,b,inv(a),inv(b))!=(0,1,2)
print(closed,checks,groups)
```

Output: 2 20 1296. Two closed multiset configurations among all 3^6 multiplicity tuples (both satisfy whole-copy and no-repeat checks); 20 signed-weight partition identities; 1296 exact noncommutative group identities. All assertions passed. These are illustrative finite examples, not verification of all possible certificates or all graphs.

## 6. Status and next task

The algebraic group-word realization of the grid and structural plane substitution, full graph grouping and exact weighted partition function are independently reconstructed under their documented finite hypotheses. The candidate's global unique planarity certificate is still a pending dependency; proceed with the Tour/Contraction lemmas or alternative rigorous proof of their exact properties, then noncrossing tree/evaluator and subsequent convexity/spreading/rank limits. The geometric approximation/first-minima dependency in 041 is also still pending. No independent Lean/lake executable; no kernel validation, seed existence, ERH or BSD rank conclusion. No decisive global gap found. No edits to the historical baseline, public repositories, or spending limits.
