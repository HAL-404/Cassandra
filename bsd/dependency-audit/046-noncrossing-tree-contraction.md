# 046 — Noncrossing tree contraction and a sharper vertex bound (2026-12-22)

Continuation of 045. Charter, latest log and audit read first. The uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q* was re-extracted; SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, p. 1 Theorem 1.1 claims rank equality over Q, not refined coefficient formula. The present finite combinatorial work concerns the separately tracked candidate dependency, not direct verification of that manuscript's rank theorem.

## Exact sources

Public pinned candidate revision [6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths under src/New/Seed/Uncrossing:
- NonCrossing.lean, blob 6df43cd53a639e22cc3b86288b61a6ac3a3868c5, lines 42–54 (merge), 56–80 (cut), 82–125 (narrow cut factorization), 133–205 (noncrossing and ear), 209–266 (main contraction theorem).
- Network.lean, blob 16b29ab878a2a1a8212347542572e3a092819028, lines 43–103 (edge occurrences, degree, codes), 109–141 (Boolean network and indicator).
- PlanarContraction.lean, blob 5eedac542214805e567b0d9f5734ecf911aea102, lines 60–87 (signature and requirements), 97–157 (adding vertex), 168–205 (scalar and base/step).
- PatchLemma.lean, blob 9d36181f52121ea0fa8a613a853bb879f1481ff3, lines 426–437 (application to noncrossing branch).

Historical corroboration, separately dated: I. L. Markov and Y. Shi, *Simulating Quantum Computation by Contracting Tensor Networks*, SIAM J. Comput. 38 (2008), DOI [10.1137/050644756](https://doi.org/10.1137/050644756), open [arXiv:quant-ph/0511069v7](https://arxiv.org/pdf/quant-ph/0511069), pp. 9–10, Props. 3.6 and 4.2: intermediate tensor rank governs contraction cost, and graph contraction complexity relates to line-graph treewidth. These are contextual, not the candidate's exact ordered-leg/vertex bound (in particular their complexity may include loops). That exact bound is proved below rather than imported. Bernhart and Kainen, *The book thickness of a graph*, JCT B 27 (1979), 320–331, DOI [10.1016/0095-8956(79)90021-2](https://doi.org/10.1016/0095-8956(79)90021-2), supplies terminology; no need to invoke an outerplanar characterization theorem.

## 1. Ordered multigraph and ear

Let P>=1 be the number of parties, ordered 0,...,P-1. Edge occurrences are distinguished even for parallel edges and loops, with one Boolean bit per occurrence. A cut c(S) counts occurrences with exactly one endpoint in S; loops contribute zero. Suppose every singleton cut <=w and no edges have strictly interlaced endpoints. Noncrossing does not forbid touching endpoints. For an arbitrary monotone map of the ordered parties, any two crossing image edges would lift to edges whose four original endpoints are in strictly increasing order (strict image inequality implies strict original inequality). Thus merging adjacent parties preserves noncrossing. For any map of endpoints, the cut of S after merging equals the cut of its preimage, occurrence by occurrence.

If P>=3, take a shortest edge [a,b] with b-a>=2, permitting the artificial edge [0,P-1] as a candidate so the choice is nonempty. Its existence does not alter the graph. Put v=a+1. For any neighbor x of v, if x<a or x>b it crosses [a,b]; when the latter is artificial neither inequality is possible. Therefore a<=x<=b. If x>a+2, edge [v,x] would be strictly shorter while still spanning at least two positions, a contradiction. The middle v hence has neighbors only among a,v,a+2, allowing loops. For c=a+2, every edge contributes equally to
  c({a,v}) + c({v,c}) = c({a}) + c({c}).
To avoid notation ambiguity here the function c(S) is the cut count, and the single letter c is the right neighbor. Check cases: loops zero, middle-to-neighbor edges contribute one on each side, edge between outer neighbors contributes two, an exterior edge at one outer neighbor contributes one; all other edges zero. No middle-to-exterior edge exists. Hence at least one adjacent pair cut <=w; merge that pair, leaving all other singleton cuts unchanged. Integer-valued equality, no approximation.

The hypotheses matter: on ordered vertices 0,1,2,3 with edges (0,2),(1,3), all singleton cuts equal 1 and every adjacent-pair cut equals 2. Thus omitting noncrossing would invalidate the merger lemma. The width bound must exclude loops (their number can grow when merging).

## 2. Exact network factorization at a narrow cut

Let D be a finite nonempty alphabet, |D|>=2^w. Network T(x) counts assignments of edge bits accepted by each party's predicate on its input and incident bits only. On merging adjacent parties use the input list [a,b], [a], or [] as appropriate, and conjoin old tests after reading the appropriate list position (missing inputs are none). Edge bits retain their labels. A new party sees all bits of its constituent old parties; no bit is lost when a former connecting edge becomes a loop. Consequently the same assignments pass.

Given a merged vertex v with c({v})=h<=w, partition its incident edge occurrences into external cut set C of size h and local loop set L. Other edges have neither endpoint v. Choose injection i:{0,1}^C -> D. This exists by the explicit cardinal bound. Define N(A,s) as the number of loop-bit assignments at v that pass its test on input list A with external bits i^{-1}(s); zero if s is outside the image. This is well-defined because no other bits affect that test. Define U on the same graph, preserving all other vertex tests, but replace the test at v by: its input list equals [i(z|C)] and every bit on L is zero. Pinning the loop bits is essential; merely ignoring them would multiply U by 2^|L|. All other tests are independent of L.

For a fixed assignment z on edges outside L satisfying the other tests, the original count has exactly N(x_v,i(z|C)) possible completions. In the new network U there is exactly one loop completion and one state s=i(z|C) that passes. Summing finite assignments in either order proves
  T(x)=sum_{s in D} N(x_v,s) U(x[v:=[s]]).
This holds for every list input, including empty and unused-state cases. There are no signs or divisions in this step; outer scalar multiplication can later introduce arbitrary signed integer weights. The requirement |D|>=2^w is not redundant for general width-w factorization: an identity matrix indexed by 2^w bit strings, obtained by testing equality along w independent cut wires, has rational rank 2^w and cannot factor through fewer than 2^w states. This is a rank obstruction to that single-cut factorization, not a counterexample to the stated theorem.

## 3. Contraction induction (source theorem)

Suppose the first q parties carry one datum apiece, 1<=q<=P, all others none. Claim: T restricted to these q inputs equals the signature of an algebraic plane tree with q ordered boundary legs, at most q vertices of degree <=4, and integer-valued tables. More precisely assignment of arbitrary integer entries is allowed at this point, not a bounded digit alphabet.

Induct on P. If P<=2, q<=2, so a single vertex with q ordered legs and no inner edges represents the function exactly (table entries are its finite counts). Otherwise section 1 merges adjacent j,j+1 to produce P-1 parties with the same cut bound and noncrossing. If j+1>=q, at most one datum is read by merged party. The usual first-q-input convention is unchanged, since q<=P-1 in this case. Applying the induction hypothesis yields the same q-leg signature, adding no vertex.

If j+1<q both read data. Their merged list of two data can be factored through one state by section 2. All other parties still read one datum or none; now there are q-1 leading data (the state occupies position j). Apply induction to U; its signature tree has <=q-1 vertices. Attach one further vertex to the state leg, turning it into one internal edge and replacing it by the two original ordered legs. The new table on cyclic order (internal state, first datum, second datum) is N([first,second],state). Summing over that internal edge gives the displayed factorization, so the resulting signature equals original T. The new vertex has degree three; previous degree counts do not change. A tree stays a tree because the new vertex has exactly one internal edge to the previous tree. Number of vertices <=q. Algebraic genus zero also follows without topological appeals: old rim word X d Y, new rim X a b Y; new vertex word d^{-1}ab, so insertion of that word after d produces new rim and gives the conjugacy-class inclusion proved in 045. Exact dart counts, connectivity and ordered boundary persist. This proves the mathematical content of NonCrossing:215–266 using only the source network axioms.

## 4. New stronger bound permitted by unrestricted tables

The proof actually admits stopping at q<=4 regardless of P, since a single vertex of degree q can store the entire finite function on its q data. Thus a sharper theorem under exactly the same hypotheses, with arbitrary integer table entries, is at most max(1,q-3) vertices. Proof: for q<=4 take one vertex directly. For q>4, P>=q>4 so ear merger always exists. Induct on P: if no two data merge, q unchanged; otherwise q decreases by one and one vertex is added, yielding 1+max(1,(q-1)-3)=q-3. The output is still a tree, and no vertex exceeds degree four. This is an independently proved refinement, not a claim that the pinned formal source itself states it. The base table may involve very many hidden bits and be expensive to materialize; no efficiency or entry-size bound claimed. This refinement does not automatically sharpen a proof requiring restricted table entries or a prescribed table list.

PatchLemma:426–437 uses only the weaker <=q bound, after applying the full-degree bound n to the loop-excluding cuts. Its scalar multiple remains a tree by scaling one table. The subsequent signed digit expansion is a separate exact finite identity from earlier audits; no error term is introduced by contraction. This discharges the noncrossing-tree constructor dependency under its documented hypotheses, not the entire patch proof or evaluator.

## 5. Exact independent bounded tests

The following deterministic Python test exhausts loop-free noncrossing graphs with multiplicities 0..2 on 3 and 4 parties, and simple graphs on 5 parties; then checks both the source termination and the improved termination across separate small Boolean network examples (including loops, parallel edges, disconnected networks, q<P, q=1 and unused states). Test recursion evaluates the mathematical factorized tree rather than building a formal Lean graph. No external packages, security targets or numerical rounding.

```python
from itertools import product, combinations
def cut(E,S):
    return sum((a in S)!=(b in S) for a,b in E)
def noncross(E):
    return not any(a<c<b<d or c<a<d<b for a,b in E for c,d in E)
def merge(E,j):
    f=lambda v:v-(v>j)
    return [(f(a),f(b)) for a,b in E]
def pick(E,P,w):
    return next(j for j in range(P-1) if cut(E,{j,j+1})<=w)
graphs=0
for P in range(3,6):
    pairs=list(combinations(range(P),2))
    # Exhaust multiplicities 0..2 for P <= 4, and simple graphs for P=5.
    for mult in product(range(3 if P<=4 else 2),repeat=len(pairs)):
        E=[e for e,k in zip(pairs,mult) for _ in range(k)]
        if not noncross(E):continue
        w=max(cut(E,{v}) for v in range(P))
        j=pick(E,P,w)
        F=merge(E,j)
        assert noncross(F) and all(cut(F,{v})<=w for v in range(P-1))
        graphs+=1
E=[(0,2),(1,3)]
assert not noncross(E) and max(cut(E,{v}) for v in range(4))==1
assert all(cut(E,{j,j+1})==2 for j in range(3))
def count(E,tests,x):
    return sum(all(t(a,z) for t,a in zip(tests,x))
               for z in product((0,1),repeat=len(E)))
def build(E,tests,q,D,w,cap=2):
    P=len(tests)
    if P<=2 or q<=cap:
        return lambda x:count(E,tests,list(x)+[None]*(P-q)),1,0
    j=pick(E,P,w); F=merge(E,j)
    # Every merged test sees precisely its old incident edges.
    M=tests[:j]+[lambda a,z:tests[j](a[0] if a else None,z)
                and tests[j+1](a[1] if len(a)>1 else None,z)]+tests[j+2:]
    # Nonmerged tests also receive a list of zero or one inputs.
    M=[t if i==j else (lambda a,z,t=t:t(a[0] if a else None,z))
       for i,t in enumerate(M)]
    def singleton(t):return lambda a,z:t([] if a is None else [a],z)
    if q<=j+1:
        return build(F,[singleton(t) for t in M],q,D,w,cap)
    C=[i for i,(a,b) in enumerate(F) if (a==j)!=(b==j)]
    L=[i for i,e in enumerate(F) if e==(j,j)]
    assert len(C)<=w and 2**len(C)<=D
    def code(z):return sum(z[i]<<k for k,i in enumerate(C))
    def N(a,b,s):
        if s>=2**len(C):return 0
        z=[0]*len(F)
        for k,i in enumerate(C):z[i]=(s>>k)&1
        total=0
        for bits in product((0,1),repeat=len(L)):
            for i,b0 in zip(L,bits):z[i]=b0
            total+=M[j]([a,b],z)
        return total
    U=[singleton(t) for t in M]
    U[j]=lambda s,z:s==code(z) and all(z[i]==0 for i in L)
    g,n,h=build(F,U,q-1,D,w,cap)
    return (lambda x:sum(N(x[j],x[j+1],s)*
              g(x[:j]+(s,)+x[j+2:]) for s in range(D))),n+1,h+1
cases=[
 (3,[(0,1),(1,2)],3),
 (4,[(0,1),(1,2),(2,3),(0,3)],3),
 (4,[(0,0),(0,1),(0,1),(2,3),(3,3)],4),
 (5,[(0,1),(1,2),(2,3),(3,4)],2),
 (4,[(0,0),(1,1),(2,2),(3,3)],4),
 (4,[(0,1),(2,3)],1),
 (4,[(0,1),(1,2),(0,2)],4),
 (5,[(0,1),(2,3),(4,4)],5),
 (6,[(0,1),(2,3),(4,5),(5,5)],6)]
checks=0; stats=[]
for P,E,q in cases:
    w=max(cut(E,{v}) for v in range(P))
    D=2**w+1 # test unused state as well
    def local(v):
        I=[i for i,e in enumerate(E) if v in e]
        return lambda a,z:(sum((i+1)*z[i] for i in I)+
                           (0 if a is None else a+1)+v)%3!=1
    tests=[local(v) for v in range(P)]
    g,n,h=build(E,tests,q,D,w,0)
    G,N,H=build(E,tests,q,D,w,4)
    assert n<=q and N<=max(1,q-3)
    for x in product(range(D),repeat=q):
        assert g(x)==G(x)==count(E,tests,list(x)+[None]*(P-q)),(P,E,q,x)
        checks+=1
    stats.append((P,q,D,n,N,D**q))
print("graphs",graphs,"entries",checks)
print(stats)
```

Output:
```
graphs 784 entries 2516
[(3, 3, 5, 2, 1, 125), (4, 3, 5, 3, 1, 125), (4, 4, 5, 3, 1, 625), (5, 2, 5, 2, 1, 25), (4, 4, 2, 3, 1, 16), (4, 1, 3, 1, 1, 3), (4, 4, 5, 3, 1, 625), (5, 5, 3, 4, 2, 243), (6, 6, 3, 5, 3, 729)]
```
Each tuple: (P,q,|D|,source-construction vertices,sharper-construction vertices,entry checks). All assertions passed; 2,516 input entries each compared with both factorizations and brute force, 784 merger tests and one explicit omitted-hypothesis example. This test is not a universal theorem and does not certify the whole source.

## 6. Next obligation

Audit evaluator constructors (Diagonalization/Listing.lean, Evaluator.lean, PatchEvaluation.lean, NoVertexReduction.lean); in particular, fixed evaluator size bounds and exact modulo-one interface of the two evaluators. Retain geometric approximation/first-minima pending dependency from 041. No Lean/lake executable available. No independent proof of non-tree seed existence, ERH, BSD rank equality or decisive global contradiction. Historical baseline unchanged.
