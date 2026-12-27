# 123 — Fixed physical child slots, flag counts and paired compaction
Date: 2026-12-27 (Central). Independent BSD pure-mathematics track; continuation of 122.

## Source control
Private HAL-404/Cassandra initial HEAD 4f61bd4c5df38f77bf78cebf4ac56e20e26a1b8d; read charter, current log (blob 1b4a258f536403722308fca2c8d97ac603cae59e), audit 122 and audits 019/023/115/120. [AR] candidate *Arithmetic tensor geometry*, December 11, 2026, [pinned source lines 4703–4729](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4703), blob 0a77d073455e0aad605714aed0fc009598b633a6. Also inspected 3825–3833, 4155–4160, 4632–4669, 4693–4702, 4766–4776, 4884. [ET] November 24, 2026 candidate comparator [width.tex 305–348](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L305), blob 9284d3abd9a8e50a835e7fa9d5e5a363fd119dd1, and compaction.tex 9–58, blob d507fd728ba34a7b656f7cc62d6d1e3b2e9f489f. ET packs whole groups and has an additional compaction stage into modules; that stage is not assumed here. Uploaded BSD manuscript rehashed directly, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Historical established baseline (pre-Dec-19 cutoff, separate from dated candidate manuscripts): P. Hall, *On representatives of subsets*, J. London Math. Soc. s1-10 (1935), 26–30, [DOI](https://doi.org/10.1112/jlms/s1-10.37.26), [original scan](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Hall1935.pdf). For a finite family, a system of distinct representatives exists iff each subfamily's union has size at least the subfamily size; not a uniqueness or linear-time theorem. Hoory, Linial and Wigderson, *Expander graphs and their applications*, Bull. AMS 43 (2006), 439–561, [original survey](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf), §§4.6, 10 (small-set expansion and lossless expansion context). Neither reference alone implies the fixed advice linear-word-time compactor with a unique control assignment. Use the conditional implementation of audit 019 (probabilistic existence, deterministic primary greedy/reserve peeling with fixed graph and tie rules); no efficient uniform advice generation asserted. No historical baseline files changed.

## 1. Inputs and fixed slots
Let n=2^g, w=ceil(g^(1+kappa)), Z=2^(tg), g'=floor(tg)-b0, K=2^g', w'=w(g'), q=K/2, U=rm n w, in the large-g regime of AR. Fix 0<t<1 and structural parameters, including b0, independently of numerical precision c. For sufficiently large g, w'/w tends to t^(1+kappa), in [t^(1+kappa)/2,t^p0] when p0<1+kappa, as in AR. This holds uniformly when the minimum g tends to infinity. Inherit the following **premises**, not global conclusions:
- legal fixed original groups/positions/layers/installation rounds (AR 4155–4160), matching incidence at each tile/probe, both endpoints of any link in its original group; scale-zero groups have bounded cardinality;
- bounded structurally allocated link buffers C_buf w, fixed independent of c (audit 122 conditional scatter construction);
- retained records have at most 12U padded scale-t bits globally (AR 4693–4708, from the weighted-length and padding analysis; scale-t length one);
- compaction advice and control as in 019, exact child permutation test, and deterministic bounded local word handling as in 122.

Concatenate uses of each link in the same predetermined order at both ends; split into w' bits; zero-pad the final piece. Equality of ordered concatenations iff equality of corresponding chunks, including the forced final padding. This replaces equalities exactly, error zero. A physical oriented role (a position in its prescribed layer/round/role, not a possible partner pair) needs at most ceil(2 C_buf/t^(1+kappa))+1 subslots. A live link identifies matched roles; chunk index extends the pair label. Reserve per role, including separate source/destination and source directions as needed; do not allocate a distinct slot per possible pair of positions. Thus there exist structural constants A,A0 s.t. all combined candidate slots in a parent total at most A n, each original group at most A0 Z. This inference uses the stipulated fixed matching layout and structural buffers; it does not prove that arbitrary geometry admits such layout.

## 2. Packing and both volume bounds
Take fixed integer B>=max(1,2A0), and P=ceil(B Z). Pack **whole** original groups in a predetermined order by next fit into capacity P. Empty groups can be omitted; every closed bin contains more than P/2 candidate slots because the next item is at most P/2. Thus G<=1+2An/P supergroups. All paired ends stay in one supergroup. For each group reserve J=ceil(P/q) physical children, each connecting to its entire candidate set on both sides. A candidate can be active in at most one batch; inactive copies receive no independent original payload. J is a structural constant because K lies in (Z/2^(b0+1),Z/2^b0], so P/K<=(B+1)2^(b0+1). Choosing b0 after A,A0,B does not affect the fixed group capacities. J K<=2P+K.

Consequently the *physical* child volume in one parent satisfies
    G J K w' <= (1+2An/P)(2P+K)w'
               <= (2(B+1)+1)(1+2A/B) n w.
