# 042 — Graph exchange, pairwise gluing, planar counts, and a sharper conditional truncation bound

Date: 2026-12-22 (America/Chicago). Continued after audit 041. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-22.md (3b44f48e65ec67e9ca7dfbe83f59d175f6993b91), and 041 (df0612b3c7e7b0e6a169382eedbf8c150cee60be) first. Uploaded BSD rank-equality manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. No full proof claimed.

## Sources and status

New-claim candidate source pin: lsernau/abc-lean revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16. All paths below relative to src/New/Seed:
- [Uncrossing/Network.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/Network.lean), blob 16b29ab878a2a1a8212347542572e3a092819028, lines 43–125, 263–329, 338–365.
- [Uncrossing/Grid.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Uncrossing/Grid.lean), blob 17f84383985f56b826daacd4291c2c5657ff8e29, lines 34–51, 58–181.
- [VertexReduction/PatchNetwork.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/PatchNetwork.lean), blob b6d9cc7bb45a7f5c57cd54826c5f59e025d90a9e, lines 34–111, 117–187.
- [VertexReduction/PatchReplacement.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/PatchReplacement.lean), blob f04d998efc0171bd87bfc79406a6c75c6cd70f5f, lines 337–384.
- [VertexReduction/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Defs.lean), blob fd15d89ea6a834035d1ddd290141ca0ea0b043e1, lines 80–130.
- [VertexReduction/Truncation.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Truncation.lean), blob 90a0c3f3856df7178f6a85f64ef300357f574069, lines 30–90.

Historical source check, separate from candidate: Schindler and Jermyn, *Algorithms for tensor network contraction ordering*, Mach. Learn.: Sci. Technol. 1 (2020), 035001, published 2020-07-02, [DOI 10.1088/2632-2153/ab94c5](https://doi.org/10.1088/2632-2153/ab94c5), section 2 eqs. (1)–(2) verifies ordinary finite tensor contraction and commutation of finite sums. Only that mathematical identity is relevant here, not contraction algorithms or optimization. It is not evidence for the candidate's special planarity, counting or analytic theorem. All proofs below are at finite mathematical model level, not independent Lean execution. Historical files unchanged.

## 1. Exchange lemma by direct finite contraction

Let V, V' be finite sets, c:V'→V injective, E0 be a multiset of chords on V', and E be the remaining chords on V; treat individual occurrences as distinct. Loop degree counts once as in Network:54. Let T be the number of choices of binary labels on the union satisfying local tests. Split a label assignment into z on E and y on E0. A local test at v depends on x_v and its incident bits only. At each v, degree d_v of E is <=w, so its local incident label tuple admits an injection into an alphabet S with 2^w elements: there are exactly 2^d_v possibilities. Denote the coded tuple s_v(z). The input of each inside party i can now be regarded as (x_{c(i)}, s_{c(i)}(z)); the original local predicate descends to this tuple and incident y-bits because coding is injective on tuples. For unused code values define the predicate false. At outside vertices no E0 chord is incident by injectivity and placement; their product of old test indicators is O(x,z) in {0,1}. Let U be the E0 network with these inside tests. Define, for any integer table Y on (X×S)^{V'},

    Phi(Y)(x) = sum_{z in {0,1}^E} O(x,z) Y((x_{c(i)},s_{c(i)}(z))_i).

By exchanging finite sums, T=Phi(U). Phi is integer-linear (not just positive linear on counts) since the outer indicator and substituted input do not depend on Y. For any E1 on V' and network Y on E1, use the same outside tests and its inside tests on the coded residual tuples; summing over its labels and z yields Phi(Y) exactly. No additional multiplicity arises from parallel edges, loops or isolated vertices. This proves the mathematical content of Network:314–329, independently of the tensor-spectrum route. The map preserves integer-table congruences for the common modulus by integer-linearity; that is precisely the obligation used at PatchLemma:391–394 of 041. It is not a bound on the magnitude of the aggregate analytic error.

## 2. Pairwise gluing and planar grid count

For chord labels let local views be exact injective codes of incident tuples. If a proposed family of views has a common witness on each ordered pair of vertices (including self-pairs), the self-pairs ensure every view is realized individually. Choose such a witness for each vertex. Each chord has at least one endpoint; assign its bit from a chosen endpoint's witness. For its other endpoint the pair witness proves equality of the bit, because codes determine incident tuples. Hence the assigned global labels reproduce every local view; uniqueness follows since every chord has an endpoint. This establishes CodesBits.injective and CodesBits.isCheckedOnPairs (Network:76–92) for all finite multigraphs. Loops and parallel occurrences work without alteration. In general an injective map to views alone does not imply pairwise gluing: the even-parity triples (000,011,101,110) induce all possible binary value pairs, so 111 satisfies all pair projections but is not a state. Thus one must use the edge-incidence structure, not a generic pairwise replacement.

