# Audit 054 — gluing disc configurations, genus, and exact tensor contraction

Date: 2026-12-23 (America/Chicago). Continuation of [053](053-certified-disc-price-and-size.md). Scope: `VertexModel.formsMaps_glued` and `partitionFunction_glued`, including actual input conditions. Paper reconstruction of finite combinatorics; no Lean kernel check and no claim of BSD/ERH/non-tree seed verification.

## 1. Sources and chronology

Candidate-source pin: public `lsernau/abc-lean` commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`. Read:
- [Gluing.lean 39–302](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Gluing.lean#L39-L302), blob `96fa132debe5d65f7c44597c0d1668ef4e31e08a`.
- [VertexModels/Defs.lean 140–303](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Defs.lean#L140-L303), blob `585378fd503f267fc35e4a9dd407a94b85c5fa91`.
- [Discs.lean 69–125](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/Discs.lean#L69-L125), blob `2d289c3863a8501068226ead5a0685ad0af16f08`; [Substitution.lean 44–77](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/PlaneGraphs/Substitution.lean#L44-L77), blob `16a792629b85fbad7d6ba34f39eef787e273cf44`.
- [SurfaceMap/Defs.lean 124–139](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Defs.lean#L124-L139), blob `cd76afbb819802ef705cab39a37308a538964e00`; [SurfaceMap/Basic.lean 214–265](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Combinatorics/SurfaceMap/Basic.lean#L214-L265), blob `0d8831bf9e0331824519f2613ef6912c68e57d9d`.
- [NodeSurface.lean 136–207](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/NodeSurface.lean#L136-L207), blob `6a7b9b8987b8afe34f98cb0d86a1689b0e2f371e`. In particular the source really does restrict tiles to those satisfying the bit-leg condition before invoking the glued partition identity.
- Uploaded BSD manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf* SHA-256 rechecked `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`; this increment studies an upstream seed dependency, not a final arithmetic theorem.

Historical literature, separate from candidate: J. C. Bridgeman and C. T. Chubb, *Hand-waving and interpretive dance: an introductory course on tensor networks*, J. Phys. A 50 (2017), 223001, [DOI 10.1088/1751-8121/aa6dc3](https://doi.org/10.1088/1751-8121/aa6dc3), [arXiv:1603.03039](https://arxiv.org/abs/1603.03039), introductory tensor contraction (section 1). This establishes shared-index contraction notation/background; it does not establish the source-specific bijection from multisets of sites, the topology predicate or exponent cap. No historical baseline edit.

## 2. Precise gluing map and collision lemma (Gluing 39–148)

Let J be a finite abelian group, rho,w nonnegative integers, q=e+1, and epsilon a bijection of q local legs with rho own bits or rho*w sent bits and rho*w received bits. Let a=(channel c, component l); delta(c) in J. Number is an injection of the disjoint union of wire-component names and private inner-edge names into N. A dart is (edge,orientation b in {0,1}); flip toggles orientation; a letter adds a datum d, unchanged by flip. Every local inner dart of a leg has b=0.

At node j the three inner ends of leg types are:
- own r: (external(j,r),0);
- send a: (wire(j,number(a)),0);
- receive a: (wire(j+delta(c),number(a)),1).
The outside end of any local leg is the flip of its displayed image. A private edge i at j maps to private(j,number(i)) with unchanged orientation. The last two name spaces share the target inner alphabet but are disjoint by number's injection. Flip commutes with the map by construction.

Collision analysis: inner private versus wire cannot coincide (disjoint number ranges); a private versus private collision forces same node, name, orientation. Own legs are identified by summed external tag, node and own index; no inner-edge collision with them. For two wire ends with equal original orientation, the target orientation identifies send vs receive, number identifies component a, and sender tag identifies j by translation cancellation. Epsilon then identifies the local leg. For mixed original orientations a collision may occur, but only between a wire leg inner end and another wire leg outer end. This remains true for delta=0 (self-wires) and parallel wires: the component number and orientation, not distinct neighbours, do the work. Consequently the gluing map of *node-dart pairs* is injective on families of local discs (all leg outer ends absent), even though it is not globally injective. Source lines 78–100, 137–148 follow.

## 3. Recover a disc at each node; bound algebraic genus

A configuration permits multiplicities before the no-repeat theorem. Its full-letter signed excess E(x)=count(x)-count(flip(x)) matches prescribed external letters. Forget data by summing E over data values; then each inner dart has excess zero, and each external inner dart has excess one. Sorting the multiset by node recovers unique local multisets M_j. Importantly one must not assume each M_j is a configuration before proving this fact.

Assume epsilon(0) is an own bit and the local shape stock satisfies FormsDiscs: every nonempty multiset of lists with paired private darts and leg-0 excess <=1 is an IsDisc (all legs in order, no repeated darts, algebraic genus 0). By the collision lemma, the count of either orientation of each local private dart and of leg 0 is precisely the global count at its image: no outer-wire exception is possible for those darts. Thus local private excess is zero and local leg-0 excess is exactly one. This implies nonemptiness. FormsDiscs applies at each node without any information about other local leg counts. It supplies exactly one inner end of every leg, no outer leg ends, and all used private darts paired with no repetitions. Each local family is connected by the FormsDiscs condition: a nonempty component missing root would itself be a rootless closed family and hence have to contain the root, contradiction. The collision lemma now shows global darts do not repeat; nonempty local lists imply sites do not repeat. This proves Gluing 155–179, 229–234 and explains the anchoring condition.

Assume the stated algebraic genus bound gamma of the node words with cyclic order epsilon, outer word comprising own-leg inner ends. For every group and flip-to-inverse reading, each local disc's rim conjugacy class is contained in the product of conjugacy classes of its site words. Renaming need only commute with flip; composing any target reading with glue gives a valid local reading. Products of conjugacy-invariant subsets of a group commute as subsets (ab=b(b^-1 a b)), so substituting these inclusions in the node genus inequality preserves the commutator factor of power gamma. Hence the glued word family has GenusLE gamma. To obtain an IsMapOfGenus, use abelian readings: commutators vanish and each dart and flip contribute opposite integers. This yields equality of signed excess with the outer word. Since no global dart repeats and the outer word contains no flip of any one of its entries (all are external inner ends), the boundary is exactly the unmatched darts, each appearing once. This verifies the use of GenusLE.map, bind and isMapOfGenus (Basic 214–265, Substitution 69–77), and both fields of FormsMaps in Gluing 223–239.

This is the source's group-word genus predicate. The topological interpretation is not imported as axiomatic equality with surface genus; SurfaceMap/Defs explicitly does not prove that comparison. Nor is the node genus hypothesis silently proved for arbitrary leg order; the ribbon construction with chosen order was separately audited in 052.

## 4. Exact configuration bijection and weighted identity

Let D be the finite-site model's datum alphabet, R a commutative ring, bit an injection from Bool to D. Fix external bits x. In addition to the anchor and FormsDiscs, assume every site's inner leg datum is in bit's range. Use all of these hypotheses.

Forward: choose u at the nodes whose own bits are x and such that received(j,a)=sent(j+delta(c),a), along with a local configuration K_j at each u_j. Map letters by (glue,id_D). A flip-commuting map preserves signed excess (pushforward of the excess measure); sum over nodes. For each component a on wire, the two external local letters map to flips and equal data; the receiving-node to sender-node translation is a permutation of J. They cancel in the **full-letter** excess. Own bits give exactly the prescribed global boundary. Thus the disjoint tagged union is a glued configuration. No global genus premise is needed for this weighted identity.

Reverse: start with a global configuration. Section 3 recovers local discs and global no-repeat. On every used global inner edge the two darts exist exactly once; if their data differed, their full-letter excess would be nonzero. External inner ends have precisely their prescribed datum. Therefore one datum eta per used global edge is forced (arbitrary unused values don't matter, and bit gives a nonempty D). On each local edge use eta of its image. The disc boundary comprises every local leg, so each local multiset pairs with these leg data (private edges have consistent eta). Every leg datum is in the range of bit since it is shown at a site. Invert bit uniquely; own bits x and receive/send equality follow since the images have the same edge name. This recovers one local configuration at each node and one admissible u. Conversely the tagged union determines the local sets by projection, and the local sets determine their boundary data and thus u, without any independent labelling choices. This proves a bijection (Gluing 187–212, 248–302).

Define Z(u_j) as the finite sum of products of local site weights t(s) over K_j with boundary u_j. Multiply the sums, then expand and apply the bijection; each product is exactly the glued weight because node-tags distinguish sites. For any commutative ring R,

    Z_glued(x) = sum_{u agrees with x and wires} product_{j in J} Z(u_j).

This is an exact formal identity, including negative coefficients, cancellation, and Laurent monomials. No absolute convergence or numerical approximation is involved. Each admissible u is uniquely specified by the sent bits y(j,a); therefore there are exactly 2^(|J| rho w) choices for u at fixed x, and the expression can equivalently be indexed by those bits (as in 052, now with the precise glued-config correspondence). This is not a computational-efficiency claim.

### Two explicit hypothesis counterexamples

(1) Anchor cannot simply be omitted. J trivial, rho=w=1, no private edges, delta=0, legs 0,1,2 = send, receive, own. All data 0. Stock has one good list [0,1,2] and one bad list [0,0,1,1,2] (all inner ends). FormsDiscs holds: any nonempty multiset with leg-0 excess <=1 must consist of exactly one good list, which is a disc. Both sites have bit leg data. After gluing with external datum 0, both singleton sites are configurations since self-wire excess cancels, but bad repeats the two wire darts and cannot be a local configuration. With unit weights global partition=2 and local bit contraction=1. Even with a genus-zero node word (send, receive, own; first two images cancel in any group), FormsMaps fails. This example uses degree 5, allowed by the Gluing theorem (it has no degree cap); not a claim about a stronger degree-restricted hypothesis.

(2) Bit-leg data condition cannot be omitted. J trivial, rho=w=1, delta=0, own leg 0, send 1, receive 2. Single site [0,1,2] with full data (0,2,2) in D={0,1,2}, bit embedding 0,1. FormsDiscs holds and anchor holds. After gluing, wire data 2 cancels and gives global partition=1. Bit-only local contraction=0 because no u matches data 2. Thus disc geometry alone is insufficient.

The actual NodeSurface application avoids (2) by retaining only HasLegDataIn constantString sites (160–179). That preserves local partition: every selected site in an old disc configuration on bit-valued boundary has leg data equal to those prescribed bits (Defs.lean 282–286, no repeated darts), so no discarded site occurs in any such configuration; restriction also preserves FormsDiscs. This check supplies the particular hypothesis rather than assuming all original DiscModel sites have bit leg data.

## 5. Executed exact experiment

Python 3, standard library only, no services. A two-vertex path stock has own bit and private dart at left, private partner and sent/received legs at right, with a cyclic order arising from [own,a][a',send,receive]. Each nonempty private-closed family with leg0 excess <=1 consists of exactly one of each list, hence FormsDiscs. Data include 2,3 internally; weights signed. Exhaustively enumerate global site subsets and independently enumerate admissible sent bits and local subsets for cyclic groups of sizes 1,2,3 and every displacement; compare full maps from site subsets to weights, not just sums. Test the full collision/flip property and both hypothesis counterexamples. The script counts each boundary case only once per n,delta.

```python
from itertools import product, combinations
from collections import Counter
from math import prod
# (kind, node/index, orientation, data); original local letters have index 0
def flip(c):
    k,i,b,d=c
    return k,i,1-b,d
