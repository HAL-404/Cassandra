# Audit 059 — patch evaluator completion and conditional two-reduction contradiction
2026-12-23 | continuation of 058; paper-level proofs with explicit upstream hypotheses, not Lean verification.

## Sources and scope

Candidate lsernau/abc-lean pinned to 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [PatchEvaluation.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/PatchEvaluation.lean) blob 0ab160d9e5e656763e34dc05776792649b262b93, 68–161, 171–244, 298–398.
- [Patches.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexReduction/Patches.lean) blob 89f49b8a8469fdd779fb78d53e72adbe322fb798, 95–137, 192–286, 519–601.
- [VertexModels/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/VertexModels/Defs.lean) blob 585378fd503f267fc35e4a9dd407a94b85c5fa91, 185–208, 261–278.
- [Code.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Circuit/Code.lean) blob 057544a8becc28078e715c3c7d1344b104299f04, 276–303.
- [Scale.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Growth/Scale.lean) blob a1e3c2b838944ffd6fbad4eca651081d2baf6f80, 42–105, 127–139.
- [NoVertexReduction.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Seed/Diagonalization/NoVertexReduction.lean) blob bdc51157a38ae04966b922d53e8788c9a7610863, 95–177.

Prior audits 049/050/051 already cover canonical table encoding, cut recurrence, local recognition and circuit bounds; 056/057/058 cover local realization, shift, listing and universal evaluator. Do not count these as new results. Here we close their interface, strengthen the mass estimate one additional level, and prove the conditional two-reduction contradiction.

Historical context: G. N. Frederickson, *Fast Algorithms for Shortest Paths in Planar Graphs, with Applications*, SIAM Journal on Computing 16(6), 1004–1022, Dec 1987, DOI https://doi.org/10.1137/0216064 (publisher abstract inspected, graph decomposition context only; not a proof of the candidate labelled vertex-partition lemma). No alteration of pre-Dec-19 baseline. Uploaded BSD manuscript SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; no direct BSD deduction here.

## 1. Port positivity and stock restriction

The source FormsMaps is quantified over *multisets*, not just sets. That matters. Let m be any valid configuration, m' a submultiset with zero flip excess. Add m' to m; excess is additive, so the sum remains a configuration with the same boundary. FormsMaps forces all darts distinct in this new configuration; because all sites have a nonempty dart list, sites cannot repeat. If m' were nonempty, every member it shares with m would repeat, contradiction. Thus m'=0. This reconstructs Defs 271–278, also for the labelled model under the source labelled-FormsMaps implication. It does not require an extra assumption of connectedness of each input table.

For any selected paired family of passing tables, concatenate constituent site multisets. Each table has its port excess equal to own excess, so the combined multiset is a configuration. If one table had no ports, its constituent multiset would be closed and hence empty by the preceding argument. IsPatch.card_pos prohibits this. Therefore all selected valid tables have positive degree. A model may have passing portless tables in the stock, but these never occur in a paired family. In the reverse direction any positive-degree patchModel site passes the table test by definition. The ordinary table-set embedding, pairwise comparability in codeOrder, and equality of full boundary letters prove the bijection (PatchEvaluation 208–227) without changing multiplicities. The no-closed argument is not justified by pairwise cancellation alone: a separate two-dart closed stock element can be added arbitrarily often when FormsMaps is dropped, and the zero-port element is lost in the positive-degree patch model.

New optional tighter stock: original PatchTable permits up to M=massBound g entries, although actual Patch has 4 #vertices≤M (Patches 198). Define instead a ShortList of length ≤floor(M/4), leaving every other table test unchanged. The proof of IsPatchFamily goes through: each actual PatchConfiguration has the same cardinality as its projected vertex set, so fits; sorted decoding and port boundary arguments are identical. Thus grouped-configuration bijection is unchanged (conditional on existing canonical patch theorem). Every candidate table now has at most M letters, not 4M, because each of at most floor(M/4) rows holds at most four. Its raw code size is floor(M/4)*(1+size CodedSite), exactly one quarter of the original when 4 divides M, as here. This is a paper-level alternative stock, not a source edit or claim of a smaller certified IsLocalValue parameter. In the original source all candidate tables, not merely true patches, must satisfy the circuit listing-size bound.

## 2. Sharper growth-scale mass estimate and fixed-model uniformity

