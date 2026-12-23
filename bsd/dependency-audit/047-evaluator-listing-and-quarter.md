# 047 — Evaluator listing, universal record bijection and exact quarter shift (2026-12-22)

Continuation of 046. Charter, latest log, previous audit read first. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This step concerns a separately tracked candidate combinatorial dependency; no direct inference to the uploaded manuscript's rank claim.

## 1. Sources and scope

Pinned public candidate revision [6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16). Paths relative to src; blob hashes:
- Lib/Circuit/NextFit.lean 3415ed8b455c9612fcf358aafefe87a9b54cc6ee, lines 34–65, 72–126, 130–197 (unique greedy cut and chain sum).
- New/Seed/Diagonalization/Listing.lean f93d2c59cf3dad94380dbfa78fbfd6588d1a07e9, lines 60–72, 85–145, 154–166, 202–239, 248–295 (sizes, imitating model, sum and local interface).
- New/Seed/Diagonalization/Evaluator.lean 30dc51a1127744bebf6f13f71587cdf90e993bbd, lines 50–95, 127–169, 174–220, 229–234 (universal records).
- New/Seed/Diagonalization/Defs.lean a4b1ea0784e263d893b8d368a3b033582c187a86, lines 79–115, 118–207, 231–237, 248–272, 280–361 (residues, weights, exponent shares and quarter).
- New/Seed/VertexReduction/Weight.lean e4cb8733c8bc72bbeb2161292597123db9e2fb42, lines 50–63 and 91–102 (term products and capped reading).
- Lib/Circuit/Sort.lean b6956e51b1313099cb2d1f907c776fa57679526c, theorem exists_isLocal_sum_eq at 59; located, not yet reconstructed.
- New/Seed/Diagonalization/PatchEvaluation.lean 0ab160d9e5e656763e34dc05776792649b262b93 and NoVertexReduction.lean bdc51157a38ae04966b922d53e8788c9a7610863 (read interfaces; pending constructive bounds).