def excess(letters):
    c=Counter(letters)
    return {x:c[x]-c[flip(x)] for x in c.keys()|{flip(x) for x in c} if c[x]!=c[flip(x)]}
def powerset(n):
    for k in range(n+1):
        yield from combinations(range(n),k)
def glue(c,j,n,delta,root_own=True):
    k,i,b,d=c
    if k=="I": return "internal",j,b,d
    role=("own","send","recv")[i] if root_own else ("send","recv","own")[i]
    if role=="own": return "own",j,b,d
    if role=="send": return "wire",j,b,d
    return "wire",(j+delta)%n,1-b,d
def port(i,b): return ("L",i,0,b)
def siteleft(x,d): return (port(0,x),("I",0,0,d))
def siteright(d,s,r): return (("I",0,1,d),port(1,s),port(2,r))
sites=[siteleft(0,2),siteleft(1,3),siteright(2,0,0),siteright(2,1,1),siteright(3,1,0)]
weights=[2,-3,5,-7,11]
local={}
for u in product(range(2),repeat=3):
    local[u]=[K for K in powerset(len(sites))
              if excess(c for s in K for c in sites[s])==excess(port(i,b) for i,b in enumerate(u))]
checks=Counter()
for n in range(1,4):
    for delta in range(n):
        # compare all full-letter dart collisions, including outer endpoints
        pairs=[(j,(k,i,b,0)) for j in range(n) for k,i in [("I",0),("L",0),("L",1),("L",2)] for b in range(2)]
        for p,q in product(pairs,repeat=2):
            jp,cp=p; jq,cq=q
            if glue(cp,jp,n,delta)==glue(cq,jq,n,delta) and p!=q:
                assert cp[0]==cq[0]=="L" and cp[1] in (1,2) and cq[1] in (1,2) and cp[2]!=cq[2]
            assert glue(flip(cp),jp,n,delta)==flip(glue(cp,jp,n,delta))
            checks["dart-pair checks"]+=1
        expected={x:{} for x in product(range(2),repeat=n)}
        targets={tuple(sorted(excess(("own",j,0,b) for j,b in enumerate(x)).items())):x for x in expected}
        for x in expected:
            for sends in product(range(2),repeat=n):
                us=[(x[j],sends[j],sends[(j+delta)%n]) for j in range(n)]
                for ks in product(*(local[u] for u in us)):
                    K=tuple(j*len(sites)+s for j,k in enumerate(ks) for s in k)
                    assert K not in expected[x]
                    expected[x][K]=prod(weights[s%len(sites)] for s in K)
                    checks["local configuration lifts"]+=1
        actual={x:{} for x in expected}
        glued=[tuple(glue(c,j,n,delta) for c in site) for j in range(n) for site in sites]
        for K in powerset(len(glued)):
            e=tuple(sorted(excess(c for s in K for c in glued[s]).items()))
            if e in targets:
                x=targets[e]
                actual[x][K]=prod(weights[s%len(sites)] for s in K)
            checks["global subsets"]+=1
        assert actual==expected
        assert {x:sum(v.values()) for x,v in actual.items()}=={x:sum(v.values()) for x,v in expected.items()}
        checks["boundary cases"]+=len(expected)
