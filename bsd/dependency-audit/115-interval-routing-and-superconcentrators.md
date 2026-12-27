# BSD dependency audit 115 — interval routing and linear superconcentrators

Date: 2026-12-27 (America/Chicago). Continuation of 114, not a new BSD proof. Scope: [AR] lines 5223–5278, fixed SIMD interval routing, with controller requirements 5150–5201 and SIMD definition 2885–2898. [AR] source: OpenAI/math, pinned revision `25d68c071b4859f800ddbe07a3d51f37830104d2`, `preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex`, blob `0a77d073455e0aad605714aed0fc009598b633a6`. Uploaded manuscript SHA-256 unchanged: `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Treat [AR] as the candidate proof track, not a historical result. Earlier audits 019 (sparse compaction) and 026 (labeled-fiber bridge) are separate inputs; no new compaction or spectral theorem claimed here.

## Historical source checks (pre-2026-12-19 baseline; no new proof claims inferred)

- L. G. Valiant, “Graph-theoretic properties in computational complexity,” JCSS 13(3), 278–285 (1976), https://doi.org/10.1016/S0022-0000(76)80041-4. Publisher open-archive abstract and first-page text verify the historical superconcentration context; not a citation for the particular AR control or advice bounds.
- N. Pippenger, “Superconcentrators,” SIAM J. Comput. 6(2), 298–304 (1977), institutional record https://scholarship.claremont.edu/hmc_fac_pub/146/. Record verifies the definition and existence of linear-edge superconcentrators; does not by itself establish linear-time planning from advice for AR's particular graph.
- V. E. Beneš, “Permutation Groups, Complexes, and Rearrangeable Connecting Networks,” Bell Syst. Tech. J. 43, 1619–1640 (1964), https://doi.org/10.1002/j.1538-7305.1964.tb04102.x; and “Optimal Rearrangeable Multistage Connecting Networks,” ibid. 1641–1656, https://doi.org/10.1002/j.1538-7305.1964.tb04103.x. Publisher abstracts verified rearrangeability and symmetric stages; University of Edinburgh exposition https://homepages.inf.ed.ac.uk/rni/comp-arch/Networks/benes.html verifies binary recursive architecture and strict permutation switches. The proof and counts below are independent reconstructions rather than claims that these references supply all AR hypotheses.

## Lemma 1 — nonuniform sparse graph and routing

Let m be a power of two, m >= 2, k=ceil(m/8). For fixed opposite k-sets A,B and a uniform perfect matching, their avoidance probability is binom(m-k,k)/binom(m,k) (zero if impossible), at most (1-k/m)^k <= (7/8)^(m/8). Independently take 96 matchings. Union bound over at most 4^m choices gives failure <= 4^m (7/8)^(96m/8) < 1, since 4^8 7^96 < 8^96 exactly. Consequently a fixed graph of constant degree exists with at least one edge between any such pair. Fix one such list of matchings and the order of all adjacency lists; existence is nonuniform and no efficient construction of the advice is asserted.

For equal-size selected sets, greedy scan of its O(m) edges accepts an edge if both endpoints remain unused. The final matching is maximal. Residual sets have equal size r; if r >= k the graph property contradicts maximality. Thus r < k, in particular r <= floor(m/4), including m=2,4. Use the already reconstructed compaction lemma (019, C=2) on each residual side into m/2 ports: active count <= floor((m/2)/2), with fixed advice. Recursive routing connects their equal-size selected port sets, using reversed output compaction. Reverse is valid as a path relation for fixed controls; the selected paths are disjoint. Separate internal direct-match and residual branches, and use exactly one branch per terminal, so no collision between the two kinds of paths. The base case m=1 is one switch, including the empty selection. The two compactions and one recursive call give S(m) <= S(m/2)+C m and P(m) <= P(m/2)+C' m (word operations); hence S(m) <= S(1)+2Cm and P(m) <= P(1)+2C'm. Degree remains bounded using fixed-size fanout/merge/switch gadgets. Advice lists O(m) adjacency words, O(m log m) bits. All choices deterministic given advice. No requirement to realize an arbitrary *specified* matching.

For non-power-of-two m pad the switch graph to the next power of two (less than twice m); extra endpoints permanently unselected. This addresses whole-bundle counts not themselves powers of two without modifying the required real per-factor allocations.

For fixed controls implement each direct/residual branch using fanout followed by Boolean selection and merges using OR of enabled inputs, all disabled branches zero. Bounded degree permits bounded-size trivalent gadgets, including split at paired terminals. Exactly one active path reaches each selected output. Hence the payload relation is the permutation on selected bits (unit multiplicity), not an unweighted sum over all graph paths. In a tensor formulation internal Boolean wires are uniquely determined for fixed inputs and controls. Any unused internal freedom must be pinned, not summed freely. This is conditional on audit 019's compaction realization and fixed advice, and does not assert a uniform linear-time graph generator.

## Lemma 2 — interval balancing and deterministic routing

Consider m bundles of H lanes, U=U_0 intervals of Q=H/U lanes each. At a split there are mU/2 intervals destined for either half, since each factor receives the same whole number of bundles (AR 5183–5188, and divisibility assumption). Here m is even at non-leaf splits. Rank selected intervals globally in bundle order starting at zero. In a single bundle the selected ranks are consecutive and at most U in number, so they are distinct modulo U. Assign each interval to that residue, completing to a permutation by filling the remaining slots in position order. Among all mU/2 ranks each residue occurs exactly m/2 times. Thus each column contains precisely m/2 selected bundles; apply the same fixed superconcentrator topology in each column to send them to the m/2 child bundles. Do this in each branch, enabling only the selected intervals (the initial fanout does not duplicate live labels). Record the actual input-to-output label mapping rather than imposing a target matching. Induct on the remaining factor-address bits: both children have the required total intervals, every interval remains intact, and no live interval disappears or is duplicated. The paired rail ends travel with identical controls. This proves delivery to the requested factors, with order recoverable by the controller; preservation of signs requires moving end labels and their preassigned signs together, not changing a terminal's type.

Necessity: if m=4, U=4 and seven rather than eight intervals are marked for a child, residue counts are (2,2,2,1), not (2,2,2,2); equal allocations cannot be dropped. Also maximal greedy matching need not be maximum (edges L0-R0, L0-R1, L1-R0 in that order). These are limitations of naive alternatives, not counterexamples to AR.

Binary Beneš realization: for U=2 use one swap. For U>2 take input and output endpoint pairs linked by the prescribed permutation (one edge per interval). Each vertex in this bipartite multigraph has degree two, so each connected component is an even cycle (parallel edges allowed). Alternate edge colors on every cycle. Each input and output pair has one interval of either color; first and last stages send the two colors to separate U/2 recursive permutation subnetworks, each with a bijection. Induct. Depth 2 log2 U - 1; switch count O(U log U), and cycle traversal gives O(U log U) planning operations with canonical initial edges. U=1 is identity. The recursive stages can be arranged on binary addresses by switching one address bit at a time, descending then ascending (one shared middle stage); fixed XOR partner edges suffice.

## Lemma 3 — SIMD realization and sizes

Use H=UQ with both U and Q powers of two and log T=(log h)^4 as in AR. Each switch setting can be emitted at one designated replica in each interval, all other replicas in that control bundle fixed at zero; repeated OR with partner displaced by bit 2^j, for j=0,...,log2 Q-1, copies the bit to the entire interval without crossing it. Local masks depend only on interval address, not selector. A constant number of one-hot bits per bounded-degree gate suffices (constant factors in pin count). For within-bundle permutations, XOR displacements act on the U interval-address bits and preserve the low Q address; for cross-bundle switches the same base graph is replicated for all lanes. All vertices have fixed tables or tables determined by their base descriptor and replica address, as expressly permitted in AR 2885–2898. Mask evaluation requires a bit test, not an H-entry table. Boolean selection, fanout and OR have bounded-degree/trivalent decompositions.

At a split, across all subgroups there are n/H bundles for n positions (pairs change size only by a constant factor). There are O((n/H)U(1+log U)) designated control bits, accounting for both branches, Beneš switch stages and constant-degree cross-bundle graph. A conservative per-split expanded gate bound is O(n(1+log U)(1+log Q)); base gate count O((n/H)(1+log U)(1+log Q)). Over log T splits both bounds gain only a polylog(h) factor. Designated control bits are O((n/Q)(1+log U)log T); this is not a statement that uncompressed pin arrays have that length, since they include zero padding.

Final transpose for each H-factor group and common bundle position: write factor address f and lane l as log2 H bits. At step i, leave (f,l) unchanged if their i-th bits agree; else move to (f XOR 2^i,l XOR 2^i). This swaps exactly that address-bit pair. Each step is a self-inverse permutation and is realized by copying between XOR-translated partner bases and lane indices then choosing via a fixed mask, with O(n) expanded gates and O(n/H) base gates. After log2 H steps the pair is (l,f). Masks are independent of all selectors. Thus total trivalent size n polylog(h), designated controls (n/Q)polylog(h) and base description O((n/H)polylog(h) log n) bits. All resource counts here are for router only.

Planning scans records per interval, not per payload lane: at most O((n/H) U (1+log U) log T) word operations, plus graph construction from advice and fixed transpose description. Addresses use O(log n+log H) bits; n <= V^{1+o(1)} and U <= h^.05 imply basic polynomial bit overhead independent of the exponents K,A (factors involving fixed K in log H=K log h only affect constants). This supports the stated (n/H)h^{O(1)} planning/description under the admissible parameter family and fixed advice; it does not generate the expander advice from scratch. The propagation is exact; no numerical error, probability of runtime failure, or approximation is introduced once good advice is fixed. Probabilistic bound only establishes existence. No claim here on final overall S,D,m budget or signed contraction.

## Reproducible exact finite checks

Python 3 standard library, deterministic RNG seed 115. The finite graph below is complete at sizes <=8 and complete-minus-diagonal at 16. These are bounded test instances, not an asymptotic construction; compaction is represented by exact sorted residual port maps, not a simulated sparse compaction circuit. The test exercises routing/balancing/transpose semantics, not the actual full trivalent tensor or all Beneš controls (the latter have an independent proof above).

```python
from itertools import combinations, permutations, product
from random import Random
from math import comb
rng=Random(115)
def sc(n,a,b):
    assert len(a)==len(b)
    if n==1: return list(zip(a,b)),0
    # finite graph only: complete for n<16, complete minus diagonal for n=16.
    l,r=set(a),set(b); out=[]
    for i in sorted(a):
        for j in sorted(b):
            if i in l and j in r and (n<16 or i!=j):
                out.append((i,j));l.remove(i);r.remove(j);break
    assert len(l)==len(r)<(n+7)//8 and len(l)<=n//4
    la,rb=sorted(l),sorted(r)
    rec,ct=sc(n//2,range(len(l)),range(len(r)))
    return out+[(la[i],rb[j]) for i,j in rec],ct+len(l)
def validate(n,a,b):
    p,ct=sc(n,a,b)
    assert sorted(i for i,j in p)==list(a)
    assert sorted(j for i,j in p)==list(b)
    return ct
tests=res=0
for n in (1,2,4,8):
    for k in range(n+1):
        for a,b in product(combinations(range(n),k),repeat=2):
            res+=validate(n,a,b);tests+=1
for t in range(5000):
    k=rng.randrange(17);a=sorted(rng.sample(range(16),k));b=sorted(rng.sample(range(16),k))
    res+=validate(16,a,b);tests+=1
for i in range(16):
    res+=validate(16,[i],[i]);tests+=1
# balance independent scalar interval selection.
def balance(m,u,selected):
    rank=0; rows=[]
    for i in range(m):
        row=[None]*u;vac=[]
        for j in range(u):
            x=i*u+j
            if x in selected:
                p=rank%u;rank+=1;assert row[p] is None;row[p]=x
            else:vac.append(x)
        it=iter(vac)
        rows.append([next(it) if x is None else x for x in row])
    assert rank==m*u//2
    assert all(sum(row[j] in selected for row in rows)==m//2 for j in range(u))
    assert sorted(x for row in rows for x in row)==list(range(m*u))
    return rows
bt=0
for m,u in product((2,4),(1,2,4)):
    for s in combinations(range(m*u),m*u//2):
        balance(m,u,set(s));bt+=1
# route labels with two independent rail-end tokens.
def route(rows,dest,t):
    if t==1:return rows
    m,u=len(rows),len(rows[0]);children=[]
    for half in (0,1):
        sel={i*u+j for i in range(m) for j in range(u) if dest[rows[i][j][0]]//(t//2)%2==half}
        perm=balance(m,u,sel);out=[[None]*u for _ in range(m//2)]
        for j in range(u):
            a=[i for i in range(m) if perm[i][j] in sel]
            pairs,_=sc(m,a,range(m//2))
            for i,k in pairs:
                x=perm[i][j];out[k][j]=rows[x//u][x%u]
        assert all(x is not None for row in out for x in row)
        children.extend(route(out,dest,t//2))
    return children
rt=0
for t,b,u in product((2,4,8),(1,2),(1,2,4)):
    m=t*b
    for _ in range(100):
        ds=[i for i in range(t) for _ in range(b*u)];rng.shuffle(ds)
        rows=[[(i*u+j, -(i*u+j)-1) for j in range(u)] for i in range(m)]
        out=route(rows,ds,t)
        assert sorted(x for row in out for x in row)==sorted(x for row in rows for x in row)
        assert all(ds[x[0]]==i//b for i,row in enumerate(out) for x in row)
        rt+=1
# transpose each address bit, exact permutation.
tt=0
for H in (1,2,4,8,16,32,64):
    for f,l in product(range(H),repeat=2):
        a,b=f,l
        for i in range(H.bit_length()-1):
            bit=1<<i
            if (a^b)&bit:a^=bit;b^=bit
        assert (a,b)==(l,f);tt+=1
assert 4**8*7**96<8**96
print(tests,res,bt,rt,tt)
```

Observed output: `17964 1170 13024 1800 5461`. Respectively: 17,964 equal-cardinality subset-routing checks (exhaustive for powers 1 through 8 and deterministic sampled 16), 1,170 residual interval traversals, 13,024 exhaustive balancing masks, 1,800 end-to-end labeled paired-interval cases, 5,461 transpose address cases. No external data, floating point, security targets or Lean kernel run.

## Disposition and next obligation

AR interval routing reconstructed with fixed advice, equal per-factor allocations, and audit 019 compaction; explicit SIMD bit translations, independent Beneš proof, and linear recurrence. Padded non-power-of-two bundle counts are a harmless constant-factor completion of the written argument, not evidence of a global gap. The designated-bit count does not by itself prove the outer side computation budget, nor that the compiler's unsigned bound includes all descriptor multiplicities. Next AR 5279–5344: local equality summation over w, exact multiplicity-preserving exterior linear map, audit advice and controller bounds, compressor application and exponent-window truncation (including the unsigned path count and endpoint inequalities). Rational modular-plane existence and AR full structural-width/signed-contraction flat induction remain unresolved; AR seed, SA, ERH, BSD independently unestablished. No decisive global gap.
