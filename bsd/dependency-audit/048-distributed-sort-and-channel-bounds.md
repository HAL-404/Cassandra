# 048 — Distributed sort, explicit circuit budget, and channel uniqueness (2026-12-22)

Continuation of 047; charter, current research log and prior audit read first. Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is work on the separately tracked candidate dependency, not direct verification of the manuscript's BSD rank argument.

## 1. Sources and assumptions

Public pinned source [lsernau/abc-lean revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), paths under src:
- Lib/Circuit/Shellsort.lean dadee76af000473cf34afb46b8dc43de741089f5, lines 36–82 (row), 88–176 (pass invariants), 180–215 (schedule).
- Lib/Circuit/Sort.lean b6956e51b1313099cb2d1f907c776fa57679526c, lines 41–50, 59–109 (distributed comparison).
- Lib/Circuit/Local.lean d0c6d7430cfbff1e67318ce1bdffa8e1c0dcdfe4, lines 38–79 (rounds, sum), 86–110 and 115–157 (channel protocol).
- Lib/Circuit/FirstOrder.lean 5314e989ec59c59548776338ea35293a00ee854a, lines 34–39, 98–121 (listing and packing).
- Lib/Circuit/Basic.lean d5d543ec28daa5876e6f505d68eda980b7393773, lines 36–82, 93–109, 122–211 (gate definition, size bounds and composition).
- Lib/Circuit/Code.lean 057544a8becc28078e715c3c7d1344b299f04, lines 219–223, 229–240, 251–257, 275–302 (codes, injective padding, code order).
- Lib/Circuit/Logic.lean be1aa3b8229026679e503dcce05db5a4004897cc, 94–136 (logical circuit operations); Arithmetic.lean 7314f365c1679466df9f7be500e8b519f44ef035, 39–92 (addition and comparison).
- Lib/Growth/Scale.lean a1e3c2b838944ffd6fbad4eca651081d2baf6f80, 42–52, 71–88 (scale axioms).

