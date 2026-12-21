# Audit 019 — sparse compaction and stable sorting

Date 2026-12-21 (Central). Continued from audit 018. Scope: finite combinatorics, no cryptographic targets or implications.

## Sources and status

Read RESEARCH_CHARTER.md, latest Dec 21 research log and audit 018 before work. Verified uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 again. No changes to the historical baseline.

Candidate sources at the pinned public revision 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [AR], *Arithmetic tensor geometry*, Dec 11, 2026, main.tex blob 0a77d073455e0aad605714aed0fc009598b633a6, lines 3816 onward (matching and sorting lemmas through preceding stage definitions). This also corrects audit 018's end-line estimate: the bounded task proof ends at line 3815, not 3789.
- [ET]/OGeometry, *Euclidean geometry in the asymptotic spectrum of tensors*, Nov 24, 2026, [compaction.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compaction.tex), blob d507fd728ba34a7b656f7cc62d6d1e3b2e9f489f, entire 58-line file; width.tex blob 9284d3abd9a8e50a835e7fa9d5e5a363fd119dd1 line 35 inputs it. [exact.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex), blob b15103db171da47d6d3292d3d0126d1c8a98b9c8, length lifting subsection lines 33–83. These are the actual label-matched statements cited in [AR] as Lemmas 10.2 and 14.2, even if assembled numbering has shifted. Neither candidate source is accepted by date alone.