Here P<= (B+1) Z, K<=Z<=n and w'<=w. This is a structural bound, even independently of b0 once g is sufficiently large; the count of compaction edges/masks may have b0-dependent structural constants. A fixed split of physical candidate addresses into q-size consecutive batches would not suffice: live subsets are arbitrary. Replicate candidate incidences across all J batches instead.

Let L_j count the actual transports in a supergroup. Fill q transports per batch except the last; enable exactly ceil(L_j/q) children. Enabled volume <= 2 L_j w' + K w' per group, including L_j=0 (loose bound). Summing across rm parents:
    V_enabled <= 24U + rm G_max K w'
              <= [24+(1+2A/B)2^(-b0)] U.
Choose b0>=ceil(log2(1+2A/B)) (and any other required earlier structural lower bounds). Then V_enabled<=25U, so public cap 100U leaves slack. No numerical error introduced in these bounds. This bound applies to the genuine retained trace; for cut/false traces enforce the prescribed count and public cap via actual flag ports, not via reported counts.

## 3. Exact paired compaction and uniqueness
Order active pair labels by source physical slot, use consecutive batches of size q, and inherit the destination batch from its paired source. For a batch, deterministic 019 controls yield injective slot maps a(s), b(d) on the two sides separately. Set tag permutation pi by pi[b(d)]=a(s) for each actual pair (s,d); fill vacant destination positions in ascending order with vacant source positions in ascending order. All unused list words zero. Inactive child: both lists zero, identity tags, inactive flag. Zero-valued active payload is still active (activity is label membership). Each side's compacted words are selected by its own deterministic assignment; for the destination side compare its compacted expected words with the tested child outputs rather than inverting an arbitrary many-to-one switch. A masked copy to each candidate batch and fixed deterministic merge/check realizes the same relation. No per-bit guessing of routes is required.

For fixed original endpoint words, exact child permutation equality Y_i=X_pi[i] holds iff each original paired equality holds: occupied positions are mapped to their actual partner, and complement positions are zero. Once metadata is fixed, both compaction assignments, masks, copies, complement order, tags and all corresponding auxiliaries are forced; rejecting assignments have no extension, satisfying ones exactly one. In a tensor contraction the Boolean equality factors therefore add no extra multiplicity/sign/scale. This is a local statement conditional on the exact child relation, not a proof for truncated or approximate children. Without canonical complement order there are (K-L_j_batch)! completions of even the correctly prescribed active entries; zero vacant words do not remove those witnesses. Likewise independent source/destination rank batching is false: with q=2 and pairs (0,2),(1,0),(2,1), the first two sources need destinations {2,0}, not {0,1}. Use pair labels, not independent ordinal ranks.

Compute flags as the nonempty-batch predicate from metadata in the genuine trace. In the trivalent part copy/link actual exposed enable flags to an exact binary count and compare with the prescribed count. Cutting child incidences must leave this comparison on the exposed flag itself, not on an unrelated duplicate. For N flags, balanced addition cost O(N) using variable-width sums (sum j/2^j converges), final O(h)-bit comparator, or conservative O(Nh). In AR use N=O(rm n/K) for physical data children, with K exponential in g and g>=(log h)^2; per parent O((n/K)h+h)=o(R) for R=nw. Thus the count restriction persists for verifying paths even when exact child tests disappear; it certifies count, not validity of the cut computation. The public descriptor cap then bounds enabled volume for those paths.