# Counterexample 1: root is a wire; good leg list and bad repeated send/receive list
good=tuple(port(i,0) for i in range(3))
bad=(port(0,0),port(0,0),port(1,0),port(1,0),port(2,0))
target=excess([("own",0,0,0)])
def count_global(stock,root_own):
    return sum(excess(glue(c,0,1,0,root_own) for s in K for c in stock[s])==target
               for K in powerset(len(stock)))
def count_local(stock,root_own):
    return sum(excess(c for s in K for c in stock[s])==excess(port(i,b) for i,b in enumerate(u))
               for send in range(2)
               for u in [(0,send,send) if root_own else (send,send,0)]
               for K in powerset(len(stock)))
assert (count_global([good,bad],False),count_local([good,bad],False))==(2,1)
# Counterexample 2: wire can carry non-bit data, although root is own.
nonbit=(port(0,0),port(1,2),port(2,2))
assert (count_global([nonbit],True),count_local([nonbit],True))==(1,0)
checks["counterexamples"]=2
print(dict(checks))
```

Actual output:
```
{'dart-pair checks': 2304, 'local configuration lifts': 20, 'global subsets': 100384, 'boundary cases': 34, 'counterexamples': 2}
```

Exactly 100,384 global subsets (including invalid sets), 20 authentic local lifts; all maps and weighted sums agree in the valid model. Both deliberately weakened cases exhibit strict failure. The finite experiment is not the proof of the genus bound or of arbitrary stocks. Zero rounding error; no Lean/lake executable available.

## 6. Handoff

Gluing topology and exact finite partition interface now reconstructed at paper level under the source's conditions, with independent assumption tests; no gap identified with those hypotheses in place. Next: `NodeSurface.exists_isSurface_of_discModel` 136–214, translation, tile-index cardinality, modular exponent residue lifting (`read_prod_eq`), total size caps and additivity of reading. Audit 041 geometric approximation/first-minima dependency remains open; later diagonalization/analytic interfaces, ERH, non-tree seed and BSD not independently established. No public publication or paid services.
