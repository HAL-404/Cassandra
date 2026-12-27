# 120 — Cut-incidence path ledger and terminal tagged calls
Date: 2026-12-27. Continuation of 119 and 023–024; independent BSD pure mathematics, not the intelligence briefing.

## Source control and scope
Read charter, current research log through 119, and audits 119, 023 and 024. [AR] *Arithmetic tensor geometry*, dated 2026-12-11, pinned [source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4989), blob 0a77d073455e0aad605714aed0fc009598b633a6. Checked lines 2616–2635 (unit signed tables and canonical extensions), 3825–3833 (compaction), 3867–3903 (tag and stage definitions), 4632–4663 (structural links, buffers), 4703–4729, 4755–4776 (physical child, control and cut-path bounds), 4807–4898 (width recurrence and splicing), 4989–5041 (target). Uploaded BSD PDF directly rehashed and first-page rank-only claim reread; SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 unchanged. Historical baseline files unchanged; the dated AR dependency is a candidate, not accepted historical fact.

Historical dependency checked separately: K. E. Batcher, *Sorting networks and their applications*, AFIPS 32 (1968), 307–314, [author-hosted original](https://www.cs.kent.edu/~batcher/sort.pdf), pp. 309–310, iterative bitonic merge and network size; DOI [10.1145/1468075.1468121](https://doi.org/10.1145/1468075.1468121). For independent proof of the comparison network see audit 117. This run checks the terminal tensor relation and size rather than repeating that sorter proof.

## 1. Cut-and-glue counting lemma (proved)
A finite signed binary tensor network has entries 0, 1, -1 at ordinary vertices. Replace every selected call by an unrestricted relation on its incidences (all entries one), without expanding its internal witnesses. Cut selected equalities/identity wires by allowing the two endpoint variables independently. Count full nonzero assignments of all remaining local gates, including exterior pins, *before* scalar descriptor weights. Distinguish variables after cutting even when they have the same original label. Restoring a wire/equality restricts this set: the assignments of the restored network inject into the cut assignments by copying the shared label onto each former endpoint. Restoring a 0/1 call restricts it as well. Thus gluing cannot increase the count. A signed internal factor can reduce the signed sum through cancellation but never increases the absolute contribution above this count. This argument includes loops and repeated port occurrences; do not replace a cut call by its signed sum or by a fresh internal network.

If each of several disconnected pieces has at most 2^b full paths, their disjoint union has at most the product of these bounds; gluing preserves the upper bound. In particular, if all gate assignments of a new piece are uniquely determined or rejected by a tuple of at most B freely guessed bits (both ends of cut ports included), its factor is <=2^B. Count all potentially false trace bits if cutting calls removes the checks forcing their uniqueness. A free bit with no deterministic constraint doubles the count even if the actual contracted value is zero, e.g. one variable with unary sign (-1)^x. Therefore a bound on a signed entry, a gate-count asymptotic with precision-dependent coefficient, or uniqueness *before* cutting calls is not a sufficient substitute.

Serial identity splicing: on each original rail put a finite chain of binary equalities on either side of its two original pins, with the new pair events ordered axially. For fixed external bits x,y each equality fixes the bit on its side to x or y respectively; the original pair is not identified. There is exactly one extension, preserving every original signed path. If the new catalyst pairs are cut instead, at most two binary incidence labels per catalyst pair, plus constant-many connecting ends, are added. Even with two cells selecting the same rail, the intervening equality segments add at most constant-many incidences per new event, not a copy of the entire rail list in each cell. Counterexample to a single-label shortcut: with no catalyst and original pair table A(x,y)=1[x != y], prematurely identifying x=y would destroy both nonzero entries. This makes explicit the difference between the actual splicing in AR 4900–4930 and a global equality imposing all rail ends equal.

## 2. Stage ledger and order of quantifiers (conditional application)
Write W_i=2^(13i) ceil(D h^(2κ)), R_i=2^g_i w(g_i), U_i=r_i m_i R_i∈[W_i,2W_i]. For a fixed descriptor cut all parents to be substituted, newly inserted catalysts, and all other outstanding calls, at every height. Start with the speed-stage including open pins: its entire incidence count (including full tag pin list, per 3893) is O(D h^κ polylog h)=o(W_0). We can bound it by W_0 for sufficiently large h. The following charges must be structural, meaning independent of numerical precision c:
- Compaction: bounded degrees depend only on the fixed physical-slot ratio C, at most O(m_i) switch positions per cell, O(R_i) incidences per routed full record bundle suffices even if every switch port is independently guessed. More sharply each call-slot tag/word endpoint count is n(2w+g)+1 <=4R_i for positive g,w(g)>=g, with the extra flag. There are O(m_i) slots per cell; zero/identity padding and flags add no superlinear independent choices. Thus O(U_i) cut bits (AR 4862–4895). Planning/check trace bits are at most O_c(r_i m_i h^p) for a fixed p, from the claimed word-step and verification bounds, and o(U_i) uniformly for g_i >= (log h)^2 since h^p/2^((log h)^2) tends to zero. Count every planning bit even with checks cut.
- Catalyst splicing: N_c <= K_N R_i per parent from AR 4632–4637, independent of c by the claimed bounded reserve per column and fixed step count. There are r_i m_i N_c <= K_N U_i pairs. Charge the constant-many endpoints per pair from Section 1, including original rail attachment points (already counted if present). No factor q, number of cells, or polylog gate factor multiplies this charge. Delayed calls carried forward were already charged at manufacture.
- Retained routing hardware, with all calls cut: AR 4653–4663 and 4766–4776 explicitly claim structural O(m_i R_i) physical buffers per cell. Finitely many steps and bounded link incidences are fixed before c. Charge *all* cut endpoints, all freely guessed payloads/codes, and control bits, including fake traces admitted after cutting calls. Actual processor gate count may be O_c(m_i R_i polylog g_i); only independent guesses enter the exponent. Delayed-sort/trace/control volume is o_c(m_i R_i) uniformly for g_i >= (log h)^2, using 4755–4764 and audit 023's g^(-dκ) polylog g bound. A term o_c does not claim a threshold independent of c.

Suppose the compact layout, structural buffer bounds and deterministic extension claims above are valid. Let A be a structural upper coefficient per W_j for compaction plus splicing (including planning overhead bounded by W_j for large h), B a structural upper coefficient for retained routing per U_j (including all control overhead and calls). Apply Section 1 at all layers through i, overestimating by charging even current retained routing. For each descriptor,
    log2 N_i <= W_0 + A Σ_(j<=i) W_j + 2B Σ_(j<=i) W_j.
Summing over descriptors multiplies the count by <=2^L, where L=V^{o(1)} <= W_i because W_i>=e=V^{1+o(1)}. Thus
    C1 = 2 + (A+2B)*8192/8191
suffices, rounded up. This is an explicit conditional global coefficient; not an extracted numerical value of A or B. For every fixed c the estimates hold for sufficiently large h, with the threshold allowed to depend on c, while A,B,C1 are structural. Consequently choose c>C1+5000 once, then take h sufficiently large; no need for a threshold uniform over all c. Precise numerical errors follow from audit 024: high multiples of 2^(2048E), low <=2^(-2048E) per rounding/replacement contribution, and cumulative low <= (2J+1)2^(-2048E) <=2^(-1800E) eventually. No signed cancellation hypothesis is needed.

This resolves the gluing/geometric counting implication and traces the necessary local sources. It does not independently establish the source's structural width bound itself. In particular, AR 4653–4655 asserts that corrected blocks fit structurally bounded buffers even after changing block size for c, and 4773–4776 asserts deterministic processing of arbitrary legal buffers/control, including false traces. One still needs a uniform concrete allocation/decode construction or proof for malformed traces (no hidden witness bits) and fixed compaction advice with canonical checks. The count cannot be deduced from the total gate count alone. These are remaining premises, not conjectures promoted to facts. No contradiction from the numerical choice of c was found.

## 3. Terminal call elimination (proved local relation, conditional global size)
For n=2^g, words of width w, a fixed assignment of original input words x_i, output words y_j and tags t_j is accepted iff the tags are a permutation and y_j=x_(t_j) (AR 3867–3874). Sort the records (t_j,y_j) deterministically by tag, moving the whole word. Resolve equal tags without swapping on equality, or by original position with a deterministic tie rule. Accept iff the sorted sequence equals ((i,x_i)) for all i. If accepted, all tags 0..n-1 occur once and each checked word equals the indexed input. Conversely every valid assignment sorts to exactly that sequence. No assumption that data words are distinct is required. Merely comparing sorted data without tags would wrongly accept duplicate tags. At flag zero enforce x_i=y_j=0 and t_j=j; at flag one enforce the ordinary test. Compute both predicates as deterministic circuits and select the correct bit; *do not* leave the unselected branch's aux bits free. Every accepted assignment then has exactly one auxiliary extension; invalid ones have none. The network is entrywise identical to the tagged call, hence substituting preserves signed contractions and creates zero numerical error, not an approximation.

The Batcher network uses n*g*(g+1)/4 comparators (g>=1). One compares g bits and routes g+w bits with O(g+w) bounded-fanin Boolean gates, standard bit copies and predicates realized by 0/1 trivalent gates. Check equality against fixed tag and corresponding input in O(n(g+w)). With w>=g the total size is O(nw(1+g^2)). If remaining calls have g< (log h)^2, each costs O(volume*(1+log^4 h)), including switches and disabled calls. Sum by *physical* volume, not enabled volume, since fixed hardware includes disabled slots. Assuming the propagated O(W_(J-1)) physical total and accumulated retained hardware O_c(W_(J-1) polylog h) from AR 5032–5041, the bound is O_c(D h^(3κ) polylog h)=o(D h^(4κ)) for fixed κ>0 (audit 024). If no substitutions are needed, use the initial stage size directly. Exact elimination is independent of the spectral values of the intermediate signed terms.

## 4. Reproducible finite checks
Python 3 standard library; exhaustive finite checks of the local tag predicate and serial signed contractions, exact geometric coefficient check. These are synthetic mathematical tests, not cryptographic targets, not a Lean run, and not a verification of the routing construction.
```python
from itertools import product
from fractions import Fraction
def sort_net(a):
    a=list(a); n=len(a); k=2
    while k<=n:
        j=k//2
        while j:
            for i in range(n):
                q=i^j
                if q>i:
                    if (a[i][0]>a[q][0] and (i&k)==0) or (a[i][0]<a[q][0] and (i&k)!=0):
                        a[i],a[q]=a[q],a[i]
            j//=2
        k*=2
    return a
cases=accepted=0
for n in (2,4):
    for inp in product(range(2),repeat=n):
        for out in product(range(2),repeat=n):
            for tags in product(range(n),repeat=n):
                sorted_rec=sort_net(zip(tags,out))
                active=sorted_rec==list(enumerate(inp))
                inactive=not any(inp+out) and tags==tuple(range(n))
                for flag in (0,1):
                    got=active if flag else inactive
                    want=(len(set(tags))==n and all(out[j]==inp[tags[j]] for j in range(n))) if flag else (not any(inp+out) and all(j==tags[j] for j in range(n)))
                    assert got==want
                    cases+=1; accepted+=got
# A rail with distinct left/right external bits and an original middle table:
# add p identity pairs left and q right, cut them, then rejoin.
rail=0
for p,q in product(range(4),repeat=2):
    for left,right in product(range(2),repeat=2):
        for middle in product((-1,0,1),repeat=4):
            # p intermediate bits before the original left pin; q after right.
            summed=0; paths=0
            for z in product(range(2),repeat=p+q):
                a=(left,)+z[:p]; b=z[p:]+(right,)
                v=middle[2*a[-1]+b[0]]
                if all(a[i]==a[i+1] for i in range(p)) and all(b[i]==b[i+1] for i in range(q)):
                    summed+=v; paths+=int(v!=0)
            assert summed==middle[2*left+right] and paths<=1
            rail+=1
# geometric coefficient, exact for all tested depth/widths.
geo=0
for base,k in product(range(1,30),range(1,20)):
    W=[base*8192**j for j in range(k)]
    assert sum(W)<=Fraction(8192,8191)*W[-1]
    geo+=1
print("tag cases",cases,"accepted",accepted,"rail signed contractions",rail,"geometric sums",geo)
```
Observed: tag cases 131200 accepted 394; rail signed contractions 5184; geometric sums 551. All assertions passed; exact integer/rational arithmetic, no floating-point error.

## 5. Next obligation
Audit AR 5044–5104 final accelerator packaging: block count divisibility by H, descriptor-independent SIMD graph, permutation settings and fixed-exterior nonrail contraction, comparing audits 024 (affine recurrence), 026 and the independent Beneš cycle proof already recorded. Establish precise application of the spectral sum inequality and stage uniformity, then return to structural local buffer/trace realization gaps. Full accelerator, compressor/rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished; no decisive global gap proved.
