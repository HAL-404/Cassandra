# Audit 117 — Tiled deterministic traces and public plan bounds

2026-12-27 (America/Chicago). Continuation of 116, not a BSD proof. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-27.md (85caea676dd67f1be51d0deb8c1cb06db443829f), complete audit 116 (ec59ea43df36c17225a5bcd455c98ae6035198ce), and prior 018–020. Starting private main 6dcf7bc9edee5f0ce15c4a0e95309213e3f573ee.

## Sources and boundaries

Candidate [AR], Arithmetic tensor geometry, pinned [OpenAI/math revision 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read 2726–2761 (RAM model and chronological trace), compressor 2935–2989, 5345–5409 (target), 5410–5500 (subsequent allocation). Rehashed uploaded BSD manuscript: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; introduction printed p.11 refers to arithmetic tensor geometry [66, Theorem 5.8], [67]. This does not establish the candidate's structural width assumptions.

Historical references (before 2026-12-19 baseline, not new proof claims):
- K. E. Batcher, *Sorting networks and their applications*, AFIPS Spring Joint Computer Conference 1968, pp.307–314, DOI https://doi.org/10.1145/1468075.1468121. Indexed scan p.309, Fig.6, and Appendix B reference checked at https://scispace.com/pdf/sorting-networks-and-their-applications-1rtii9aveu.pdf#page=3: opposite-half compare/split, recursive merging of two monotone lists, and p layers for length 2^p. The exact XOR schedule and distributed uniqueness proof below are independent reconstructions.
- Y. Gurevich and S. Shelah, *Nearly Linear Time*, LNCS 363 (1989), 108–118, §3 Theorem 2 proof, https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf#page=6. Verified the chronological transition check followed by address/time sorting and first/last value consistency. Its stated conclusion concerns decision languages, not preservation of signed path counts, nor tile budgets. Historical baseline unchanged.

Prior 018 proves abstract canonical extension; 019 proves small-sort lifting by columnsort; 020 proves abstract chronological consistency and XOR *small packet* indices. This run supplies the larger side-trace tile realization, comparator correctness, mandatory message binding, closed-form communication counts, and separate issued-plan checks. No duplication of those earlier abstract proofs.

## 1. Fixed XOR sorting and full-record uniqueness

Let L=2^a rows, t=2^b rows per tile, J=L/t, with a>=b>=0. Each row has a fixed chronological ID i, address, before/after word, read/write/idle flag and any required serialized processor state; use a constant number of O(h)-bit words per microstep as in AR 2726–2761. Split a multiaccess instruction into a canonical fixed sequence of microsteps (including fetch); any no-access or termination slots have unique padding. Use initial writes in prescribed slots from all supplied input words, starting memory at zero. A sentinel for a no-access row may instead have an explicit idle flag, fixed payload and unique ID; sort sentinels after actual access records and check their padding. Do not allow an idle row to introduce a fake active memory event.

Order genuine full records by the key (address, chronological ID), and sentinels by their fixed IDs and flag. Keys are total and distinct once the input record IDs are verified against chronological slots. A comparator exchanges *entire* records according to these keys; no guessing permutations of equal keys. For p=1,...,a, let k=2^p and run layers with stride j=2^(p-1),...,1. At each layer compare i with i XOR j, sending the smaller record to i exactly when [(i AND k)=0] agrees with [(i AND j)=0]. This is the recursive bitonic network: length-k blocks merge the ascending/descending sequence made by the prior stages, with alternating ascending and descending block outputs (last stage ascending).

Independent proof of merge correctness: for any threshold, encode records on the two sides of the threshold by 0,1; the encoding commutes with min/max. A bitonic threshold circle of length 2n consists of one cyclic run of ones of length r and complementary zeros. If r<=n, antipodal pairs cannot both be one, so the min half is all zero and max half contains a contiguous cyclic run on the n-cycle (projection modulo n). If r>=n, apply the same argument to the zeros: the max half is all one and the min half is cyclic bitonic. Thus both halves are bitonic and every value in the first is <= every value in the second, for each threshold. Recursion sorts each half. Descending order follows by reversing min/max. For ordinary ordered records, if the comparison outputs had an inversion, a threshold between the inverted keys would exhibit a binary inversion, contradiction. The p-th block merge has p parallel layers, so total a(a+1)/2. This proves the fixed schedule, not the efficiency of constructing the entire tensor network.

## 2. Tile certificate and exact accepting count (new pointwise realization)

For each tile q, store a chronological record vector X_q^0 and its guessed or computed vectors X_q^l just after every sort layer l. Enforce the initial vector against the tile's chronological rows. For i=qt+s, 0<=s<t, exactly:
- j<t: partner remains in tile q at offset s XOR j;
- j>=t: partner tile is q XOR (j/t), offset s unchanged.

In a crossing layer use *two directed* messages for each paired tile pair, one in each direction, each carrying the sender's entire previous-stage vector in offset order. For every q enforce the outgoing message equals X_q^(l-1), and check each entry of X_q^l from its own previous entry and the incoming partner entry using the public comparator orientation. For a local layer use entries of its own previous vector. The received vector is the very same contracted message variable that was checked at the sender. No local task may independently choose a second copy; if it stores a copy, equality to that variable is checked.

Also check chronological transitions inside tiles, and at boundaries use a fixed shared end-state message (one O(h)-bit serialized processor boundary state; for constant-many words as above) whose two endpoints are checked by adjacent chronological tiles. Initial state and terminal acceptance/sign are pinned. For final sorted rows, check each first occurrence has zero before value; at subsequent same-address occurrences before equals preceding after. Exchange the final first or last full record with adjacent sorted-position tiles to perform this check across their boundary. A missing address-chain link at a tile boundary would permit a forged read of a previously written location; checking only within tiles is insufficient. Check active reads are unchanged and bind local event types and data to deterministic transition rules. Every state, record, unused field, guess delimiter, timestamp and output pad has one canonical encoding. The computational model must have fixed-width microstep rows; large memory remains in checked access records, not in the boundary state.

Proof of uniqueness and soundness in the distributed construction: fix valid label pair (d,theta) with canonical guesses; fixed public plan and supplied input including u,j0,Y. Local state and memory-consistency conditions together imply an actual chronological run by the induction in 020. To justify that induction here, note the final sorted records *must* be the sorted permutation of the chronological records: induct over sort layers using source-bound messages, not over the possibly cyclic graph of whole tiles. Once X^0 is given, every outgoing vector and X^l has a unique value, even if two tiles exchange vectors in the same layer. The sorted address chain including crossings fixes all previous values in chronological order. Conversely the actual deterministic run forces all states, rows, and layer vectors, then all boundary messages, with canonical padding; no choices beyond the labeled pair remain. It passes iff its actual sign is positive, accepts, and computes the specified exponent/outputs. A rejected pair has no accepting trace. This supplies an exact tiled-certificate realization of the uniqueness condition of 116 for any deterministic bounded controller with the stipulated access model and fixed public layout.

Dense output reading: use fixed trailing rows for every required output slot, grouped into dense bundle intervals and designated control-bit slots; if a variable logical length is permitted, fixed-width encoding forces zero for unused trailing slots. The sender checks each read against the actual memory word and sends exactly its designated bit(s), no unconstrained copies. All unused main pins not delivered by the side trace are locally pinned zero. The public plan specifies recipient and location for each interval/bit independently of the actual d,theta values (main graph pin locations and compressor interval assignments from the fixed setting). The side computes the values, not the layout of its own witness. Thus every labeled pair produces one witness with these exact outputs, and matching them to each accepting main path preserves the repeated-label multiplicity of 026/116. Positive side-trace sign introduces no negative factor. This does not show that arbitrary guessed layouts or an unspecified controller have unique traces.

Counterexamples to weakened protocols: an unbound sort message lets a receiving tile compare a fictitious record rather than the sent record. A sorted list alone need not be a permutation of its source. An unchecked idle bit multiplies an accepted contribution by two. Distinct d,theta that produce equal output must still yield distinct witnesses; deduplication changes signed sums. These are not counterexamples to AR's stated requirements; they explain why every binding is essential.

## 3. Closed-form traffic and interval splitting

At a stage p, crossing layers are those with exponent log2 j>=b, giving max(0,p-b) crossing layers. Sum over p:
    R_cross=(a-b)(a-b+1)/2.
Each crossing layer has J/2 unordered tile pairs and J directed messages of exactly t*r_record bits. Thus total sorting traffic counted once per shared message is L*r_record*R_cross (not twice that count); incident bit volume per tile is 2t*r_record*R_cross. With r_record=O(h), a=O(h), bounds are O(L h^3) and O(t h^3). The chronological and final sorted adjacent-boundary messages cost O(Jh) bits total and O(h) incident per tile. Each tile stores/checks O(t a^2) records and executes O(t a^2) comparisons plus O(t) transition and final checks, each a basic polynomial in h as AR specifies. A fixed layered certificate therefore uses t h^O(1) local work including writing and reading messages/headers. This count does not depend on finding a successful witness. If stage vectors are locally computed rather than guessed, the same messages and checks suffice.

For dense output stream partitioned into I nonempty intervals and split by J' nonempty pieces cut at tile boundaries, the refinement has <= I+J'-1 pieces: there are at most (I-1)+(J'-1) distinct interior cuts. In particular if dense trailing rows are contiguous, J'<=J. Multiple dense blocks are also safe when their cuts are included among the I boundaries and no extra sparse positions are interspersed; arrange a separate designated-control block with one slot per meaningful control bit. Tag each piece by its fixed interval/offset and destination. Sparse control bits delivered separately cost one port each; zero-filled positions never occupy trailing-read rows. This is the required output-order assumption, not a bound for arbitrary interleaved variable-length layouts. The main graph has <=4S open bits in Q-intervals, so I<=4S/Q (count each nonempty dense interval once, ignoring unused pins as prescribed). Controls <= (e/Q)polylog h by 115. Every delivered bit uses one output message; traffic equals actual dense and sparse output bit length, not message count times padded H. Header overhead O(h) per piece is counted in the plan and work budget separately.

## 4. Publicly issued-plan estimates (conditional on compressor)

Let V=2^h, e=V^(1+o(1)), H=h^K, S=H ceil(e h^(2eps)/H), s=S/H, D=e h^(-K+c), B=e h^(-K+10c), m=e h^(-K+20c). Use AR's order 0<eps<a_const/10, 0<a_const<.001, basic exponents c chosen to dominate fixed overheads, K>100c, A fixed afterward. Distinguish a=log2 L in section 1 from the source small constant a_const. The compressor's local/global setting and plan bound is an assumption here, including caps for publicly accepted settings even if tasks later reject. Use 116's strict slack for advice and description.

Take fixed row budget L=2^ceil(log2(C m h^b0)) for a basic exponent b0 covering side computation, all input writes and output reads, then enlarge by a constant if necessary for canonical slack. For large h this is >=t=2^floor(.4h); L=V^(1+o(1)), a=O(h); J=L/t <= 2 V^(.6+o(1)) < V^.7. No plan generation scans L rows: for tile q and each of O(h^2) layers its partner, orientation, and ranges follow from constant-many bit tests of q, s, stride and public parameters. Store one header and directed-message descriptor per tile/layer, not one per payload bit. Initialization constants are distributed by their chronological ranges; the same entire Y must not be copied into every tile header. Total fixed initialization data O(D+h^2+O(h)+V^o(1)), plus J h^O(1) instructions/ports. Whole plan descriptions and generation consume
    s h^O(1) + V^o(1) + J h^O(1)
      + (4S/Q + J + (e/Q)polylog h) h^O(1)
    <= D h^O(1).
Indeed J=V^(.6+o(1))=o(D), S/Q=(S/H)U0<=s h^.05, e/Q<=e h^(-K+.05), and s=O(e h^(-K+2eps)). Public selector itself contains the compressor setting (including j0 and canonical exponent), length s h^b+V^o(1)<=D when c>b+2eps, not the entire expanded plan or private trace. No assumption that reading long bit arrays is a one-step operation. Headers and per-piece generation use basic h^O(1) overhead. Existence of common dictionary/advice is conditional; addressing a provided dictionary of V^o(1) bits fits an O(h)-bit address word, but arbitrary generation of it is not shown cheap.

Main messages <= X_*+S h^(-.01). By 116, X_*<=lambda/256, lambda=sigma e. Since 2eps<.01, S h^(-.01)/lambda=O_sigma(h^(2eps-.01)) ->0; eventually the sum is strictly <lambda/128. Tile sorting and boundaries plus output traffic <= L h^O(1)=m h^O(1)=o(lambda), taking K>100c with c dominating the finite basic exponent products. Thus tile and connections add <lambda/128 eventually, total <lambda/64. This is an unsigned traffic bound, not weighted by signs or only measured on successful witnesses. Per tile t h^O(1) <= V^(.4+o(1)) < V^.5; per main task H h^O(1) =V^o(1) <V^.5. Aggregate cap S h^O(1)+J t h^O(1)=S h^O(1) because m h^O(1)=o(e) and S>=e. Reading incident messages counts both endpoints, a constant factor already included. Explicit caps and all port lengths must be fixed on validity checking, before task values are known; overlong public headers/invalid interval assignments rejected before issuing plans. These deductions establish the scope of AR 5388–5409 under its earlier structural bounds, not the existence of the complete compressor.

## 5. Exact reproducible tests

Python 3 standard library, seed 117. ASCII finite toy records only; no external cryptographic targets or implementation of the entire RAM/tensor machine. The comparator implementation compares complete records lexicographically (the tests use unique IDs, so payload tie-breaking is immaterial). Certificate checker verifies the sender and every output in each layer; toy trace fixes after-value fields, exhausts candidate before values, derives states and verifies chronology and sorted chains. It does not exhaust all possible machine states or graph plans. No Lean kernel run.

```python
from itertools import product, combinations
from random import Random
rng=Random(117)

def layers(a):
    for p in range(1,a+1):
        for j in range(p-1,-1,-1):
            yield 1<<p,1<<j

def tiled_sort(A,b):
    L=len(A);a=L.bit_length()-1;t=1<<b;J=L//t
    assert 1<<a==L and b<=a
    X=[list(A[i:i+t]) for i in range(0,L,t)]
    cert=[];cross=0
    for k,j in layers(a):
        msgs={p:tuple(X[p]) for p in range(J)} if j>=t else {}
        if msgs:cross+=1
        Y=[]
        for p in range(J):
            row=[]
            for s in range(t):
                i=p*t+s;v=X[p][s]
                q=(i^j)//t;u=(i^j)%t
                if j<t:
                    assert q==p
                    w=X[q][u]
                else:
                    assert q==p^(j//t) and u==s
                    w=msgs[q][s]
                take_min=((i&k)==0)==((i&j)==0)
                row.append((min if take_min else max)(v,w))
            Y.append(row)
        cert.append((msgs,[tuple(row) for row in Y]))
        X=Y
    assert cross==(a-b)*(a-b+1)//2
    return [v for row in X for v in row],cert

def valid(A,b,cert):
    L=len(A);a=L.bit_length()-1;t=1<<b;J=L//t
    X=[tuple(A[i:i+t]) for i in range(0,L,t)]
    assert len(cert)==a*(a+1)//2
    for (k,j),(msgs,Y) in zip(layers(a),cert):
        if j>=t:
            if set(msgs)!=set(range(J)):return False
            if any(msgs[p]!=X[p] for p in range(J)):return False
        elif msgs:return False
        for p in range(J):
            for s in range(t):
                i=p*t+s;q,u=divmod(i^j,t)
                w=(msgs[q] if j>=t else X[q])[u]
                val=(min if (((i&k)==0)==((i&j)==0)) else max)(X[p][s],w)
                if Y[p][s]!=val:return False
        X=Y
    return True

binary=tagged=0
for a in range(4):
    for A in product(range(2),repeat=1<<a):
        for b in range(a+1):
            B,C=tiled_sort(A,b)
            assert B==sorted(A) and valid(A,b,C)
            binary+=1
for a in range(1,8):
    for _ in range(40):
        A=[(rng.randrange(4),i,rng.randrange(256)) for i in range(1<<a)]
        for b in range(a+1):
            B,C=tiled_sort(A,b)
            assert B==sorted(A) and valid(A,b,C)
            tagged+=1
# Check message tampering (each transmitted record) and staged-output tampering.
A=[(rng.randrange(4),i,rng.randrange(256)) for i in range(16)]
mut=0
for b in range(5):
    B,C=tiled_sort(A,b)
    for z,(msgs,Y) in enumerate(C):
        for p in msgs:
            for s in range(1<<b):
                Z=dict(msgs);row=list(Z[p]);v=row[s]
                row[s]=(v[0],v[1],v[2]^1);Z[p]=tuple(row)
                bad=C[:];bad[z]=(Z,Y)
                assert not valid(A,b,bad);mut+=1
        for p in range(len(Y)):
            for s in range(1<<b):
                Z=Y[:];row=list(Z[p]);v=row[s]
                row[s]=(v[0],v[1],v[2]^1);Z[p]=tuple(row)
                bad=C[:];bad[z]=(msgs,Z)
                assert not valid(A,b,bad);mut+=1
# End-to-end toy chronological labels, fixed initialization, reads, output, idle.
# Two choices give the same output when swapped, but remain separate labels.
def toy(d,theta):
    M=[0,0];records=[];state=0;states=[state]
    for i,(a,write) in enumerate(((0,d),(1,theta),(0,None),(1,None),
                                 (0,d^theta),(0,None),(1,None),(1,None))):
        old=M[a];new=old if write is None else write
        M[a]=new;records.append((a,i,old,new))
        state^=old;states.append(state)
    return records,states,M[0]

def verify_trace(R,S,d,theta,b,expected_out):
    ops=((0,d),(1,theta),(0,None),(1,None),(0,d^theta),(0,None),(1,None),(1,None))
    if len(R)!=8 or len(S)!=9 or S[0]!=0:return False
    for i,(a,w) in enumerate(ops):
        a0,t,x,y=R[i]
        if (a0,t)!=(a,i) or y!=(x if w is None else w) or S[i+1]!=(S[i]^x):return False
    B,C=tiled_sort(R,b)
    if not valid(R,b,C):return False
    # Compare every final adjacent pair, including intertile boundaries.
    for i,(a,t,x,y) in enumerate(B):
        if x!=(B[i-1][3] if i and B[i-1][0]==a else 0):return False
    return R[5][2]==expected_out
traces=accepted=0
for d,theta in product(range(2),repeat=2):
    R,S,out=toy(d,theta)
    for b in range(4):
        n=0
        for before in product(range(2),repeat=8):
            A=[(a,i,b0,y) for (a,i,_,y),b0 in zip(R,before)]
            state=[0]
            for v in before:state.append(state[-1]^v)
            ok=verify_trace(A,state,d,theta,b,out)
            n+=ok;traces+=1
        assert n==1
        accepted+=n
# Partition overlay: a cut is either an original interval cut or tile cut.
overlay=0
for L in range(1,11):
    for cuts in product(range(2),repeat=L-1):
        x={0,L}|{i+1 for i,v in enumerate(cuts) if v}
        for t in (1,2,4,8):
            y=set(range(0,L,t))|{L}
            assert len(x|y)-1<=len(x)+len(y)-3
            overlay+=1
print(binary,tagged,mut,traces,accepted,overlay)
```

Observed: `1082 1400 1120 4096 16 4092`. 1,082 binary sorting/tile cases, 1,400 tagged full-record cases, 1,120 single-message or output-record corruptions rejected, 4,096 candidate toy chronological traces (16 accepted, exactly one per fixed label and tile-size choice), 4,092 partition-overlay inequalities. All assertions passed, exact finite arithmetic. 16 accepted is a subset, not additional tests.

## 6. Disposition and next obligation

Constructively checked the large-tile side verifier's exact multiplicity under the stated fixed RAM access/encoding constraints, including full-record sorting proof, layer-wise sender binding, and explicit crossing/traffic formulas. Conditional resource estimates meet public caps. Not an independent verification of all low-level machine code, structural compressor, dictionary construction, or the candidate's geometric assumptions. Next AR 5410–5478: rail-interval reassignment, per-factor incident-bit bounds, packing/padding by ordered factor pair, exact shared-message witness count, and controller/factor budget slack; compare 026 for the previously proved abstract balancing estimate. Further verify self-parameter instantiation only after these construction obligations. Rational modular-plane existence, full structural-width/signed contraction, AR seed, SA, ERH and BSD independently unestablished. No decisive global gap found.