Set S_i=σ i, G=2^g with S_47<G≤S_48, M=4(G+1)49^(192g). Audit 049 derived 4M≤S_50; sharpen to S_49 **using the actual dimension axiom** (not only the square-growth surrogate).
Since G≥2, G+1≤2G, 32≤G^5 and 49^(192g)≤64^(192g)=G^1152,
  4M≤32 G^1153≤G^1158≤S_48^1158≤S_49.
Last inequality follows from dim(48)≥2^49≥1158 and Scale 52, 77–79, 95–105. All integers exact, strict lower gain intact. G≤M; source 4M≤S_52 now follows with three levels of slack. This is solely a tighter mass bound; do not replace the source evaluator's hardcoded S_52 in the downstream theorem.

For a=S_52, ρ=S_40, v≤a S_45, use G≤M≤a. Then 8v+Gρ+ρM≤a(8S_45+2ρ)≤10a S_45≤a S_46<aG. Here S_45≥2^46>10, S_46≥S_45² and G>S_47. The theorem's room inequality holds with strict slack, no rounding error. With N=2^k, genus≤Nρ and cap-support #K≤Nv, the source cut bound implies total ports≤Na as proved in 049. For any incoming x, same M, g, fixed Q and cap are used; table validity never depends on x, only the boundary letters do. IsEasy_patchModel uses a fixed truth table for Q rows, so 051's circuit proof is applicable at n rather than k. Conditional on the stated circuit and divisional hypotheses, Listing's evaluator is chosen once before x and evaluates Q(x)+1/4 in R/Z for **every** x. No limit or approximation occurs here; only subsequent vertex reduction is approximate.

## 3. Conditional diagonal contradiction, source NoVertexReduction 116–177

Assume t0≤t1≤t2, t2^4≤S0, S1100≤2^t0, S40 a power of two, both ReducesVertices(S1100,16t0,t1) and ReducesVertices(S1100,16t1,t2). Use the interfaces of 056 and 058 and the fixed-model evaluator above with their full hypotheses. Put k=t2^4, short a=S52, long b=S52*S44. The node count condition S70≤2^k follows from monotonicity and t0≤t2≤k (t2≥1 follows from S1100≥2). Gates n=t1^4≤k and finite leg-index code length r=log2 S40≤k≤S0. Both a,b lie in (S40,S60]: a by strict increase, b≤S52²≤S53. Cross inequalities:
- 4 a S43 < b since S44≥S43² and S43>4.
- b S43 ≤ a S45 since S43≤S44 and S44²≤S45.
Thus the second reduced surface fits the universal evaluator; the first, potentially too large for that evaluator, fits the patch evaluator. Top bound at t1 follows from t0≤t1. These arithmetic deductions do not require evaluating enormous scales.

Crucial quantifier order: apply the conditional local-to-surface result twice at the prescribed b and a to fix (c1,cap1) and (c2,cap2) before choosing the actual local functions; c_i≤t_i. Let input alphabet A be rows of the second surface's type (t2^4 row-index bits, c2 exponent parameter). Its record including node number fits S40 via Evaluator.size_tileRecord_le (S19≤S40). Evaluator size assumptions for both kinds use c1,c2≤t2≤k≤S0, the half-cap bounds from each shrink theorem and the fixed leg-index code.

Choose universal Φ on A^N using cap2, b; Φ(R)=R.valueModOne(cap2,R)+1/4 for every R of second type with site cap a S43. The first shrink gives Q1 of first type with site cap b S43 and **all-input** error ≤1/8 from Φ. Fix Q1 and use patch evaluator to create Ψ(x)=Q1.valueModOne(cap1,x)+1/4 using a-wide words and first type gate width. This is permitted because Q1 is now fixed and its site cap b S43≤a S45. Second shrink gives Q2 of second type with site cap a S43 and all-input error ≤1/8 from Ψ. At R=Q2 (valid input), set x1=Q1.valueModOne(cap1,Q2), x2=Q2.valueModOne(cap2,Q2). Both near inequalities follow:
  ||x1−x2−1/4||≤1/8 and ||x2−x1−1/4||≤1/8.
