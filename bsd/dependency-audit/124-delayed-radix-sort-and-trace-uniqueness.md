# 124 — Delayed radix sorting, trace uniqueness and uniform physical volume
Date: 2026-12-27 (Central). Independent BSD pure-mathematics track; continuation of 123.

## Source control
Private HAL-404/Cassandra HEAD 604d934cb54fce4c4d42e6d3362da51c6cf9d5a2; read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (32df70187d5068bba5d2ca7507cdd9e2cfc8b4b2), audit 123 and comparators 019, 020, 024, 120, 122. [AR] candidate *Arithmetic tensor geometry*, Dec 11 2026, [pinned main.tex 4724–4776](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4724), blob 0a77d073455e0aad605714aed0fc009598b633a6; also 3816–3866, 4390–4438, 4632–4652, 4782–4858. [ME] candidate *The matrix multiplication exponent is nine fourths*, Nov 24 2026, [sorting.tex 861–927](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/sorting.tex#L861), blob dc93da058eecbea4f4a09c6adabffbb6f3be5f17, is the actual analogue cited by AR as MatrixExponent §18.2: stable tags, gaps, increasing complementary addresses, stable pack sorting. Recover the local argument independently rather than assume ME's claimed global exponent. Uploaded BSD PDF rehashed and rank-only abstract reread, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Historical published sources (baseline before Dec 19, separate from recent candidate claims): T. Leighton, *Tight bounds on the complexity of parallel sorting*, IEEE TC C-34 (1985), 344–354, [DOI](https://doi.org/10.1109/TC.1985.5009385), MIT/LCS/TM-272 §2 (bibliographic source as in AR; report not independently reread in full). G. Chaudhry and T. H. Cormen, Dartmouth TR2003-444, *Stupid Columnsort Tricks* (2003), [original](https://www.cs.dartmouth.edu/~thc/cs191/Stupid%20Columnsort%20Tricks.pdf), §2 Lemmas 2–4: for r>=2s² the dirty region after transpose/sorts is at most s², hence at most half a column and the last passes suffice. Audit 019 already independently proved the finite lifting variant with fixed rearrangements and padded ends; it is that proof used here, not an unverified transfer of Leighton's exact layout. Y. Gurevich and S. Shelah, *Nearly Linear Time*, LNCS 363 (1989), 108–118, [original](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf), §3 Theorem 2 proof (trace guessed then checked by sorting). Their language-acceptance result does not itself imply unique tensor multiplicity. No historical baseline files edited.

## 1. Exact local tagged sort and insertion
Take AR's exact nonswitchable Tag(l,w(l)) relation (addresses at outputs, bijective, word equality), N=2^l and parent g, n=2^g, R=n w(g). Assume fixed c, O_c(n polylog g) chronological record slots each O_c(g) bits; deterministic local transition and initial memory checks as in 020. All records include a dummy indicator; distinguish the possibly zero-valued real word. A local sort uses one exact tag, with output key and its *actual* input slot index strictly lexicographically increasing. Since the addresses are a permutation, there is exactly one sorted index list even when entire records coincide; the output words are then forced. Input/output words and all address bits are checked, not merely key multiset equality. Adjacent key comparison has linear binary gate cost. For a lifted sort from 019, decorate with the position in the list at entry to that whole sort, carry it across all fixed permutations and base calls; local stable sort by bare key is insufficient when an internal permutation reverses equal-key records. Sentinels of each padded stage are uniquely identified (fixed indicator, IDs) and distinguishable from ordinary dummy records; remove the known sentinels, not arbitrarily selected equal records. O(log L) bits per such field, at most a bounded number of fields per record: outer original ID carried throughout, current base address external at tag, sentinel IDs chosen fresh from the bounded fixed network. All auxiliary lists and exact tag witnesses are consequently deterministic.

For gap insertion let B=N/2 old slots, with fixed assigned distinct addresses a_i, 0<=a_i<E<=N. Define the reverse tag with new N-slot list X as input, old list occupying first B positions of output Y, and fixed dummy words in the remaining N-B positions. Attach output address a_i to the old slot i. For remaining positions require strict increasing addresses. Permutation forces that suffix to be the sorted complement of {a_i}; equality then forces every inserted word and all padding beyond E to the same prescribed dummy (canonical zero payload, indicator set). Unique extension even for duplicate real words and old dummies. It costs exactly one N-slot tag and O(N l) binary gates for address checks plus linear scans determining a_i (O(N w(l)) upper bound). Without complementary order, (N-B)! valid suffix permutations remain although words are identical; if only relative order of old words is checked without their actual slot destinations, additional ambiguity remains. No signs, weights or rounding errors are introduced.

## 2. Explicit stable packed radix pass and fixed length
Let k=floor(l/3), D=2^k, b'=2^floor(log2(g^a)) with a=d(C0+2), where C0 is the absolute exponent of the independently reconstructed 019 lift. For sufficiently large g, b' divides B and B+(D+1)b'<N. Pad the current L slots to B ceil(L/B) with canonical dummy words. In each block stably sort by (dummy flag, digit) using an N-slot tag: append fixed sentinels greater than all old records, so the sorted old B records remain the first B slots. There are <=D real digit runs and at most one dummy run. Round each nonempty run to a multiple of b' and insert gaps at its end, including rounding the old dummy run. Use uniform enlarged block length E=B+(D+1)b', which is a multiple of b' and <N, and fill remaining slots with dummies. A sequential run-length scan with O(l)-bit counts determines every old slot's new address; one can scan forward deciding the gap before each new run, so no unbounded random access is needed. The reverse tag of §1 enforces exactly this insertion. Each b'-slot pack therefore contains at most one real digit (possibly zero real records). Its digit and empty flag are deterministic functions by a scan; every real record in it has that digit. Keep the entire ordered pack as the word, not sorted individual records.

Stably sort the packs globally by (empty flag, real digit), tying by the pack's current global position, using 019's lift and exact base tags. For each fixed digit, stable local sort preserved real order within a block; the pack order before the global sort was block order then within-block order. Stable global sort preserves that order for equal digit packs. Hence the resulting sequence of real records is the stable digit-sorted sequence. Empty packs and gaps may be ignored without compressing their positions, so the next pass may start with any dummy pattern. Induction over least-significant-first passes sorts by the full key (last digit padded by leading zeros); when keys agree, chronological input order is preserved. No random allocation of physical block sizes: B and E are fixed and L_next=E ceil(L/B) is determined by L. This construction concretely instantiates AR 4741–4762 rather than treating each pass's real lengths as hardware settings.

For p passes define alpha=E/B=1+epsilon, epsilon=(D+1)b'/B<=4 b' 2^(-2l/3). Then L_{j+1}<=alpha(L_j+B) and induction gives L_j<=alpha^j(L_0+jB). Pad L_0>=n, with L_0=O_c(n polylog g); p=O_c(g/l) for O_c(g)-bit keys. Since l is in [(t/2)g^(1-d),(2/t)g^(1-d)], p epsilon tends uniformly to zero for fixed structural parameters, and p B/n tends uniformly to zero (l=o(g), n=2^g). Thus L_j=O_c(n polylog g) for every pass, even with dummy-heavy inputs. The fixed enlarged length is essential to this bound; allowing arbitrary per-block padding would not prove the actual physical call bound.

## 3. Explicit widths, sorting network volume, and uniformity
Choose d>0 with d<1/10 and d(C0+3+kappa)<kappa, equivalent to the strict AR inequality 1+d(C0+2)<(1+kappa)(1-d). Let eta=(1+kappa)(1-d)-1-a>0. Each ordinary record including key, original position, payload, indicator and phase is O_c(g) bits; a pack including its own key/ID needs <=C_c g b' bits. Since w(l)>= (t/2)^(1+kappa)g^((1+kappa)(1-d)), the ratio is <=C_c (2/t)^(1+kappa)g^(-eta), eventually <1 uniformly for fixed c. One must account for metadata inside w(l); it is not free. Tag addresses of l bits are outside its word and l<=w(l), so all call incidences at most 3 times volume (plus fixed pins), independently of c. All pack and sentinel addresses are O(g) bits because log L=O(g) for fixed c, including total padded network slots. Bits for position/empty state can be attached as a fixed additional field and fit the strict margin. No need to store the full history of local address assignments in each word.

Local block sorts and insertions consume 2N ceil(L/B)=O(L) bottom slots (L>=n>>B). The pack list length P=E ceil(L/B)/b' is Theta(L/b'), exceeds N eventually since log_2(L/b')>=g-O(log g)>>l. By 019, the lifted sorter and fixed rearrangements cost at most C P (1+log_2(P)/l)^C0 slots = O_c(L g^(d C0)/b') = O_c(L g^(-2d)), so total O_c(L) per digit. This counts padded physical positions, not just genuine active records. Exact sorting comparisons, address arithmetic/scan, packing and gate-level copying have O(w(l)) cost per bottom/fixed slot: local scan counts and gap arithmetic O(l) per record (run length rounding is power-of-two mask and addition); global comparisons O(g) per pack and movement O(w(l)); computing a pack flag/digit scans at most b' record fields, at worst O_c(g b')<=w(l). All wiring rearrangements fixed; no data-dependent address lookups apart from checked calls. Local transition checks per ordinary O(g)-bit word-operation assumed as in AR and 020, separate from this sorter.