Historical source separately verified: David S. Johnson, *Near-optimal bin packing algorithms*, MIT PhD thesis (1973), [MIT institutional repository](https://dspace.mit.edu/entities/publication/b6bde6a7-fedf-4f2a-9184-24318ff54c85), handle 1721.1/57819. Candidate cites section 1.2; verified thesis metadata, not the section text. E. G. Coffman et al., [Approximation Algorithms for Bin Packing](https://www.ee.columbia.edu/~egc/webpapers/BPchapter.pdf#page=4), section 2.2.1, confirms Next Fit rule and attributes it to Johnson 1973. The exact chain-sum lemma below is independently proved rather than relying on an approximation ratio.

## 2. Unique listing by next fit

Let a>=1 be integer; finite site type S with strict partial order, integer weights w(s) in [0,a]. A valid site has positive weight. A chain is a finite subset on which any two distinct elements are comparable, so transitivity makes a strict total order on that subset. This gives exactly one strictly increasing list (minimum recursively, or compare first disagreement of two listings). For a given list, take the longest prefix of weight <=2a. All weights positive, so if a next item exists it cannot fit; this first block is unique. Repeat on the remainder. Each block has length <=2a, every non-final nonempty block weighs at least a+1, because the next item's weight <=a while its addition would exceed 2a.

For N>=1, if total weight <=Na, greedy procedure cannot need N+1 nonempty blocks: first N each weigh >a. Thus pad with trailing empty blocks to make exactly N. The empty chain has the unique all-empty listing. Conversely local IsBlock condition tests positive weights, increasing order within a block, comparison to first of next block, capacity, and failure of next item to fit. An empty block cannot be followed immediately by a nonempty one, since every item fits alone. No empty gap is possible, so each next nonempty block is the immediate following one until the trailing empties. Transitivity extends within-block and head comparisons to the whole concatenation. The non-final prefix for each block is forced by maximality; hence any accepted block tuple is exactly the unique greedy listing. The last block tests against no next item; a cyclic wrap to block zero would be incorrect.

Consequently flattening gives an injection from accepted cuts into valid chains; every chain supporting nonzero f of weight <=Na has a cut. If f vanishes outside that weight condition, the sum over chains equals the sum over cuts in any additive commutative monoid, even when some cuts have total weight >Na (they contribute zero). This independently establishes NextFit:170–197 and the combinatorial part of Listing:122–145. Do not count all block decompositions: for two unit-weight sites, a=1, N=2, splitting into two blocks would give a duplicate unless the nonfit condition is enforced.

**New exact integer threshold.** In fact the largest uniform weight budget that always fits N blocks under this rule is (N+1)a+N-1. If N+1 blocks are needed, the first N-1 have weight >=a+1 and blocks N and N+1 together weigh >=2a+1 (the next first item alone makes block N overflow). Total >=(N-1)(a+1)+2a+1=(N+1)a+N. Sharpness: the ordered sequence (a,1) repeated N-1 times followed by (a,a,1) has exactly this total and needs N+1 blocks. Every entry is positive and <=a, and every indicated boundary is forced. This gives additional slack over Na for the finite listing lemma, but is not asserted to improve the full evaluator's code/circuit bounds. N=0 handled separately: only the empty list fits.

## 3. Pairing and universal record bijection

For each letter lambda=(dart,datum), flip changes dart orientation and retains datum. Let A be multiset of site letters and B prescribed boundary. Pairing means equality of excesses (count(lambda)-count(flip(lambda))). Equivalently A+flip(B)=B+flip(A), by moving counts across. This is exact even with repeated letters; comparing mere supports or totals is insufficient. Each node lists its block's A_j and boundary B_j; each side A_j+flip(B_j) or B_j+flip(A_j) has <=3a letters because the block has <=2a and boundary <=a. These lists, with explicit absent padding, can be compared globally by sorting. The source word capacity inequality is 2*3a*(1+size(letter))<=a*sigma40; follows provided 6*(1+size(letter))<=sigma40 (source invokes growth-scale level and size(letter)<=sigma36). This verifies the semantic multiset comparison, not its distributed round complexity.

Universal model: N=2^k nodes and N rows, alpha(tau) at node tau. Candidate record r=(tau,row) includes both index and complete row. A possible site is (r,j) for placement j, or head (r,none) with zero exponent and one extra oriented letter named r. Actual boundary has one such head letter for each r=(tau,alpha(tau)), none of their partners; tile-site letters are in a disjoint physical alphabet. A strict partial order compares record indices first, then placement within identical records, never compares distinct records of equal index. Thus a chain uses at most one record per index, and any subset using only one record per index is a chain (assuming fixed linear ordering of placements).

Every paired chain must contain all actual heads: excess 1 for actual head letter forces one occurrence, and only that head supplies it. All other records of same index are excluded by the chain. Blank placed rows have degree zero, so valid-site condition excludes them. Therefore any paired chain uniquely consists of all actual heads and some subset of the original nonblank tiles placed at nodes. Conversely every such subset with physical pairing becomes a paired chain by adding heads. The head letters match boundary once each, and physical pairing is unaffected by disjoint injective alphabet inclusion commuting with flip. Hence bijection, and zero head exponent means exact total exponent equality in the residue group. If original surface cap ensures at most Nv sites of nonzero weight, each gives <=4 letters, so lifted configuration has <=N+4Nv=N(1+4v) letters. The source fits condition 4v<a is precisely enough for integer a. This proves the mathematical bijection and letter-count estimate in Evaluator:127–220. Neither the shape of the graphs nor an assumption of no repetition of *physical letters* is needed in this particular argument beyond the source pairing definition and distinct site set.

Combining with section 2 gives the exact universal evaluation sum at input alpha. Exponent equality is in the finite residue group, not a claim of equality of chosen signed representatives after arbitrary sums. Nonzero weights already obey the cap condition by the Imitates hypothesis.

## 4. Exact modulo-one weights and constant shift

Write M=2^(4k+2), H=M/2. Each residue has unique signed representative in [-H,H-1]. If at most 2^(2k) terms have individual integer exponents <=2^k in absolute value, each true sum has absolute value <=2^(3k)<H, so signed decoding recovers it exactly. Without this restriction arbitrary modular sums can wrap; for example H-1 plus 1 becomes -H. For the candidate's TermCode.read the signed representative is used by definition even in this case; no arbitrary integer product identity follows.

For nonnegative cap vector b, take q(m) equal to first residue m0 if m0<H and every nonnegative representative is <=its cap; otherwise take q(m)=0. Negative representatives automatically satisfy any nonnegative cap. If the first signed exponent is negative, the monomial coefficient (-2)^(-signed(m0)) is an integer, hence zero in R/Z, regardless of cap. Failed caps also give zero. If all caps pass and first exponent nonnegative, the read is (-2)^(-m0) modulo one. Thus for every residue vector m (including m=0) read(m)=(-2)^(-q(m)) modulo one, 0<=q(m)<=b0, because 1 is zero in R/Z. This is a quotient equality, not a real equality.

Exponent sharing: let N=2^k, s=sigma70, b0<=Ns and s<=N. For any q<=Ns, share_j=floor((q+j)/N), 0<=j<N. Write q=Nu+r, 0<=r<N. Exactly r shares equal u+1 and N-r shares equal u, summing to q; each <=s. Also q+j<=N^2+N-1<M, so the addition used in Defs:256 does not wrap. A power of two strictly larger than s can be chosen <=2s<=s^2<=sigma71 for s>=2, as required for share output range. The special q=2 below also fits Ns. Multiplying the real signed powers of -2 reciprocals for these shares recovers (-2)^(-q) exactly; only then pass to quotient.

Constant quarter: let guess alphabet Omega contain distinguished omega0 with local exponent vector zero. For a guess tuple omega, let m=sum of local vectors modulo M. If m!=0, leave its original acceptance and choose q(m) as above. If m=0, reject all such tuples except the single all-omega0 tuple, regardless of its former acceptance; use exponent 2 for that tuple. All deleted tuples had original read zero modulo one (including the all-omega0 tuple), and the newly admitted tuple contributes 1/4. Every other tuple keeps its value. Therefore entire sum gains exactly 1/4 in R/Z for every input and acceptance relation. This is Defs:315–361 semantically, including the case where other guesses have a cancellation to zero. It would be invalid to add 1/4 to every accepted zero-vector guess or regard 1 as zero before passing to the quotient.

## 5. Implication and genuine remaining obligations

The weighted unique-listing, record imitating, residue-read, share and quarter identities are proved in their finite algebraic model. Given circuits that compute the stipulated local tests and global aggregate, these identities identify their output with the surface value plus 1/4. Source round count for pairing is 12k^2+1, block/aggregation uses additional rounds in Listing:279–289 and Defs:316–343; these bounds on realizability and HasCircuitOfLevel are NOT established by the mere finite equalities. Need independently audit distributed sort (Sort, Shellsort, Local), code widths and fixed evaluator circuit-size levels; then PatchEvaluation patch-table bijection and port budgets, NodeSurface reduction and NoVertexReduction's quantified scale interfaces. The previously pending geometric approximation in 041 stays open. No claim of full diagonal contradiction yet. No Lean/lake executable available.

## 6. Reproducible bounded checks

Pure finite mathematics, exact rational arithmetic, no packages or security target. For universal model tests the physical letters are simplified one-leg tiles and heads disjoint, so equality of counts implements excess on these positive-orientation letters. No claim to exercise general translated graphs.

```python
from itertools import product, combinations, chain
from collections import Counter
from fractions import Fraction as F
def subsets(seq):
    return chain.from_iterable(combinations(seq,i) for i in range(len(seq)+1))
def nextfit(w,a):
    B=[]
    for x in w:
        if not B or sum(B[-1])+x>2*a:B.append([])
        B[-1].append(x)
    return B
def weak_parts(w,n):
    if n==0:
        if not w:yield []
    else:
        for i in range(len(w)+1):
            for tail in weak_parts(w[i:],n-1):yield [list(w[:i])]+tail
def local(B,a):
    for i,b in enumerate(B):
        if not all(1<=x<=a for x in b) or sum(b)>2*a:return False
        if i+1<len(B) and B[i+1] and sum(b)+B[i+1][0]<=2*a:return False
    return True
nt=0; nb=0
for a in range(1,5):
    for length in range(9):
        for w in product(range(1,a+1),repeat=length):
            b=nextfit(w,a)
            for n in range(1,5):
                if sum(w)<=(n+1)*a+n-1:assert len(b)<=n
                nt+=1
    for n in range(1,7):
        w=(a,1)*(n-1)+(a,a,1)
        assert sum(w)==(n+1)*a+n and len(nextfit(w,a))==n+1
for a in range(1,4):
    for length in range(6):
        for w in product(range(1,a+1),repeat=length):
            for n in range(1,5):
                b=nextfit(w,a)
                answers=[B for B in weak_parts(w,n) if local(B,a)]
                expected=[b+[[]]*(n-len(b))] if len(b)<=n else []
                assert answers==expected,(a,w,n,answers,expected)
                nb+=1
# Universal model toy: each nonblank tile has one physical leg at its placement.
# Each record (row index, row content) has a distinct extra head letter.
# Data boundary is independent of row here, which is allowed in this abstraction.
nu=0; orig_total=0
for blank in (False,True):
    def degrees(t,r):return 0 if blank and t==1 and r==1 else 1
    S=[(t,r,j) for t,r,j in product(range(2),range(2),(-1,0,1))
       if j==-1 or degrees(t,r)]
    def letters(s):
        t,r,j=s
        return ('head',t,r) if j==-1 else ('physical',j)
    for alpha in product(range(2),repeat=2):
        P=[(t,j) for t,j in product(range(2),repeat=2) if degrees(t,alpha[t])]
        originals={frozenset(x) for x in subsets(P)
                   if Counter(j for t,j in x)==Counter((0,1))}
        target=Counter([('physical',0),('physical',1)]
                         +[('head',t,alpha[t]) for t in range(2)])
        found=set()
        for M in subsets(S):
            nu+=1
            if any(len({r for t0,r,j in M if t0==t})>1 for t in range(2)):continue
            if Counter(map(letters,M))!=target:continue
            lift=frozenset((t,j) for t,r,j in M if j!=-1)
            assert all(r==alpha[t] for t,r,j in M)
            assert len(M)==len(lift)+2
            assert sum(r+1 for t,r,j in M if j!=-1)==sum(alpha[t]+1 for t,j in lift)
            assert lift not in found
            found.add(lift)
        assert found==originals
        orig_total+=len(originals)
# Exact capped signed dyadic read and exponent shares, two nodes (k=1).
def signed(r,M):return r if r<M//2 else r-M
def read(m,cap,M):
    v=tuple(signed(x,M) for x in m)
    if any(x>y for x,y in zip(v,cap)):return F(0)
    return (F(-2)**(-v[0]))%1
def qread(m,cap,M):
    return m[0] if m[0]<M//2 and all(r>=M//2 or r<=c for r,c in zip(m,cap)) else 0
reads=0
for cap in ((0,0),(1,2),(5,3),(32,64)):
    for m in product(range(64),repeat=2):
        q=qread(m,cap,64)
        assert q<=cap[0] and read(m,cap,64)==F(-2)**(-q)%1
        reads+=1
shares=0
for k in range(5):
    N=2**k
    for s in range(2,max(3,N+1)):
        for q in range(N*s+1):
            p=[(q+j)//N for j in range(N)]
            assert sum(p)==q and max(p)<=s
            shares+=1
guess=((0,0),(1,0),(63,0))
G=list(product(range(3),repeat=2)); quarter=0
for mask in range(1<<len(G)):
    old=F(0); new=F(0); cap=(5,1)
    for i,g in enumerate(G):
        m=tuple(sum(guess[j][v] for j in g)%64 for v in range(2))
        yes=bool(mask>>i&1)
        if yes:old+=read(m,cap,64)
        keep=(g==(0,0)) if m==(0,0) else yes
        if keep:
            q=2 if m==(0,0) else qread(m,cap,64)
            new+=F(-2)**(-sum((q+j)//2 for j in range(2)))
    assert (new-old)%1==F(1,4)
    quarter+=1
print(nt,nb,24,nu,orig_total,reads,shares,quarter)
```

Output:
```
390968 1732 24 20480 26 16384 2509 512
```

Respectively: threshold implications for short weight sequences; exhaustive cut decompositions by weak partitions; sharpness witnesses; candidate universal site subsets examined across toy tables; valid original configurations in those tables; residue vectors/cap cases; floor-share cases; exact quarter identities for every acceptance mask of a nine-guess model. All assertions passed. The quarter checks allow even arbitrary global masks (stronger semantically than local tests), but do not verify existence of the local circuit. Error zero in all these finite identities; no statistical extrapolation.

Historical baseline unchanged. No independent proof of non-tree seed existence, ERH or BSD rank equality, and no decisive global gap established. Next task: local-circuit/distributed sort bounds and patch evaluator construction.