By the triangle inequality for the quotient metric on R/Z, their sum ≥||−1/2||=1/2, yet the bounds sum to ≤1/4. Contradiction with margin 1/4. This is the source not_reducesVertices_twice conditional on upstream realization/evaluator interfaces, not an unconditional proof of the eventual-reduction negation or the non-tree seed. Uniformity in x, fixed caps, and gate widths differing in the two reductions are essential. Pointwise approximation before Q2 is known cannot substitute for the all-input result. Audit 057 already proved the arithmetic circle obstruction; the new increment is the cross-scale and quantifier composition.

## 4. Exact reproducible tests

Standard Python 3. Connected paths with one external leg and cycles with one external leg, all set partitions including disconnected parts; full data and label record stored under a fixed flip involution. These test positivity and excess, not the canonical clustering rule or genus bound. The closed-stock witness violates FormsMaps by construction. Numerical power tests use artificial small inputs, not actual growth-scale values.

```python
from collections import Counter
from itertools import product
def partitions(n):
    def rec(seq,m):
        if len(seq)==n:
            yield tuple(seq); return
        for j in range(m+2): yield from rec(seq+[j],max(j,m))
    yield from rec([0],0)
def flip(x):
    e,b,d,l=x
    return e,1-b,d,l
def ports(L):
    assert len(L)==len(set(L))
    return set(x for x in L if flip(x) not in L)
def excess(L):
    C=Counter(L)
    return {x:C[x]-C[flip(x)] for x in set(C)|{flip(x) for x in C} if C[x]!=C[flip(x)]}
def graph(n,cycle,mask):
    V=[[] for _ in range(n)]
    ed=[(i,i+1) for i in range(n-1)]+([(n-1,0)] if cycle else [])
    for j,(u,v) in enumerate(ed):
        x=(j,0,(mask>>j)&1,(u,v))
        V[u].append(x); V[v].append(flip(x))
    leg=(-1,0,0,(-1,0))
    V[0].append(leg)
    return V,ed,leg
cases=0; portcount=0
for n in range(1,8):
    for cycle in range(2 if n>=3 else 1):
        for mask in (0,1,5):
            V,ed,leg=graph(n,cycle,mask)
            for p in partitions(n):
                parts=[[x for i,row in enumerate(V) if p[i]==j for x in row] for j in range(max(p)+1)]
                P=[ports(L) for L in parts]
                assert all(P)
                shown=[x for L in P for x in L]
                assert excess(shown)==excess([leg])
                assert len(shown)==1+2*sum(p[u]!=p[v] for u,v in ed)
                cases+=1
                portcount+=len(shown)
# Wrong data or label on endpoint cannot be canceled by physical dart name alone.
x=(0,0,0,(0,1))
d=(0,1,1,(0,1))
l=(0,1,0,(0,2))
assert len(ports([x,d]))==len(ports([x,l]))==2
assert excess([x,d]) and excess([x,l])
# Closed subfamily is a multiplicity witness, not a valid FormsMaps model.
leg=(-1,0,0,(-1,0))
closed=[x,flip(x)]
assert not ports(closed) and excess([leg]+closed)==excess([leg]+closed+closed)==excess([leg])
# Growth-scale inequalities via finite algebraic surrogates, not huge actual scales.
for g in range(1,65):
    G=2**g; M=4*(G+1)*49**(192*g)
    assert G<=M and 4*M<=G**1158
for q in range(2,258):
    # minimal proxy q=S45, S40<=q, S47>=q^4
    assert 8*q+2*q<=q**4 or q==2
    # stronger bound from S45>=S40^(2^5), q>=4 in actual scale
    if q>=3: assert 10*q<=q**4
print(cases,portcount,2,1,64,256)
```

Observed: `6921 71973 2 1 64 256` = 6,921 graph/partition/data cases, 71,973 total ports across them, two mismatched-full-letter witnesses, one closed-stock witness, 64 exact mass bound checks, 256 surrogate iterations (255 nonexceptional room inequalities, q=2 deliberately excluded). No floating-point error. No real targets, crypto operations or paid services.

## 5. Next task and limits

Next: NoVertexReduction.exists_not_reducesVertices (186–216) instantiation of exponential GrowthScale; then the opposing VertexReduction.Main implication and New.Seed.Main interface to non-tree seed. Retain audit 041 geometric approximation/first-minima dependency, all residual upstream local recognizability/formal circuit/realization obligations and unverified analytic interfaces. Lean executable not available, no kernel verification, no decisive global gap established. The conditional diagonal is distinct from verifying the BSD candidate.