## 4. Word planning and limits
Per parent the number of candidate visits, including constant J replication, is O(GP+GJK)=O(n) word operations. The advice compactor takes O(K) word operations per side per batch (constant candidate/child ratio); build the inverse arrays, tags, vacancy complement and flags by scans. Addresses and pair labels have O(g) bits, with fixed role identifiers; fixed advice O(n) words per parent. Routing data by bounded-degree switches costs O(nw') gates, plus the local O_c(R polylog g) shift/copy/decoder work of 122. Fixed slot endpoints across all children, including inactive, have structural O(R) width per parent; no extra independent bits for a replicated payload. These counts distinguish the much larger payload processing from O(g)-bit control; no full memory-record sorting proof here. The exact-control assertion still requires AR 4730–4764, including stable-sort uniqueness, padding and delayed-call volume. So the local interface is reconstructed, not the accelerator or the BSD claim.

## 5. Reproducible exact finite checks
Python 3 standard library; no external data, security target, packages, or costs. Complete advice graph only for the tiny equality examples; the sparse advice existence/algorithm is from 019, not tested by this complete-graph toy. These are sanity checks, not an asymptotic proof.
```python
from itertools import product,combinations,permutations
from math import factorial,isqrt
from fractions import Fraction as F
def nextfit(items,P):
    bins=[]
    for x in items:
        if not bins or sum(bins[-1])+x>P:bins.append([])
        bins[-1].append(x)
    return bins
packs=0
for P in (4,6,8,10):
    for length in range(6):
        for a in product(range(1,P//2+1),repeat=length):
            bins=nextfit(a,P)
            assert [x for b in bins for x in b]==list(a)
            assert all(sum(b)<=P for b in bins)
            assert all(2*sum(b)>P for b in bins[:-1])
            assert len(bins)<=1+F(2*sum(a),P)
            packs+=1
# Small finite complete advice graph; two independent deterministic injections.
def inject(ids,K,shift):
    used=set();ans={}
    for i in sorted(ids):
        j=next((i+shift+d)%K for d in range(K) if (i+shift+d)%K not in used)
        used.add(j);ans[i]=j
    return ans
def plan(pairs,P,K):
    q=K//2; J=(P+q-1)//q
    pairs=sorted(pairs); out=[]
    for j in range(J):
        block=pairs[j*q:(j+1)*q]
        a=inject([s for s,d in block],K,1)
        b=inject([d for s,d in block],K,2)
        tags={b[d]:a[s] for s,d in block}
        unused_src=sorted(set(range(K))-set(a.values()))
        unused_dst=sorted(set(range(K))-set(b.values()))
        tags.update(zip(unused_dst,unused_src))
        tag=tuple(tags[i] for i in range(K))
        assert sorted(tag)==list(range(K))
        if not block:assert tag==tuple(range(K))
        out.append((block,a,b,tag))
    return out
P=4;K=4;paircases=rows=accepted=tagcompletions=bad_order=0
for k in range(P+1):
    for S in combinations(range(P),k):
        for D in combinations(range(P),k):
            for dp in permutations(D):
                pairs=tuple(zip(S,dp));paircases+=1
                blocks=plan(pairs,P,K)
                assert sum(bool(b[0]) for b in blocks)==(k+K//2-1)//(K//2)
                if any(i//(K//2)!=sorted(D).index(d)//(K//2) for i,d in enumerate(dp)):bad_order+=1
                for block,a,b,t in blocks:
                    q=len(block);comp=0
                    for test in permutations(range(K)):
                        if all(test[b[d]]==a[s] for s,d in block):comp+=1
                    assert comp==factorial(K-q)
                    tagcompletions+=comp
                for x in product(range(2),repeat=k):
                    for y in product(range(2),repeat=k):
                        src=dict(zip(S,x));dst=dict(zip(D,y))
                        ok=True
                        for block,a,b,t in blocks:
                            xx=[0]*K;yy=[0]*K
                            for s,d in block:xx[a[s]]=src[s];yy[b[d]]=dst[d]
                            ok&=all(yy[i]==xx[t[i]] for i in range(K))
                        want=all(src[s]==dst[d] for s,d in pairs)
                        assert ok==want
                        rows+=1;accepted+=ok
# Flag counts reject corrupted trace summaries even when calls have no test.
flagcases=0
for J in range(1,9):
    for flags in product(range(2),repeat=J):
        for claimed in range(J+1):
            live=sum(flags)
            assert (live==claimed)==(flags.count(1)==claimed)
            flagcases+=1
# Exact structural packing bound for t=1/4, kappa=1/2, synthetic A,B.
def width(g):
    z=isqrt(g**3);return z+(z*z!=g**3)
bounds=0
for g,A,B in product(range(32,100,4),(1,3,7,11),(2,4,6)):
    n=2**g; Z=2**(g//4); w=width(g)
    P=B*Z
    for b0 in (2,3,4):
        gp=g//4-b0;K=2**gp;wp=width(gp)
        G=1+2*A*n//P
        J=(2*P+K-1)//K
        assert J*K<=2*P+K
        assert G*J*K*wp<=F((2*B+1)*(B+2*A),B)*n*w
        if F(1+F(2*A,B),2**b0)<=1:assert G*K*wp<=n*w
        bounds+=1
print("next-fit lists",packs,"partial matchings",paircases,"signed-free equality rows",rows,"accepted",accepted,"tag completions",tagcompletions,"independent-batch mismatches",bad_order,"flag checks",flagcases,"capacity bounds",bounds)
```
Observed: 5,698 next-fit lists; 209 partial matchings; 13,505 equality rows (1,473 accepted); 3,264 compatible tag permutations enumerated in aggregate across batches; 84 matchings for which independent ordinal batch ranks disagree; 4,096 flag comparisons; 612 exact capacity checks. All assertions passed. No Lean kernel run or complete compiler implementation.

## 6. Next obligation
AR 4730–4764: reconstruct stable sorting via the actual delayed permutation-test calls, record sizes and lifted sort network; check unique witnesses, precise rounding, physical/enabled volume and parameter dependence, then reconnect to 4766–4776 all-cut count. No conjecture used as established premise. Full accelerator/compressor, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global mathematical gap proved in this increment.
