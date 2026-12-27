# 122 — Precision-independent corrected buffers and total false-trace processing
Date: 2026-12-27 (Central). Continuation of 121/120, separate BSD pure-mathematics track.

## Source control and scope
Private HAL-404/Cassandra HEAD 669746402199c43b9e033aaa50c5b883822b38cd. Read charter, current log through 121 (blob 4de5c5febc63a68ba9c0097196059af15944a633), audits 121, 120, 021–023 and comparator 016 (wire-template code lemma). [AR] candidate *Arithmetic tensor geometry*, December 11, 2026, [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4653), blob 0a77d073455e0aad605714aed0fc009598b633a6. Inspected AR 1333–1435 (templates), 2727–2865 (signed RAM and substitution), 4113–4250 (columns/core/routes), 4390–4418 (target statement), 4447–4495, 4514–4555, 4594–4669 (fixed steps, correction widths), 4703–4776 (physical calls and cut count). Rehashed uploaded BSD manuscript directly and reread opening rank claim: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 unchanged.

Historical dependency checks (separate from candidate track): K. E. Batcher, *Sorting networks and their applications*, AFIPS 32 (1968), 307–314, [author-hosted original](https://www.cs.kent.edu/~batcher/sort.pdf), pp. 309–310, compare-exchange merge network and fixed comparator count; Y. Gurevich and S. Shelah, *Nearly Linear Time*, in Logic at Botik '89, LNCS 363 (1989), 108–118, [original paper](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf), §3 Theorem 2 and proof: guess local trace, sort by address then time, scan for previous writes. Their theorem is a computational time/acceptance result; it does not prove AR's path multiplicity, precision-independent payload or signed tensor cost. Historical baseline unchanged. Scope is to construct an alternative local encoding that makes the buffer claim explicit, not to reproduce all verified parts of 016/023.

## 1. Template packing: charge selection bits, not digit heights
Use p for number of copies of a motif X; AR 4487 calls b=q p the width per demand in a block, where q>=1 is an integer fixed by the finite geometric menu *before accuracy*. Let Q_X be the total number of binary wire legs at points of one copy of X (twice the count of wires), and S_max the maximum number of binary supply legs of any alternative; both are structural constants of the finite menu. The statement of AR 1344–1363 (conditional on modular comparison; derivation in 016) supplies ordinary terms as restrictions of products of <=p alternatives and high/low corrections as scaled simple tensors. Per block, digit-map boundary variables therefore have at most (Q_X+S_max)p bits, even when cutting both ends of all replaced wires and independently guessing all supply ends. The output coordinate labels are Q_X p bits, included in this charge. No internal matrix-entry expansion index is necessary: each chosen ternary matrix entry is a deterministic signed table of its input/output bits.

For a corrected coefficient, with magnitudes/divisibility and denominator from AR 1400–1411, relative digit offset e lies in [0,Mp] for either correction. A dense potential code consists of (output coordinate j, relative digit e). There are D_X^p(Mp+1)<=2^(Mp) codes for suitably large p by the lemma, independently of accuracy. The sign and enabled bit of each digit are precomputed in the table; zero digit codes reject. The actual exponent is c_H p+e or -(c_L+M)p+e, a deterministic function of code and chosen rates. It is invalid to charge all discarded planes or to guess the exponent independently. This is the same count as 016, now used to give a concrete physical certificate. Different listed ordinary terms remain distinct even if their matrices coincide; no cancellation or deduplication may reduce label multiplicity.

Let L_ord=ceil(log_2(max(1,#ordinary terms)))+2, L_corr=Mp+2 (type prefix). The prefix distinguishes ordinary, high, low and an unused/reject value. Actual ordinary code has length <=ρ b+2 after choosing the template ordinary rate, and both correction widths <=Mp+2. One universal *physical* buffer of length max(L_ord,L_corr) <= (M+3)p <= (M+3)b suffices for a code; force unused suffix to zero. This bound is structural; the choice of p, exact table contents and evaluation cost may depend on c_L,c_H,ρ. Do not transmit the full padded buffer on every core-tree link: transmit only the active prefix dictated by its type; otherwise ordinary short-code length needed for geometric decrease is lost. Inactive supply/padding positions are forced zero, with a deterministic test, and are not independently counted as valid assignments. For a structural upper bound even charging every physical bit is safe.

A finite local decoder, including signed digit tables and bounded index tests, can be made a deterministic Boolean circuit by exhaustive truth table lookup; cost for a block can be enormous as a function of p,c but is a constant for fixed precision and fixed template. No claim of efficient template advice generation. Importantly each term is addressed by one binary string and has exactly one extension to all decoder bits or is rejected. A negative answer is one sign, not two paths. Ordinary restrictions use separate actual internal supply bits; do not try to deterministically solve general tensor contraction.

## 2. Explicit structural local buffer coefficient (conditional geometry)
At fixed structural parameters let Δ bound degree of core/probe graph throughout the finitely many steps, L be a bound on hop radius of local balls and on prescribed data/core routes (AR 4199–4222: data paths length N in hops; signed tile pair route at most two hops), and D_* bound the number of rounds, including the fixed meshes and capped restoration/clip passes. D_* may enlarge D_0 for the bookkeeping only. All three are chosen independently of precision by the source's local geometry/potential assumptions (audit 023). Put K_L=1+Δ+...+Δ^(2L+2). A point or incident link is in at most K_L relevant radius-L ball neighborhoods; a route/tree contained in such a ball can affect only points within that bound. A ball has at most K_L points, so at most K_L^2 pair occurrences up to a further structural multiplicity of data/signed tile occurrences. Per-point direct routes also have bounded incidence: each active tile has distinct input/output within its stage, every data path uses a tile once per stage, each tile carries 2k signed pairs, and paths have fixed N. Hence there is a structural J_0 covering the number of direct-route uses per point per pass and a structural L_0 bounding the number of distinct core/probe incident slots. This reasoning is for legal tag layouts; physical hardware uses fixed slots, as in AR 4155–4160, and rejects addresses crossing their allocation.

For a selected root in one replacement pass of a motif with width b, repeat J=floor(αw/b) times as in AR 4549. Thus Jb<=αw for every histogram, even if every block is a correction. Take C_0=max over the finite motif menu of Q_X+S_max+2(M+3)+4, enlarged by the fixed number of tree copies and boundary checks per block; all these parameters depend only on the geometric menu and its arity, not the accuracy. The freely guessed local endpoint, code, and padding budget associated with all J blocks is <=C_0 Jb<=C_0 αw. In an implementation with one allocation for each possibly selected motif at a root, multiply by the fixed number of geometric motifs t_0 (not by the precision-dependent number of terms in the template!). A point belongs to at most K_L neighborhoods; so all root-associated buffers for all D_* passes can be physically reserved using <=D_* K_L t_0 C_0 max(1,α)w bits at a point. Taking ceilings is harmless: for fixed precision, w>=b eventually; e.g. ceil(const*w/b)*b<=(const+1)w. Correction rates can only shift exponents or fixed code table choice, not this coefficient. In addition, the fixed clipped demands, direct routes, catalyst reserve, initial/final words and outstanding-width arrays require <=C_D w bits per point per bookkeeping pass under AR 4521–4528, 4541–4555, 4632–4637: each direct route has capped O(w) width per occurrence and bounded overlap; each local supply contribution is covered by the previous estimate. One can overcharge all endpoints independently, so zero-length links are handled by structural capacities, not weighted-length bounds. Sum with a structural C_D including J_0/L_0, the fixed demand cap and reserve width.

A sufficient physical payload ceiling is
    C_buf w,   C_buf=ceil(D_* [K_L t_0 C_0 max(1,α)+ C_D])+1.
This is symbolic, not a numerical value extracted from the manuscript. For legal settings it follows from the stated finite menu, width cap, fixed schedule, bounded route overlap and template lemma. For malformed settings it is an enforced *hardware length*, never an allocation calculated by trusting the settings. Allocate fixed slots per possible local role, use fixed-width buffers for each pass, and reject any overflow. For an illegal code or offset, either reject on the relevant deterministic comparison or compute a fixed zero fallback with the reject bit. An index claiming an arbitrarily large list cannot cause the circuit to allocate more freely guessed bits. This repairs the logical gap in deducing the count from merely a legal weighted-length bound. The proof requires fixed physical point/role slots and bounded overlap under the legal layout; it does not prove the geometric potential or correctness of the supplied tag layout or advice.

## 3. Fixed histogram bundles without hidden choices (constructive local lemma)
For each root/step choose the ordered block codes within the physical bound in Section 2. Compute the type of each block by decoding its fixed physical slot; obtain its active code length, supply widths, output maps and scalar exponent from the finite fixed template, not from unconstrained record fields. Use deterministic prefix sums of active lengths to compute packed offsets, with guards for the fixed slot capacity; check the resulting histogram and totals against the proposed history. This needs only O(log w)=O(log g) bits per local offset, because w=ceil(g^(1+κ)). Per-bit source/destination addresses must be *computed*, not guessed as O(w log g) auxiliary free bits. At local level use the fixed reserved output positions associated with each role; metadata across roles consists of bounded lists of offsets and O(g)-bit point/route descriptors (AR 4648–4651). Table lookup gives O_c(1) cost per physical block; ordered code choices have exactly one canonical padded representation. Repeated identical blocks are distinguished by slot order.

Here is a deterministic packed scatter circuit that remains total even if all verification calls were removed. It takes at most B<=C_buf w source items (payload bits) and per-item deterministic metadata declaring target local slot or inactive; valid targets in [0,B'-1], B'<=C_buf w; route requests checked against fixed role bounds. Out-of-range addresses cause rejection. Sort real records by target index, and adjoin one target-marker record for every position, also sorting by (target, kind). Check that each real item has a matching marker and that no marker receives more than one real item unless it was a designated expanded fanout; realize allowed fanout by explicitly and deterministically copying a source bit into distinct destination requests. A fixed scan fills empty target positions by zero (or rejects if an occupied slot was expected); re-sort marker records / dummy records by kind and index to output exactly the entire fixed target array. This computes the scatter for a partial injective local route and has one deterministic gate extension, including on invalid data (then the final reject bit forces coefficient zero). For a full permutation this reduces to testing a sorted permutation of destinations. A malformed input that is within all legal capacities may still pass once a call is removed; this is allowed in an unsigned overcount, not in the uncut exact tensor. At most O(w) records, O(log g) bits each, bitonic sort comparators O(w log²w) of cost O(log g), so O(w log³g) gates, plus deterministic O_c(w polylog g) prefix scans/decoder/replication. Fixed metadata from a trace can be false but no new record bits are guessed in this *local* circuit. Treat all metadata that actually crosses a cut call as part of the designated cut/control inputs instead.

For a valid uncut trace, equality checks on transported words and corresponding endpoint codes, including pad-zero tests and exact histogram, identify its original ordered term and internal supply assignment uniquely. Conversely any such term/assignment extends once through local deterministic processing; guessing both ends of an equality creates no multiplicity after enforcing equality. Signed weights and scalar exponents are unchanged. The bounded scatter is a local alternative realization, not a proof that globally required metadata can be produced, routed and checked with the claimed smaller-call budget. A naive alternative of guessing each per-bit destination as an independent address would cost Θ(w log w) guessed bits; dividing by w does not give a structural constant. Leaving inactive code or supply slots free similarly gives spurious multiplicity 2^j for j unused bits. Neither shortcut is permitted.

## 4. All-calls-cut count, with explicit separation of remaining premises
There are <=C_P n fixed points per parent by the source layout, hence <=C_P C_buf R payload bits, R=nw. Write N_c<=C_N R. External parent tag/word/catalyst incidences number n(2w+g)+2N_c <=(3+2C_N)R for g<=w. First children with total physical volume <=C_F mR in a cell need at most 4C_F mR freed incidence labels: for an individual child n'(2w'+g')+1<=4n'w' (w'>=g', n'w'>=1). Count both endpoints if they really become independent, increasing C_F by a fixed factor if needed. This count includes disabled children; enabled-only count is invalid. Delayed call volume and the rest of its control trace circuitry are o_c(mR) by AR 4755–4764; independently guessed control fields and artificial traces use O_c(mn g polylog g)=o_c(mR) as g^(κ) dominates every fixed polylog g. For fixed c, the latter estimates are uniform on (log h)^2<=g<=h, so all such overhead together is <=mR eventually, including false traces. Give every trace record bit and every delayed-call incidence its own counted free label, regardless of whether the record is consistent. Given these bits and the fixed payloads, the local scatter/mux/decoder/padding/checking gates above are deterministic, extending at most once. With cut/glue injection from 120, a sufficient structural coefficient per cell is
    B = C_P C_buf + 3 + 2 C_N + 4 C_F + 1,
enlarged by fixed factors for any remaining physical switch slot endpoints not included in C_buf or C_F. No requirement that a cut-call trace be authentic. This yields <=2^(BmR) nonzero assignments before scalar weights, conditional on structural configuration capacities and the stated small control volume. For internal selected-wire cuts in AR 4660–4663, charge their two ends inside the per-block Q_X/S_max budget, again allowing independent assignments. Then one can choose the digit lemma path parameter >=B, plus max multiplicity rate, before setting numerical precision c_L,c_H; thresholds but not B may depend on precision. The numerical two-error conclusion remains the one proved conditionally in 016/023; no new error term arises from canonical deterministic packing.

This closes the *local encoding/length* implication missing in 120–121: it gives an explicit coefficient and a total bounded circuit method, which removes the need to assume that forged traces are uniquely correct or that exponent magnitude controls selector count. It does not establish the global existence of the specified physical first-child slots, a globally valid O_c(n polylog g)-word control computation with fixed advice, or exact uncut trace checking across those slots. In particular the fixed candidate sets for compaction (AR 4710–4722) and delayed sort volume/uniqueness (4730–4764) must be shown jointly for the actual legal local histories; they remain separate source assertions with partial arithmetic checks in 023. A bounded circuit that rejects every trace would trivially meet the count but would not preserve the original tensor. We do not use such a shortcut.

## 5. Reproducible synthetic exact checks
Python 3 standard library. Check dyadic sparse coordinate expansion with a fixed relative digit budget at varying precision, ordered variable-width codes and canonical padding/histogram multiplicity, and exhaustive small full scatter maps over malformed offsets. Tests model only the local encoding, not the actual geometric template existence or global route compiler. No cryptographic targets, no floating point and no Lean run.
```python
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import factorial,prod
rng=Random(122)
# Coordinate correction expansion; unique term labels, signs from fixed table.
M=5; D=4; entries=terms=0
for m in range(1,5):
    cap=M*m
    assert D**m*(cap+1)<=2**(M*m)
    for c in (1,3,12,25):
        for high in (False,True):
            for j in range(D**m):
                x=rng.randint(-2**cap,2**cap)
                if not high: # low error may have magnitude at most 2^-cm.
                    a=F(x,2**((c+M)*m)); base=-(c+M)*m
                else:
                    a=F(x)*F(2)**(c*m); base=c*m
                got=F(0)
                for digit in range(cap+1):
                    if (abs(x)>>digit)&1:
                        code=j*(cap+1)+digit
                        assert code<2**(M*m)
                        coord,rel=divmod(code,cap+1)
                        assert coord==j and rel==digit
                        exponent=base+rel
                        assert (c*m<=exponent<=(c+M)*m) if high else (-(c+M)*m<=exponent<=-c*m)
                        got+=(1 if x>0 else -1)*F(2)**exponent
                        terms+=1
                assert got==a
                entries+=1
# Ordinary code uses 2 bits; long correction uses 4, physical pad to 4.
symbols=['00','01']+['10'+format(j,'02b') for j in range(4)]+['11'+format(j,'02b') for j in range(4)]
def cls(s): return 'A' if s[0]=='0' else s[:2]
def decode(s,k):
    out=[]; i=0
    for _ in range(k):
        if i>=len(s): return None
        size=2 if s[i]=='0' else 4
        if i+size>len(s): return None
        out.append(s[i:i+size]); i+=size
    return tuple(out) if i==len(s) else None
words=histchecks=badpads=0
for k in range(1,5):
    counts=Counter()
    for word in product(symbols,repeat=k):
        h=tuple(sum(cls(s)==c for s in word) for c in ('A','10','11'))
        payload=''.join(word)
        assert decode(payload,k)==word
        assert len(payload)==2*h[0]+4*(h[1]+h[2])
        fixed=payload.ljust(4*k,'0')
        assert decode(fixed[:len(payload)],k)==word and all(v=='0' for v in fixed[len(payload):])
        if len(payload)<4*k:
            bad=fixed[:-1]+'1'
            assert any(v!='0' for v in bad[len(payload):])
            badpads+=1
        counts[h]+=1;words+=1
    for h,n in counts.items():
        want=factorial(k)//prod(factorial(v) for v in h)*2**h[0]*4**(h[1]+h[2])
        assert n==want;histchecks+=1
# Total bounded scatter: reject malformed trace destinations deterministically.
def scatter(bits,addr):
    n=len(bits)
    if any(i<0 or i>=n for i in addr):return None
    records=sorted(zip(addr,bits))
    if [i for i,_ in records]!=list(range(n)):return None
    return tuple(v for _,v in records)
cases=valid=rejects=0
for n in range(1,5):
    for addr in product(range(-1,n+1),repeat=n):
        for bits in product(range(2),repeat=n):
            result=scatter(bits,addr)
            if set(addr)==set(range(n)):
                assert result==tuple(bits[addr.index(i)] for i in range(n))
                valid+=1
            else:
                assert result is None;rejects+=1
            cases+=1
    assert factorial(n)*2**n<=2**n*(n+2)**n
print("correction entries",entries,"nonzero digits",terms,"ordered words",words,"histograms",histchecks,"bad pads",badpads,"scatter cases",cases,"valid",valid,"rejected",rejects)
```
Observed: correction entries 2720; nonzero digits 24963 (nested within entries); ordered words 11110; histograms 34; bad pads 6430 (within ordered words); scatter cases 21806, valid 442, rejected 21364. Assertions passed in exact arithmetic.

## 6. Next obligation
Continue AR 4703–4729 with fixed candidate slots, physical versus enabled child capacity and exact paired-end compaction, making the interface to 122's bounded local scatter explicit. Compare 019, 023, 115, 120 first. Then audit AR 4730–4764 delayed-sort uniqueness/volume at the level of the actual fixed trace records. Local buffer encoding now reconstructed conditional on stated geometric/physical/control premises; full accelerator/compressor, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global gap proved.
