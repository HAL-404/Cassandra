# Audit 118 — Canonical paired-rail reassignment, ordered-pair packing and resource slack

2026-12-27 (Central). Continued checkpoint 117 after reading charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (aa84210662edafb319fb7bc75dbb7741d74352b0), audit 117 (ad8bd2346b4a3a1f4f155763916af5c87a21c12d) and audit 026 (717a1668246756c0e6d22aae128080799ad1242a). Starting private main 62c537716149d3aa10431c404b230a9855ffa88a. Pure finite mathematics, no security targets.

## Provenance and exact citation match

[AR], Arithmetic tensor geometry, [pinned OpenAI/math revision 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read 2610–2675 (parameters, basic exponents), 5140–5222 (legal selector/output and elementary factor caps), 5385–5535 (public plans and final allocation/identity); current target 5410–5478. Rehashed uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; introduction p.11 identifies [66, Theorem 5.8], [67] as arithmetic tensor geometry dependencies.

Located the candidate citation OGeometry §16.3 at the same revision: [Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex), blob e69332dc1b12d4c5bc4033b6a38262b9aececb09, 143–185 paired inputs and history, 189–236 programming and multiplicative-bin allocation, 238–278 external pair allocation/setup, 280–291 self-parameter. That source's ticks and line-based allocation are not AR's exact factor quotas: it gives between lower and upper pair-load bounds, not a proof of AR ordered-pair padding or exact reassignments. Thus audit 026's abstract balancing bound and the new lemmas below are needed. Treat both manuscripts as candidate-track dependencies, not baseline results.

Historical source check, separate from candidate files: P. Hall, *On Representatives of Subsets*, J. London Math. Soc. s1-10(1), 26–30 (1935), https://doi.org/10.1112/jlms/s1-10.37.26, publisher record verified. The ordinary distinct-representative question provides context for a matching-based alternative when edges are restricted; no Hall hypothesis is needed for the unrestricted complete surplus-to-deficit transfer used here. No claim of having read the full Hall paper. Historical baseline unchanged.

## 1. Exact reassignment lemma

Let T factors carry labeled indivisible paired intervals of Q rails, for each of k directions. Fix quota p/Q, an integer by AR's admissible parameters. For a fixed direction let r_a denote the current number of rails assigned to factor a; r_a in Q Z, sum_a r_a=Tp. Set surplus s_a=max(r_a-p,0)/Q and deficit d_a=max(p-r_a,0)/Q. Their sums agree by subtraction of the total. Order factors by index, and each interval by its full label. From each surplus factor choose its last s_a intervals in fixed label order; give this ordered list consecutively to each deficit factor in its fixed order, d_a intervals each. All endpoints and the direction/sign labels travel together; the tasks stay at their original factors. This is deterministic, terminates, and each real label occurs exactly once after reassignment, with p rails per factor/direction. A factor is never both donor and recipient within a direction; no relays. The move count is exactly half the sum of absolute deviations divided by Q and is minimal because every surplus interval must move. Record scan and layout work O(kT+kpT/Q) word operations given ordered lists (sort once by labels at basic overhead). No scan of payload rail bit values is needed. Arbitrary assignment is legal because the source allows arbitrary factor labels per interval; if route edges were restricted, this would not follow without a further matching theorem.

For a moved interval from old task factor a to new pin factor b, introduce one new message of length 2Q from b to a carrying the two ordered rail-end vectors. At b require its values equal the two external vectors; at a feed them into the original task's positions. For fixed external rails these message bits are uniquely forced and no scalar factor is introduced. Do not identify the two endpoints against each other. If the moved interval has distinct endpoint values, an equality between those endpoints would be erroneous. Existing rail signs and direction labels are merely transported, not reversed.

Let delta=V^.7, and use the already proved 026 estimate |r_a-p|<=rho p+delta, not a new assumption about random load. Additional *incident* bits at factor a in any direction are exactly 2|r_a-p|, regardless of which concrete intervals move. Summing directions gives at most 2k(rho p+delta). Write lambda=sigma TP, p/P a fixed dyadic ratio in [1/(128k),1/(64k)], with fixed sigma chosen per AR. Choose rational rho in (0,1] with 2k rho p <= lambda/(32T), e.g. rho<=sigma P/(64kp), possible with parameters independent of h,K,A. Since delta/P=V^(-.3)h^A ->0, also 2k delta<=lambda/(32T) eventually. So new incident bits <=lambda/(16T).

Before reassignment total message length <=lambda/64 by 117, counting each once; incident volume (loops counted twice) <=lambda/32. Apply 026 to the per-task incident coordinate: at each factor old incident load <=(1+rho)lambda/(32T)+delta <=3lambda/(32T) eventually (using delta<=lambda/(32T)). After adding rail transfers, incident load <=5lambda/(32T) <lambda/T. This is stronger than the source's needed bound and exposes the slack. All of these inequalities apply to publicly accepted plans regardless of later task rejection, given their issued caps. No erasure of message endpoints when tasks are colocated; retaining both ends is safe.

## 2. Exact ordered-pair packing lemma

Let a finite directed multigraph of abstract messages, with loops permitted, have lengths l_i in positive integers. Each message has a label and fixed source/receiver factors; zero-length messages may be deleted provided their empty fields are unique. At every ordered factor pair (a,b), concatenate message strings in fixed label order into length M_ab. Pad with exactly r_ab=(-M_ab mod Q) zeros in [0,Q-1]. If empty, M_ab=r_ab=0. Concatenate these padded pair strings in fixed ordered-pair order into a single string w of length
    ell=sum_(a,b)(M_ab+r_ab).
This is a multiple of Q, and
    ell <= M + T^2(Q-1),
where M is total unpadded message length, each shared message counted once. For each factor a, I_a=sum_b(M_ab+M_ba) is unpadded incident length (loop twice). Its padded length satisfies
    I_a' <= I_a + 2T(Q-1).
Moreover sum_a I_a'=2ell exactly. Do not mistake a pair's directed message for two independent shared variables, nor count an a=a pair only once in incident length.

By section 1, I_a<=lambda/T, whence 2M=sum_a I_a<=lambda and M<=lambda/2. T=2^((log2 h)^4)=V^o(1), Q<=H=h^K=V^o(1), so T^2 Q=V^o(1)=o(lambda) and 2TQ=o(lambda/T); here lambda/T=sigma V/h^A=V^(1-o(1)). Hence ell<=lambda, I_a'<=2lambda/T<p_w=16lambda/T eventually. All quantities p_w,lambda divisible by Q for the source's admissible h. For each padded segment give one copy to its sender and one to its receiver; a loop gets both at the same factor, in separate positions. Each segment splits into whole Q-bit intervals. Assign unused zero intervals from outside the first ell slots of each lambda-wide padded copy and the final zero fill (total array length T p_w; two copies of lambda fit because T p_w=16lambda). There are exactly (Tp_w-2ell)/Q such intervals and exactly that many bucket vacancies; deterministic fill by labels delivers p_w/Q intervals per factor. The tail positions are identically zero; pad bits *inside* the first ell are summed with w and must be explicitly checked zero. Neither kind is an extra live variable. No need to scan Tp_w individual bits to plan these assignments, only O(T^2+e/Q+number of ports) records. This proves exact feasibility of the legal nonrail field in AR 5180–5201.

Bijection: for each assignment of the original message variables, concatenating and appending forced zeros constructs a unique w; conversely every w with inside padding zero splits into unique original strings at their prescribed offsets. The two copies of w are already identical by the Z(u) definition, not separately guessed. A self-message is one summation variable, delivered twice. Additional rail-forwarding messages are uniquely fixed by external values and so give exactly one extension. Every accepted local task path retains its original sign, and the product of local signs equals the signed contraction weight. If task subroutines have internal nondeterministic choices, those are retained as original local paths rather than counted as additional packing witnesses. Thus for every fixed exterior input and fixed public plan the packed contraction equals the original signed task contraction, exactly. This is an implementation of the message-fiber criterion in 026, not a reproof of that abstract lemma. It applies independently of whether the signed contraction has positive, negative, or zero value.

Counterexamples: one untested padding bit produces two w extensions of a unit assignment. Counting a one-bit self-loop once in bucket load understates the actual two delivered bits. Splitting the rail's ends separately could violate paired allocation; swapping ordered endpoints changes a general non-symmetric local tensor. Permitting arbitrary interval ordering as an extra guessed selector could multiply paths. Fixed controller choices prevent all four. None is a counterexample to the candidate stated with its required checks.

## 3. Description, work, and exact input budgets

Use previous parameter ledger: e=TP, H=h^K, U0<=h^.05, Q=H/U0, S=H ceil(e h^(2eps)/H), D=e h^(-K+c), B=e h^(-K+10c), m=e h^(-K+20c), P=V/h^A, L_fac=floor(V/h^c0) with c0<c. All basic exponents independent of K,A,precision/capacity ratios, and k is fixed. For multiplicative bins and positive integer resource coordinates <=V^.6 for large h (per-task work <=V^.5 and all header/port/read bits included in that cap at basic polynomial overhead), there are O_rho(h) bins per coordinate. Dimension k+3 (work, k direction counts, incidence, description) is fixed. Hence O_{k,rho}(h^(k+3)) joint bins. Rational ratio 1+rho fixed, powers through O(h) indices have O_rho(h) numerator/denominator bit lengths; compare by integer cross multiplication, enabling exact bins in basic work. Use fixed task-ID tie order. This verifies the actual hypotheses of 026; no need to repeat its proof. Empty bins not materialized across each task; even T times polynomial-in-h overhead is V^o(1) and negligible vs D.

Public plan metadata total <= D h^b0 for finite basic b0 by 117; balance gives O((D/T)h^b0+V^.7) per factor, absorbing 1+rho constant. The number of extra rail-forwarding ports is <=sum of deviations/Q=O_k(P/Q) per factor because p=Theta_k(P) and delta=o(P). For packed messages split at message boundaries and Q-interval boundaries; each new subpiece boundary is either a specified message boundary or a Q boundary. For a factor, across its incident packed strings there are O(original message endpoints + T + I_a'/Q) pieces, hence the balanced endpoint count plus O(P/Q+T). Loops contribute two endpoint pieces. The additive T is negligible and can be included in V^.8; it need not be hidden inside the port count. Each offset, length, and address has O(h) bits (all relevant sizes <=V^O(1)); actual interval permutation record number O(P/Q) per factor because 2kp+p_w=O(P). Code and provided common dictionary V^o(1) bits per factor, included in V^.8. With a basic exponent b1 dominating fixed description overheads, required auxiliary length per factor is at most
    C [(D/T) h^b1 + V^.8 + (P/Q) h^b1].
Ratios to B/T=P h^(-K+10c):
    h^(b1-9c),
    V^(-.2) h^(A+K-10c),
    <= h^(b1+.05-10c).
All ->0 by choosing c>b1+1 first, then K,A fixed. Thus strict o(B/T) room for headers, padded programs, per-factor dictionary and copied initialization constants. Since B/T=o(P) and source chooses constant slab 2kp+p_w<P, the three disjoint pin fields fit. The auxiliary cap includes h^2 program bits; unused auxiliary pins and remaining pins have canonical zero padding.

Per-factor work after balancing, rail transfers, reading/copying actual bits, interpreting programs, and local execution is O((S/T)h^b2+V^.8+P h^b2) for basic b2 covering these operations. Ratio to L_fac tends to zero: S/T=O(P h^(2eps)), P=V/h^A, so polynomial exponents b2+2eps+c0-A and b2+c0-A are negative for A>10c with c>b2+1 and c0<c. Exponential second ratio V^(-.2)h^c0 tends to zero. Rounding floor caps harmless for large h. A 128h-bit RAM word can address fewer than V^4 words as assumed; small words can be interpreted inside a large word with basic overhead. Dictionary access requires the given advice and fixed addressing convention, not a claim of cheaply constructing it. To preserve exact signed multiplicity, per-task execution uses separate zero-initialized memory or task-indexed addresses, with a deterministic read/write layout; no shared uninitialized scratch can introduce a choice.

Controller generation work: plan check/metadata, sorting and balancing task records, O(T^2) pair slots, O(e/Q) intervals including fillers, and emitting <=B actual auxiliary bits are bounded by (D+B)h^b3 for basic b3. T^2=V^o(1)=o(D), e/Q<=e h^(-K+.05)<=D. Writing shared code/dictionary to all T factors costs T V^o(1)=V^o(1), included by strict slack. Ratios D h^b3/m=h^(b3-19c), B h^b3/m=h^(b3-10c) tend to zero. No loop may explicitly write the entire padded e-bit array: emit designated interval records and actual auxiliary bits. The canonical public selector length <=D+O(h)+1=o(m) (branch flag and fixed encoding fields); retain one selector per admitted compressed setting, not one per alternative layout. For the truncated terms exponent j' in [-30E,20E) satisfies |j'|<=100E. Packing ell multiple of Q <=lambda and exact p and p_w bucket counts complete the other legal-output requirements. Identity selector uses j_d=ell=0, a fixed legal allocation, and deterministic per-factor tests of both rail-end values; exact identity tensor with unit multiplicity on equal rails. These bounds exclude arbitrary program self-generation and depend on the actual algorithms having basic exponents fixed before c, K, A, as stipulated. They do not verify the compiler or code length in isolation.

## 4. Finite reproducibility tests

Python standard library, seed 118. Tests abstract labeled rail intervals, ordered directed pair lengths/loops, exact padded encodings and tiny signed contractions. No deployment/security targets, floating point, Lean kernel run or actual full AR machine. Exhaustive redistribution includes T=3,q=3 inventories (all 3^9 owners); random larger packing tests followed by round-trip. Round-trip count corresponds to the same layout cases, not independent cases.

```python
from itertools import product
from collections import Counter, defaultdict
from random import Random
rng=Random(118)
# Each item is one paired rail interval, indexed by its label.
def move(owner,T,q):
    buckets=[[] for _ in range(T)]
    for i,v in enumerate(owner):buckets[v].append(i)
    give=[(a,i) for a in range(T) for i in buckets[a][q:]]
    want=[a for a in range(T) for _ in range(max(0,q-len(buckets[a])))]
    assert len(give)==len(want)
    new=list(owner);moves=[]
    for (a,i),b in zip(give,want):
        assert a!=b and new[i]==a
        new[i]=b;moves.append((a,b,i))
    assert Counter(new)==Counter({a:q for a in range(T)})
    assert len(moves)==sum(abs(len(v)-q) for v in buckets)//2
    inc=Counter(a for a,b,i in moves)+Counter(b for a,b,i in moves)
    assert all(inc[a]==abs(len(buckets[a])-q) for a in range(T))
    assert len({i for a,b,i in moves})==len(moves)
    return new,moves
moves_checked=0
for T,q in ((1,1),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1)):
    for owner in product(range(T),repeat=T*q):
        move(owner,T,q);moves_checked+=1
# Return one packed vector with data and pad positions. Ordered pairs
# including loops get independent fixed segments, empty pair costs zero.
def layout(edges,T,Q):
    groups=defaultdict(list)
    for i,(a,b,n) in enumerate(edges):
        assert n>0;groups[a,b].append((i,n))
    pos={};pads=[];inc=[0]*T;old=[0]*T;ell=0
    for a,b in product(range(T),repeat=2):
        start=ell
        for i,n in groups[a,b]:
            pos[i]=tuple(range(ell,ell+n));ell+=n
            old[a]+=n;old[b]+=n
        pad=(-(ell-start))%Q
        pads.extend(range(ell,ell+pad));ell+=pad
        inc[a]+=ell-start;inc[b]+=ell-start
    assert ell==sum(n for a,b,n in edges)+len(pads)
    assert ell%Q==0 and len(pads)<=T*T*(Q-1)
    assert all(inc[a]-old[a]<=2*T*(Q-1) for a in range(T))
    assert sum(inc)==2*ell
    assert sorted([j for ii in pos.values() for j in ii]+pads)==list(range(ell))
    return pos,pads,ell,inc
layouts=0;roundtrips=0
for T,Q in product((1,2,3,5),(1,2,4,8)):
    for _ in range(200):
        edges=[(rng.randrange(T),rng.randrange(T),rng.randrange(1,9)) for j in range(rng.randrange(12))]
        pos,pads,ell,inc=layout(edges,T,Q)
        vals=[tuple(rng.randrange(2) for j in range(n)) for a,b,n in edges]
        w=[0]*ell
        for i,row in enumerate(vals):
            for j,v in zip(pos[i],row):w[j]=v
        assert all(w[j]==0 for j in pads)
        assert [tuple(w[j] for j in pos[i]) for i in range(len(edges))]==vals
        layouts+=1;roundtrips+=1
# Exhaustive zero-padding bijection incl self pairs and parallel edges.
bijections=0;rejected=0;padcases=0
for T,Q in product((1,2),(1,2,4)):
    ep=list(product(range(T),repeat=2))
    for u,v in product(ep,repeat=2):
        edges=[(*u,1),(*v,2)]
        pos,pads,ell,inc=layout(edges,T,Q)
        seen=Counter()
        for w in product(range(2),repeat=ell):
            if any(w[j] for j in pads):rejected+=1;continue
            seen[tuple(w[j] for i in range(2) for j in pos[i])]+=1
            bijections+=1
        assert seen==Counter({x:1 for x in product(range(2),repeat=3)})
        padcases+=1
# Signed finite tensor: original rail holder A keeps task; move external
# rail to B and deliver its ordered two bits by a shared message.
# One independent bit message B->A and one loop A->A.
signed=0
for Q in (1,2,4):
    edges=[(1,0,2),(1,0,1),(0,0,1)]
    pos,pads,ell,_=layout(edges,2,Q)
    for a,b in product(range(2),repeat=2):
        for trial in range(10):
            F={x:rng.randrange(-1,2) for x in product(range(2),repeat=4)}
            G={x:rng.randrange(-1,2) for x in product(range(2),repeat=3)}
            direct=sum(F[a,b,z,u]*G[a,b,z] for z,u in product(range(2),repeat=2))
            packed=0;accepted=0
            for w in product(range(2),repeat=ell):
                if any(w[j] for j in pads):continue
                x,y=(w[j] for j in pos[0])
                if (x,y)!=(a,b):continue
                z=w[pos[1][0]];u=w[pos[2][0]]
                packed+=F[x,y,z,u]*G[a,b,z];accepted+=1
            assert accepted==4 and packed==direct
            signed+=1
# Missing pad check creates factor 2. A loop consumes two endpoint copies.
p,pa,L,I=layout([(0,0,1)],1,2)
assert L==2 and I==[4] and len(pa)==1
print(moves_checked,layouts,roundtrips,padcases,bijections,rejected,signed)
```

Observed: `20780 3200 3200 51 408 3152 120`. 20,780 exhaustive labeled redistribution cases with exact quota, minimal direct move count and incident-count identities; 3,200 random packing layouts and corresponding round trips; 51 exhaustive two-message configurations, with 408 accepted encodings (one per original bit assignment) and 3,152 nonzero-pad candidates rejected; 120 exact signed contraction checks including forwarded external rails, independent message and self-loop. All assertions passed; counts have nested subsets and should not be presented as a single independent sample size.

## 5. Disposition

AR 5410–5478 reconstructed as finite reassignment/packing lemmas and conditional resource slack. Located OGeometry §16.3 actual source; distinguished its bounded line assignment from the candidate's exact per-factor quotas. No gap in these particular inequalities under fixed-parameter hypotheses. Next AR 5480–5535: combine 115–118 into exact Z(u)=I+F(u) at source level, check explicit read-only self-parameter and uniformity, then revisit 025's barrier deduction with all error/height assumptions. Do not infer existence of the full compressor or its geometric structural bounds from the conditional arithmetic. Rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished; no decisive global gap found.