Reconstruct Grid:77–181 geometrically at the plane-graph level. For m>=1 ordered variable strands, start with a one-leg vertex testing the first variable's diagonal predicate. Insert each new variable at the left by starting at the last existing strand, meeting each existing strand once as it passes to the left. At the start use a degree-three vertex with incoming one and outgoing two legs, retaining the old value and testing the new one; at the crossings use degree four, passing the two values through in swapped order. The 0/1 table requires the incoming values to equal the corresponding outgoing values and tests the pair relation in both orders plus the new diagonal relation. For every fixed outgoing list satisfying the tests, the old list is uniquely specified. Thus summing all internal labels creates neither a multiplicity nor spurious evaluations. By induction the final count is exactly the indicator of all ordered pair predicates, with at most 1+sum_{j=1}^{m-1}j <=m^2 vertices. This is a planar diagram of local vertices, not two intersecting edges without a vertex. The case m=1 has the needed self-predicate. If m=q+P, q>=1, the first q variables are external data, P hidden values carry one view each. End every hidden leg in a degree-one vertex accepting every label, so the contraction sums over those values. The integer count is then exactly the number of admissible hidden view tuples by the gluing bijection above. Every vertex has degree <=4; total <=m^2+P<=(m+1)^2<=(2P+1)^2 for q<=P. A hidden alphabet D of size >=2^n suffices when each party has degree <=n, by the same code bound. This proves the mathematical grid constructor for the small-network setting of Network:349–365, including the explicit vertex budget. Formal equivalence with the source's particular Lean definition of plane graphs still requires checking the imported PlanarContraction library/kernel.

## 3. Patch configuration bridge

In PatchNetwork:39–79 the underlying construction can be justified directly: for each finite variable domain of size <=2^l encode its value by an injective binary tuple of length l. On the nonempty list of readers use a cycle (one loop for a sole reader, two parallel edges for two readers); use l parallel labels for each cycle edge. At each reader require that the incoming and outgoing tuples agree and are valid codewords. For one reader the loop serves as a single occurrence checked for validity. Then all reader views correspond to exactly one domain value, with no extra assignments. For l=0 the unique empty tuple is accepted iff the domain is nonempty; a zero-sized domain causes the instance to count zero. A reader meets at most 2l distinct incident chords per variable. A party reading at most two variables therefore has degree <=4 floor(n/4)<=n. Assign a party for each external datum and for each ordered variable pair (including self-pairs); if there are more parties, their pair tests may repeat. Since q>=1 an owner exists and the variable set is nonempty, so this padding works. This proves the count and budget in PatchNetwork:87–111.

For patch sites themselves, pairwise edge agreement including within a single site plus satisfaction of prescribed values at the designated owner of each port gives a global assignment: for each observed edge use the datum from any one of its letters; all its other letters agree. Unobserved edges can be assigned any fixed element of nonempty D. Conversely a global assignment yields all pair and port tests. This is equality of existence conditions, not a count of all global assignments on unobserved edges. The counted configurations are site families, so there is no spurious multiplicity. If nonemptiness of D is omitted, an unobserved edge could prevent that extension. Under fixed labelled patch vertices, the remaining count correspondence requires the source's injection from labelled sites over a fixed vertex to original sites (PatchNetwork:157–163) and its section/multiset identity (178–184); the source was inspected but those label and grouping definitions are not independently discharged here. With both premises and its owner/mass bounds, q<=B, |vertices|<=B, the preceding reader count gives P=B+B^2 and degree n, just as 152–187. This narrows the remaining structural assumptions without claiming a full patch constructor.

## 4. Sharper normalized truncation estimate (conditional on DiscModel axioms)

Term count alone does not show analytic smallness, since the coefficients may be large and signs may cancel. PatchReplacement:341–384 uses the stronger denominator/credit relation; leave its digit construction and weight-reading identities on the pending ledger. Independently strengthen the *later* truncation estimate with the precise premises of Defs:80–130 and Truncation:45–90.

Let t>=2, n=t^4>=16, I<V with I,V natural integers. In a family of configurations containing k sites counted with multiplicity across copies, denote the first two summed exponents by Q,H (integers, H need not be nonnegative). Every site has cost condition Q_s+H_s>=2n, implying Q+H>=2nk. If a term is dropped by imposing the additional Q cap nV while all other caps hold, H<=nV<Q. Thus Q>nV and Q>nk (the latter since Q+H<2Q). As Q is integer,

    Q >= max(nk,nV)+1 >= (nk+3nV)/4+1 >= floor(n/4)k+12V+1.