Historical references (before cutoff; retrieval 2026-12-21):
- T. Leighton, *Tight bounds on the complexity of parallel sorting*, IEEE Trans. Computers C-34 (1985), 344–354, DOI [10.1109/TC.1985.5009385](https://doi.org/10.1109/TC.1985.5009385); MIT/LCS/TM-272, Section 2. Found the [MIT archive index](https://publications.csail.mit.edu/lcs/pubs/pdf/) listing the 53 MB report; attempts to open [the handle](https://hdl.handle.net/1721.1/149082) and DSpace mirror failed. The original report section was not directly read this run. Independent corroboration: [Chaudry and Cormen, *Stupid Columnsort Tricks*](https://www.cs.dartmouth.edu/~thc/cs191/Stupid%20Columnsort%20Tricks.pdf), Section 2, Lemmas 1–4 and Theorem 5 retrieved via indexed text (zero-one principle and dirty-area width at most half a column); their construction and the exact.tex variant need not be treated as identical.
- S. Hoory, N. Linial and A. Wigderson, *Expander graphs and their applications*, Bull. AMS 43 (2006), 439–561, DOI [10.1090/S0273-0979-06-01126-8](https://doi.org/10.1090/S0273-0979-06-01126-8), section 2.1 on vertex expansion and distinction between existence and explicit graph construction. The specific probability estimates below are independently derived, not claimed as a quotation from that survey.

## 1. Sparse compaction existence and bounded work (mathematical reconstruction)

Use [ET]'s names K targets, m<=CK slots, at most floor(K/2) active. Reserve R=floor(K/4) targets; primary side size P=K-R. Fix C>=1. For sufficiently large K, R>=K/5. Let 0<Delta<=1/20 be chosen below. For each of d primary choice layers partition m slots into blocks of size P (pad the last); match each block by an independent uniform permutation to the P targets. Therefore every slot has d incidences, each target at most d ceil(m/P). Taking union of repeated incidences preserves bounded degrees.

For fixed sets A of q=ceil(Delta K) slots and B of ceil(K/5) primary targets, avoidance in each layer has probability at most (1-|B|/P)^q <= (4/5)^q: in each block sample without replacement, whose sequential avoidance probability can only decrease; multiply independent block probabilities. Union bound over all A,B gives at most

    2^((C+1)K) (4/5)^(d q).

Take d > (C+2) log(2)/(Delta log(5/4)); this is <=2^(-K). If there are fewer than q slots the property is vacuous. Process active slots in their fixed order, taking a first free primary neighbor. At all times at most floor(K/2) targets occupied; at termination at least P-floor(K/2)>=K/4 primary targets free. For K>=20 this includes ceil(K/5) targets. Any unmatched slot has no neighbor in this free set (occupancy is monotone). Thus on the good graph fewer than q slots remain, hence at most floor(Delta K) slots. No assumption about uniform random activity.

For the reserve graph take 8 independent block-permutation layers with block size R. For a fixed l-slot set U and a 4l-target set D, all 8l choices in D have probability <=(4l/R)^(8l). If the neighbor set is <=4l it lies in some such D, since 4l<=R. By binomial bounds the failure probability for any U of size l is at most

    binom(m,l) binom(R,4l) (4l/R)^(8l)
      <= [e^5 C (K/l) (4l/R)^4]^l
      <= [C1 (l/K)^3]^l, C1=e^5*C*20^4.

Choose Delta smaller if necessary so C1 Delta^3<=1/2. For l<=sqrt(K), summands <= (C1 K^(-3/2))^l and their sum <=2 C1 K^(-3/2) when the ratio <=1/2. For l>sqrt(K) and l<=Delta K, the sum <=2^(-floor(sqrt(K))). Both terms tend to zero, independently of the active set. The sum of primary and reserve failures is eventually strictly <1; therefore fixed advice graphs satisfying both properties exist. For finitely many smaller K, complete bipartite graphs have degrees bounded by a constant depending on C. This is existence with advice, not a claim of efficient uniform advice generation.

For each nonempty subset of l residual slots the strict reserve expansion |N(U)|>4l with at most 8l incidences ensures a degree-one target (in the induced multigraph, including multiplicities). Its unique active slot can be assigned and removed; that target cannot subsequently be needed by another current slot. The property holds for every smaller subset, so induction finishes. Fixed-order queues, marking stale entries, and scanning each incident list once per deletion cost O_C(K) operations and O_C(K) words of O(log(2K)) bits; bounded degrees ensure constants depend only on C. This supplies the stated deterministic assignment given suitable ordinary adjacency-list advice. Zero error conditional on the chosen good graph; the probability estimates above establish existence, not algorithm failure probability for a fixed valid graph.

Important distinction for audit 018: the matching can be made canonical by fixed choices, but **existence of a matching does not force uniqueness**. Two active slots on a complete graph to four targets obey slack and permit 12 injective assignments (already two if restricted to the first two targets). Accepting arbitrary matching witnesses changes multiplicity. Downstream uses must prove the fixed-order assignment checks, or show their assignment is a deterministic descriptor rather than a summed witness.

## 2. Stable sorter lifting (reconstructed abstract finite lemma)

Let b'=2^a>=16 and k a power of two with k^2<=b'/2. Then k divides b'. Sort each of k length-b' columns. Deal their entries cyclically among k new columns; each new column receives b'/k from each old one. Sort the new columns and read row-major. For any threshold in the total order, let c_i count old-column entries <=threshold. Each old column gives any two new columns counts differing by at most one, because cyclic deal of a prefix differs by at most one. Thus new-column prefix counts differ by <=k; their maximum minus minimum is <=k. In row-major order the region between all-small prefix and all-large suffix has length <=k^2<=b'/2. Aligned b'-block sorts do not move threshold-small entries out of the all-small prefix or threshold-large entries out of the all-large suffix (binary order counting). If the dirty interval lies in one aligned block, this pass resolves it; otherwise it crosses one aligned boundary and is wholly contained in the shifted block of length b' centered on the boundary, since its length is at most b'/2. Sorting shifted blocks finishes the threshold partition. The threshold map commutes with each true sort and fixed permutation, proving global sorted order for arbitrary keys (if an inversion remained, take a threshold between those keys). Use total-order keys (key, original position), and unique sentinel IDs distinct from genuine records, not just stable local calls on bare keys. No ambiguity from duplicate key values.

For arbitrary L>=N>=16, N a power of two, first pad to P=2^ceil(log2 L)<2L (or P=L). Build a tower B_0=N, B_(i+1)=2^floor(5 log2 B_i/4). For integer a>=4, floor(5a/4)/a>=8/7 (a=4..7 directly; a>=8, floor(a/4)/a >=1/7). When B_i<P<=B_(i+1), k=P/B_i <=B_i^(1/4), so k^2<=sqrt(B_i)<=B_i/2. Each of the four passes consumes at most two times P child positions (two padded end half-blocks in the last pass); fixed permutations have comparable volume. Recursively expand every child sorter; child length B_i lies strictly below P. For u=1+log L/log N, the maximum tower index visited is O(1+log u), from the geometric lower bound on logs. At most four sequential layers per expansion; total padded child volume <=8 times the parent volume. Consequently depth <=4^O(1+log u) and total volume of all levels <=O(P*8^O(1+log u))=O(L*u^C0) for an absolute C0; base calls cost N positions each. For L<=N^c, u bounded, giving O_c(1+L/N) calls and bounded depth. Fixed permutations counted at each level, not omitted. The outer and intermediate pads are deleted by their fixed identity/flags; the two half-blocks use distinct greater sentinels followed by deletion. With tags checked against actual original positions, the abstract sorted ordering is uniquely determined. This mathematical lemma assumes a correctly functioning short sorter; it is not yet verification of the source's later memory trace or tensor realization.

## 3. Exact finite tests

Python 3, standard library. Fixed seed 19021. Binary counts exhaust all initial sorted columns for b=16,k=2 and b=32,k=2; sample 600 further larger cases. The first column sorts mean that their prefix-count tuples characterize all binary inputs, so the exhaustive cases do cover all such binary totals for those parameters. The test code models half-block sorting directly, equivalent to padding and deleting larger sentinels, and uses builtin sorted at the base, not an implementation of a tagged gate or its cost. Tests are distinct from the proof of asymptotics.

```python
from itertools import product
from random import Random
rng=Random(19021)

# Four-pass combinatorial lemma. Binary cuts: 0 before 1.
def four_pass(x,b,sort):
    assert len(x)%b==0
    k=len(x)//b
    assert b%k==0 and k*k<=b//2
    cols=[sort(x[i:i+b]) for i in range(0,len(x),b)]
    dst=[sort([z for c in cols for z in c[j::k]]) for j in range(k)]
    flat=[z for row in zip(*dst) for z in row]
    flat=[z for i in range(0,len(flat),b) for z in sort(flat[i:i+b])]
    # Half-blocks padded only at the outside; sorting the actual sublist
    # equals sorting with unique greater sentinels then deleting them.
    ranges=[(0,b//2)]+[(i,min(i+b,len(flat))) for i in range(b//2,len(flat),b)]
    return [z for a,e in ranges for z in sort(flat[a:e])]

checks=0
for b,k in [(16,2),(32,2)]:
    for counts in product(range(b+1),repeat=k):
        x=[z for c in counts for z in ([0]*c+[1]*(b-c))]
        assert four_pass(x,b,sorted)==sorted(x)
        checks+=1
for b,k in [(32,4),(64,4),(128,8)]:
    for _ in range(200):
        counts=[rng.randrange(b+1) for _ in range(k)]
        x=[z for c in counts for z in ([0]*c+[1]*(b-c))]
        assert four_pass(x,b,sorted)==sorted(x)
        checks+=1

def lift(x,N):
    L=len(x)
    if L<=N:return sorted(x)
    assert L&(L-1)==0
    b=N
    while True:
        nb=1<<(5*(b.bit_length()-1)//4)
        if nb>=L:break
        b=nb
    return four_pass(x,b,lambda xs:lift(xs,N))

stable=0
for N in (16,32):
    for _ in range(100):
        L=rng.randrange(N,513)
        P=1<<(L-1).bit_length()
        x=[(0,rng.randrange(7),i) for i in range(L)]
        pad=[(1,0,i) for i in range(L,P)]
        assert lift(x+pad,N)[:L]==sorted(x)
        stable+=1
# A slack graph may have more than one matching for the same active set.
assert len([(a,b) for a,b in product(range(2),repeat=2) if a!=b])==2
print("binary column-count cases",checks,"recursive stable sorts",stable)

```

Observed:
```text
binary column-count cases 1978 recursive stable sorts 200
```

Both passed, including full equality of sorted records with duplicate bare keys and original IDs. No floating point error; graph existence proved by estimates rather than by brute-force search for asymptotic graphs.

## 4. Next task and remaining gaps

Check [AR] after 3858: exact trace-record consistency, uniqueness of deterministic task histories, explicit shared dictionary lookup bounds and stage-to-tag reduction. In particular the matching existence proof above does not license summing over arbitrary assignments. The sorted-record lemma and fixed-advice compaction lemma are now independently reconstructed at their abstract finite level. This does not certify the compressor implementation, acceleration theorem, modular-flat dimension induction, field-extension descent, general [36] comparisons, packet law (4.108), or BSD. No decisive global proof gap or proof conclusion. Original Leighton text access remains a source-retrieval limitation; independent elementary proof of the stated variant is recorded rather than treating that inaccessible citation as verified.