One pass volume O_c(L w(l)); p passes give
  V_del <= C_c n (log g)^A w(l) g/l
        <= C'_c n (log g)^A g^(1+(1-d)kappa)
        <= C'_c R (log g)^A g^(-d kappa).
The ceiling in w(l) is bounded by a factor two because l>=1; logs and constants A,C'_c depend on the fixed RAM bound, not on g,h,r,m. The same estimate applies to ordinary sorter circuitry; direct non-sort trace checks O_c(n g polylog g) are o(R). For g>=(log h)^2, the supremum of these ratios tends to zero: (log g)^A g^(-d kappa) is eventually decreasing and its value at (log h)^2 tends to zero. Thus for fixed c the *physical* delayed volume per cell with m parents and control bits are uniformly o(mR). Calls are nonswitchable, so physical equals enabled volume. No assumption about the number of retained paths needed.

Additionally, if entering level i has U_i<=2 W_i and W_i=8192^i W_0 (024's scalar recurrence), total delayed volume from earlier levels arriving at any given level j is <=2 epsilon_c(h) sum_{i<j} W_i <=2 epsilon_c(h) W_j/8191=o(W_j), even if every earlier level targets j. This is not an uncontrolled sum of per-level little-oh terms. For a terminal bin collecting all delayed calls through J, same bound with W_J (or sum to J inclusive <=8192 W_J/8191). Actual exact-terminal circuit size still needs terminal implementation and descriptor layout assumptions.

## 4. Memory trace and all-cut connection
By 020's finite trace lemma, fix initial memory (including advice), deterministic program, explicit designated choices, and chronological access slots incl. ordered phase for multiple accesses per step. Require chronological local transitions and initial bindings; sort by (address,time,phase), scan genuine records while skipping dummies; check first-before value against fixed initial memory or explicit fixed initial record, then before=last-after at same address, read after=before, update previous-real register. A genuine record's ID/time is bound to its original chronological slot, not a guessed unvalidated timestamp. Initialization of all used addresses must be supplied by fixed advice/default convention; no free read-before-write value. Induction in chronological order forces every read, state, and subsequent action. With §1–3, for any accepting designated choices all sort lists, tags and gap-fill assignments are uniquely forced; if local checks reject there is no extension. This is exact in the Boolean equality tensors and preserves signed multiplicity if only designated choices carry the original signs. Does not independently establish the particular upstream advised program's correctness.

When tags are cut, these histories need not be valid. Rather than claim uniqueness now, enumerate all control incidences and bits incl. delayed call data/addresses, whose total is o(mR) uniformly for fixed c. Combine 122–123's structural O(mR) wider buffer/first-child/external endpoint choices and deterministic wider processing with the flag count still attached to actual exposed flags. Each nonzero assignment injects into this tuple; at most 2^(B*mR) possibilities with structural B, since for each fixed c sufficiently large h makes the small-control coefficient <=1. Sign cancellation cannot enlarge this count. This reconstructs the missing delayed interface to AR 4766–4776 conditional on upstream structural and local signed-table premises. It does not independently prove the entire routing lemma.

## 5. Exact bounded tests
Python 3 standard library, fixed seed 124, no target data. Models exact tags by tuple equality and bijectivity, and uses Python sorted for the pack lifting oracle (019 separately proved and tested lifting); not a compiler synthesis or formal kernel certification. Finite tests deliberately retain gaps across passes and old dummy slots. 
```python
from itertools import product, permutations
from random import Random
from fractions import Fraction
from math import factorial
def tag_ok(X,Y,p):
    return sorted(p)==list(range(len(X))) and all(Y[i]==X[p[i]] for i in range(len(X)))
def reverse_gap(old,addresses,N):
    assert len(old)==len(addresses) and len(set(addresses))==len(addresses)
    assert all(0<=a<N for a in addresses)
    comp=sorted(set(range(N))-set(addresses))
    pi=addresses+comp
    Y=old+[None]*len(comp)
    X=[None]*N
    for a,y in zip(pi,Y):X[a]=y
    assert tag_ok(X,Y,pi)
    assert all(a<b for a,b in zip(comp,comp[1:]))
    return X,pi
def stable_tag_sort(x,key):
    p=sorted(range(len(x)),key=lambda i:(key(x[i]),i))
    y=[x[i] for i in p]
    assert tag_ok(x,y,p)
    return y
def radix_pass(x,l,b,shift):
    N=1<<l; B=N//2; k=l//3; D=1<<k; E=B+(D+1)*b
    assert B%b==0 and E<N
    x=x+[None]*((-len(x))%B)
    def digit(r):return (r[0]>>shift)&(D-1)
    packs=[]
    for a in range(0,len(x),B):
        old=stable_tag_sort(x[a:a+B],lambda r:(1,0) if r is None else (0,digit(r)))
        pos=[]; end=0
        for i,r in enumerate(old):
            if i and ((r is None)!=(old[i-1] is None) or
                      (r is not None and old[i-1] is not None and digit(r)!=digit(old[i-1]))):
                end+=(-end)%b
            pos.append(end);end+=1
        end+=(-end)%b
        assert end<=E
        enlarged,p=reverse_gap(old,pos,N)
        assert all(r is None for r in enlarged[E:])
        for j in range(0,E,b):
            pack=enlarged[j:j+b]
            assert len({digit(r) for r in pack if r is not None})<=1
            packs.append(pack)
    def pk(p):
        real=[r for r in p if r is not None]
        return (0,digit(real[0])) if real else (1,0)
    y=[r for p in stable_tag_sort(packs,pk) for r in p]
    assert [r for r in y if r is not None]==sorted([r for r in x if r is not None],key=digit)
    assert len(y)==E*(len(x)//B)
    return y
def trial(keys,l,b,bits):
    orig=[None if x is None else (x,i) for i,x in enumerate(keys)]
    x=orig
    for shift in range(0,bits,l//3):
        x=radix_pass(x,l,b,shift)
    assert [r for r in x if r is not None]==sorted([r for r in orig if r is not None],key=lambda r:r[0])
small=0
for m in range(1,7):
    for keys in product((None,0,1,7),repeat=m):
        trial(keys,6,2,3);small+=1
rng=Random(124)
large=0
for l,b in [(6,2),(6,4),(9,2),(9,4)]:
    for _ in range(100):
        keys=[None if rng.randrange(4)==0 else rng.randrange(256) for i in range(rng.randrange(1,600))]
        trial(keys,l,b,8);large+=1
# Enumerate all reverse tags for N=4, including old dummies.
reverse_cases=0;noncanonical=0
for m in range(5):
    for addr in permutations(range(4),m):
        old=[None if i%2==0 else i for i in range(m)]
        X,p=reverse_gap(old,list(addr),4)
        Y=old+[None]*(4-m)
        allowed=[q for q in permutations(range(4)) if q[:m]==addr and tag_ok(X,Y,q)]
        assert len(allowed)==factorial(4-m)  # suffix all dummy
        assert [q for q in allowed if list(q[m:])==sorted(q[m:])]==[tuple(p)]
        reverse_cases+=1;noncanonical+=len(allowed)-1
# Verify explicit padding recurrence by exact integers/rationals.
padding=0
for l in (6,9,12):
    B=1<<(l-1);D=1<<(l//3)
    for b in (1,2,4):
        E=B+(D+1)*b
        if E>=2*B:continue
        a=Fraction(E,B)
        for L0 in (1,B-1,B,B+1,3*B+9,17*B):
            L=L0
            for j in range(1,10):
                L=E*((L+B-1)//B)
                assert L<=a**j*(L0+j*B)
                padding+=1
print("exhaustive radix lists",small,"sampled multi-block radix lists",large,"reverse address patterns",reverse_cases,"noncanonical completions",noncanonical,"padding recurrence checks",padding)

```
Observed: 5,460 exhaustive radix lists (keys/dummies, lengths 1–6); 400 sampled multiblock lists; 65 reverse-address patterns (55 noncanonical alternative completions across them); 486 exact padding recurrence checks. All assertions passed. Arithmetic in recurrence exact, no floating error. Finite tests cannot establish asymptotic bounds.

## 6. Next obligation
Audit the remaining actual descriptor-independent common cell wiring and routing of enabled parents in AR 4854–4939 (compare 024, 118, 120 and 123), rather than repeat the scalar cyclic-balance result. Verify that grouping, selecting and reassigning parents preserves unique extension and structural cut bounds; then connect the now-uniform delayed contributions to the exact terminal evaluation and assembly. Full accelerator/compressor, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished; no decisive global mathematical gap demonstrated.