Historical baseline dependency separately checked: Vaughan R. Pratt, *Shellsort and Sorting Networks*, Stanford technical report STAN-CS-72-260, February 1972, chapter 3, pp. 27–28 (adjacent inversion property and gaps closed under multiplication by 2 and 3), [public scan](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/stanford/Stanford_CS_TR_Collection_2025-12-12/OCR/CS-TR-72-260-ocr.pdf). Primary scan OCR imperfect; the cited argument is identifiable and independently proved below. R. Sedgewick, [Analysis of Shellsort and related algorithms](https://sedgewick.io/wp-content/themes/sedgewick/papers/1996Shellsort.pdf), section 2, corroborates the classical 2-/3-sorted pass. The historical papers do not themselves give the candidate's local ring word or channel bounds.

## 2. Exact simultaneous sorting pass

Let x be a finite row of length L in a bounded linear order, extended by bottom before index 0 and top at/after L. Call x g-ordered if x(u)<=x(u+g) for every integer u. All g>=L are ordered. For h>0 define a simultaneous pass by
  y(u)=max(x(u-h),min(x(u),x(u+h))).
This formula also returns bottom and top respectively outside the row.

If x is g-ordered, y is g-ordered for the same g because min/max are monotone in each argument, applied to the three pairs of locations at distance g. Thus no established order is lost. If x is 2h-ordered, then x(u-h)<=x(u+h). It follows that strict inversions at gap h are disjoint pairs: a point cannot simultaneously invert with both neighbors because that would give x(u-h)>x(u+h). A point with a left inversion takes its left neighbor, with a right inversion takes its right neighbor, else stays fixed, by the pass formula. The partner takes its value in return. Sentinels cannot take part in a strict inversion, so the finite row is permuted by disjoint transpositions. Ties require no exchange. This proves exact preservation of multiplicities. The precondition is essential: h=1 on (2,1,0) gives (1,2,1), losing an entry.

If x also is 3h-ordered, write A=x(u-h), B=x(u), C=x(u+h), D=x(u+2h). Then A<=C and A<=D. Hence max(A,min(B,C))<=max(B,min(C,D)), so y is h-ordered. This proves the simultaneous version of the Pratt lemma at arbitrary integer positions (Shellsort:148–176), including the boundaries.

## 3. Explicit schedule and sharper read count

Alternative to source recursion: take all distinct gaps h=2^a 3^b with nonnegative a,b and h<L, in decreasing numerical order. At each pass, 2h and 3h either occur earlier or are >=L and trivially ordered. Section 2 ensures they remain ordered, so all passes are permutations and establish their gap order. If L>=2, last gap is 1, hence final row is sorted. If L<=1 already sorted. Equal final rows iff equal input multisets because sorted order is canonical including multiplicities.

For L<=2^t, each gap satisfies 2^(a+b)<=h<2^t, hence a+b<=t-1. There are at most t(t+1)/2 exponent pairs. This sharpens the source's sufficient t^2 count (not a claim that the triangular bound is itself optimal). On J=2^k nodes with b<=J lines, L=bJ<=2^(2k); hence at most 2k^2+k passes. The source's word count is 12k^2+1; the schedule just proved uses at most **6k^2+3k+1** reads per node (three reads per pass, one final), no greater than source for all k>=0. This is a derived alternative witness, not a claim of editing the external formal code. Empty tables and k=0 require no pass; one comparison read suffices.

## 4. Interleaved ring addressing and padding

Index line i on node j by u=j+Ji, j in [0,J). For any signed integer delta, Euclidean division delta=Jq+r with 0<=r<J gives destination node j'=(j+r) mod J, destination line i'=i+q+C, where C=1 iff j+r>=J, equivalently j'<j. This holds for negative deltas too. A line outside [0,b) returns the appropriate sentinel. Thus one pass requires prior tables at exactly three fixed displacements -h,0,h, independent of line and data (self counted). It can sort two tables simultaneously in one combined word of 2b d bits where d=1+size(V) is the optional-entry code width. A received row can use fixed two candidate lines (carry 0/1), not an unbounded data-dependent lookup. The boundary is linear with sentinels despite the ring communication; using cyclic line order instead would not prove the lemma.

First pack each local multiset in b places, padding with the actual coded none value. Iterate source array indices in reverse order, prepend each present entry and truncate to b, ignore absent entries. Induction gives the first b present entries in source order. When cardinality <=b all items survive; for larger cardinality no correctness claim is made. On equal-size arrays, equality of multisets of optional entries iff equality of their present-entry multisets: present multiplicities equal imply equal total count of present entries, hence equal number of blanks. Use actual code order and its least/greatest values as sentinels, not a claim that blank must be the least. At last compare both sorted tables on each node. All comparisons true iff the full sorted rows equal iff original distributed multisets equal. This proves Sort:59–109 semantically and realizes its communication schedule.

## 5. Direct circuit gate-count reconstruction

This uses the source's nonuniform finite gate model, not a standard complexity claim about explicit truth-table storage or construction. In Basic:36–82 each gate reads ell+8 bits and may return arbitrary Boolean functions of those input bits; constants/projections cost zero. Every Boolean function of at most three available bits can therefore be implemented with one gate by padding. An ordinary finite acyclic bit circuit made of such gates induces a source gate set; coincident read maps only reduce its size. Composition and parallel union add counts, as in Basic:93–109. Use an arbitrary fixed enumeration of code positions, ordering them by significance under codeOrder; permutations of bits are free.

Write S=sigma(s)>=2. Hypotheses: k,b,size(V)<=S and listing of each side by a circuit of <=S gates over at most S positions. Let d=1+size(V)<=S+1.
- Pack one side: compute the listing once (<=S gates), then at most S updates with b*d three-bit multiplexers (if the presence bit is true take the new entry at first line or previous earlier line otherwise unchanged). The optional code is presence bit and payload, so valid none/some codes are copied rather than synthesized incorrectly. For both sides total <=2S+2S*b*d<=4S^3.
- Comparison of two d-bit codewords: scan low to high with less flag L_new=(a<b) or (a=b and L_old), a,b single bits. Each step is one three-input gate; d gates suffice. Selecting the min or max codeword then uses d mux gates. So each min/max costs <=2d gates; code order is actual numerical order of the injective code, even if some bit strings are unused.
- For a fixed signed offset, the carry C is exactly overflow of adding constant residue r to k-bit node j. Compute from low bit upward by carry recurrence, <=k gates. This avoids need to store enormous gap integers as variable inputs. Compute the two carries once (<=2k gates); for each of 2b entries, two d-bit line muxes and one min/one max cost <=6d gates. Thus one pass <=2k+12bd <=12S^2+14S gates.
- Final equality of two tables uses at most bd bit-equality gates and bd conjunction gates (constant true for b=0), <=2bd<=3S^2.

All these counts are <=S^8 for S>=2: 4S^3<=S^8, and 12S^2+14S<=19S^2<=S^8; comparison trivial. Repeated square growth sigma(s+1)>=sigma(s)^2 gives S^8<=sigma(s+3). Thus the distributed comparison admits a circuit budget at **level s+3**, stronger than the source's s+300, under the same gate model and listed-input hypotheses. If individual gates were instead charged for explicit truth tables or wire copy this numerical bound would require reformulation. This is a constructive alternative upper bound, not an assertion about Lean tactic verification. The word-fit condition 2b(1+size V)<=w remains unchanged.

In the Listing:218–229 application with s=700, this is below its allowed level 1000. Together with the previous audit's correct multiset pairing semantics, this discharges the particular distributed sort dependency, conditional on the source-listed arrays and code widths. Other first-order local predicates of the full evaluator have not yet been independently circuit-budgeted; do not conflate this result with full evaluator construction.

## 6. Local aggregate and channel realization

Local.sum: for J=2^k, after n rounds using offsets 0 and 2^n in the next round, node j holds sum of the second values at nodes j,...,j+2^n-1 modulo J, and its original first value. Proof starts n=0 with one value; next step joins two adjacent equal-length ranges, preserving first component by projection. At n=k the range is a permutation of all nodes. Associativity and commutativity of addition suffice; no rounding or wrap except that already built into the additive structure. Uses exactly 2k more words per node, conditional on the given small addition circuit and word fit, as in Local:62–79. Modular binary addition itself can be implemented by ripple full-adder, at most two three-input gates per bit (sum and carry); a vector uses the sum of these counts.

ChannelProtocol construction: start state is (j,x_j), with P idle constant channels if the initial budget P is not zero. Own data fixes all states uniquely. For an extension reading n words at offsets delta_1,...,delta_n, keep prior state and append n decoded received values of type W. Since size(W)<=w, state bit length increases by at most n w. Keep old channels unchanged; new channel send is padded code of old output, receive is padded code of corresponding new state entry. Given all data and compatibility, old states are uniquely fixed by induction, then each new received value is uniquely fixed from the prior output at j+delta by injective padded coding. Conversely the actual round values give a compatible state family. New output applies the new step to own data plus received values; no cyclic equation for a current output is introduced. Thus uniqueness, size<=size(Node x alpha)+P*w, and exact output hold. Old state projections and padded codes cost zero gates, so output and send/receive circuits inherit prior bounds or the new step's bound; in particular the source's s+10 and s+20 allowances suffice. This proves Local:115–157's mathematical interface. It does NOT prove geometry/genus after drawing and gluing circuits, which is a subsequent NodeSurface obligation.

## 7. Exact bounded tests

The finite tests below exercise alternative gap schedules under the preconditions, interleaved negative offsets, duplicate/blank table comparisons (padding represented by -1; an external top sentinel 3 in these finite experiments), bit comparison/carry recurrences and uniqueness in a tiny two-round channel system. Sentinels in source may equal min/max of actual alphabet; proof above covers that case. No third-party packages, cryptographic targets or probabilistic conclusions.

```python
from itertools import product
from collections import Counter
from random import Random
def gaps(L):
    H=set()
    a=1
    while a<L:
        h=a
        while h<L:
            H.add(h);h*=3
        a*=2
    return sorted(H,reverse=True)
def at(x,i):return -1 if i<0 else 3 if i>=len(x) else x[i]
def ordered(x,h):return all(at(x,i)<=at(x,i+h) for i in range(len(x)))
def step(x,h):return [max(at(x,i-h),min(v,at(x,i+h))) for i,v in enumerate(x)]
def sort_check(x):
    y=list(x); L=len(y); t=max(0,(L-1).bit_length())
    H=gaps(L)
    assert len(H)<=t*(t+1)//2
    for h in H:
        assert ordered(y,2*h) and ordered(y,3*h)
        z=step(y,h)
        assert Counter(z)==Counter(y) and ordered(z,h)
        y=z
    assert y==sorted(x)
rows=0
for base,lim in ((3,8),(2,12)):
    for L in range(lim+1):
        for x in product(range(base),repeat=L):
            sort_check(x);rows+=1
assert step([2,1,0],1)==[1,2,1] # precondition needed
# Two-dimensional table offset and distributed round.
def tables(x,J):return [list(x[j::J]) for j in range(J)]
def unpack(T):return [T[j][i] for i in range(len(T[0])) for j in range(len(T))]
def read(T,j,i,d):
    J=len(T);jj=(j+d)%J
    ii=i+d//J+(jj<j)
    return at(T[jj],ii)
offsets=0
rng=Random(48)
for J in (1,2,4,8,16):
    for b in range(1,J+1):
        x=[rng.randrange(3) for _ in range(J*b)]
        T=tables(x,J)
        for j,i,d in product(range(J),range(b),range(-4*J,4*J+1)):
            assert read(T,j,i,d)==at(x,j+J*i+d)
            offsets+=1
def packed(x,b):
    out=[-1]*b # -1 means absent in this experiment, a valid coded option
    for v in reversed(x):
        if v is not None:out=([v]+out)[:b]
    return out
def dist_sort(T):
    J=len(T);b=len(T[0]);P=0
    for h in gaps(J*b):
        T=[[max(read(T,j,i,-h),min(T[j][i],read(T,j,i,h)))
            for i in range(b)] for j in range(J)]
        P+=3
    return T,P+1
dist=0
for J in (1,2,4,8,16):
    k=J.bit_length()-1
    for b in range(J+1):
        for rep in range(20):
            A=[];B=[]
            for j in range(J):
                v=[rng.randrange(3) for _ in range(rng.randrange(b+1))]
                seq=v+[None]*rng.randrange(3)
                rng.shuffle(seq);A.append(packed(seq,b))
            flat=unpack(A)
            if rep%2==0:
                rng.shuffle(flat);B=tables(flat,J)
            else:B=[[rng.randrange(-1,3) for _ in range(b)] for j in range(J)]
            X,p=dist_sort(A);Y,q=dist_sort(B)
            assert p==q and p<=6*k*k+3*k+1
            assert (X==Y)==(Counter(unpack(A))==Counter(unpack(B)))
            assert unpack(X)==sorted(unpack(A)) and unpack(Y)==sorted(unpack(B))
            dist+=1
# Gate recurrence: less-than from low bit to high bit, and carry of fixed offset.
gate=0
for d in range(1,7):
    for x,y in product(range(2**d),repeat=2):
        lt=False;carry=0
        for i in range(d):
            a=(x>>i)&1;b=(y>>i)&1
            lt=(a<b) or (a==b and lt)
            carry=int(a+b+carry>=2)
        assert lt==(x<y) and carry==(x+y>=2**d)
        gate+=1
# Channel existence/uniqueness: 2 nodes, two rounds, two words read per round.
# States store both received pairs, messages originate only from prior states.
ch=0
for x in product((0,1),repeat=2):
    good=[]
    for u in product((0,1),repeat=4):
        R=[u[:2],u[2:]] # first pair in each node
        for v in product((0,1),repeat=4):
            S=[v[:2],v[2:]]
            ch+=1
            if any(R[j]!=(x[j],x[1-j]) for j in range(2)):continue
            O=[a^b for a,b in R]
            if any(S[j]!=(O[j],O[1-j]) for j in range(2)):continue
            good.append((u,v))
    assert len(good)==1
print(rows,offsets,dist,gate,ch)
```

Output:
```
18032 300855 720 5460 1024
```

Respectively: exhaustive row schedules for binary/ternary small rows; signed interleaved offset checks; deterministic seeded small distributed paired-table trials; exhaustive bit comparator/carry pairs; candidate channel transcripts checked across two-node inputs. All assertions passed, exact discrete arithmetic. The tests do not execute Lean or build arbitrary source circuits.

## 8. Status and next obligation

Established the mathematical content of Shellsort, Sort and the Local channel/sum interfaces with stronger explicit read and abstract gate budgets for the sorting part. Retain unresolved obligations: complete fixed-level evaluator predicates and code widths; PatchEvaluation patch-table bijection and bounded ports, NodeSurface circuit-to-graph construction and quantified diagonal scale; the geometric approximation/first-minima dependency from 041. No Lean/lake executable, no kernel validation. Historical baseline unchanged. No non-tree seed, ERH or BSD proof or decisive global gap established.