The real magnitude of a term's dropped coefficient is 2^(-Q); its norm in R/Z is no larger. Other terms have difference zero. Hence for every family the difference is at most delta^k 2^(-12V-1), delta=2^(-floor(n/4)), independently of the other caps and external data. This is a uniform bound, not a relative error. There are at most N=2^floor(n/4) sites in a copy (Defs:100); configurations are subsets, so summing delta^|K| over them is at most (1+1/N)^N<=e<4 by the binomial identity and log(1+x)<=x for x>=0. Families factor by copies. Using the triangle inequality on R/Z and additivity of the stated reading operations, sum the bounds:

    error <= 4^I * 2^(-12V-1) <= 2^(-10V-3) <= 2^(-V-1).

This is stronger than the claimed local truncation bound, and applies even if H is negative. It requires the site cost and site cardinality axioms and the monomial reading rule; it cannot be deduced merely from 2^(100n) terms. For illustration, a single coefficient of 1/2 has norm 1/2 mod one regardless of a term count of one; uniform decay needs a denominator/credit constraint. This local sharpened estimate has no asserted global impact until patch replacement really produces a valid new DiscModel satisfying these axioms. No numerical analytic limit or BSD rank relation has been inferred.

## 5. Exact bounded tests

Executed the following small finite graph counting and exponent checks (no external dependencies or security targets).

```python
from itertools import product
graphs=[(1,()),(1,((0,0),)),(3,((0,1),(1,2))), (3,((0,1),(0,1),(1,1))), (4,((0,1),(1,2),(2,0),(2,2)))]
glue=counts=0
for p,edges in graphs:
    inc=[tuple(i for i,e in enumerate(edges) if v in e) for v in range(p)]
    # Distinct parallel occurrences; loops appear once.
    worlds=list(product((0,1),repeat=len(edges)))
    views=lambda z: tuple(tuple(z[i] for i in I) for I in inc)
    real={views(z) for z in worlds}
    assert len(real)==len(worlds)
    pair={(v,w):{(s[v],s[w]) for s in real} for v in range(p) for w in range(p)}
    # A non-code sentinel is included; self-pairs must reject it.
    domains=[list(product((0,1),repeat=len(I)))+[(-1,)] for I in inc]
    compatible=[]
    for s in product(*domains):
        ok=all((s[v],s[w]) in pair[v,w] for v in range(p) for w in range(p))
        assert ok==(s in real)
        if ok: compatible.append(s)
        glue+=1
    # Local tests for all binary inputs, three simple fixed rules.
    for x in product((0,1),repeat=p):
        for mode in range(3):
            def passes(v,view):
                return ((sum(view)+x[v]+v)%(mode+2))!=0
            direct=sum(all(passes(v,views(z)[v]) for v in range(p)) for z in worlds)
            factored=sum(all(passes(v,s[v]) for v in range(p)) for s in compatible)
            assert direct==factored
            counts+=1
# Exact exponent inequality for dropped terms, including negative credit.
budgets=0
for t in range(2,8):
    n=t**4
    for V in range(1,10):
        for k in range(0,21):
            Q=max(n*k,n*V)+1
            assert Q>=n//4*k+12*V+1
            for I in range(V):
                assert 12*V+1-2*I >= 10*V+3
                budgets+=1
print(glue,counts,budgets)
```

Output: 590 108 5670. The first number counts proposed local view families, the second counts finite input/rule combinations, and the third counts exponent parameter combinations. All assertions passed. The tests include empty chord sets, loops, parallel edges, isolated vertices and invalid view sentinels. No graph solver or computational approximation of unknown candidate quantities was undertaken.

## 6. Next obligation

Audit the remaining labelled-site/grouping and plane-graph realization definitions, the signed dyadic digit and patch-weight bookkeeping in PatchReplacement:341–384, and the evaluator constructors; specifically prove that the rewritten model satisfies the cost/cardinality constraints needed for the normalized truncation estimate. Keep geometric approximation/first-minima from 041 as unverified and noncrossing tree construction pending. Then squared-distance/polar convexity, spreading/rank and analytic bridge. Lean and lake not available in this environment; no independent kernel execution, no non-tree seed, ERH or BSD certification. No decisive global gap identified; no need for professor decision, no changes to historical baseline, no public edits or paid services.
