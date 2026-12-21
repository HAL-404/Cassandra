# Audit 020 — exact trace packets and balanced caps

Date 2026-12-21 (Central). Continuation of audit 019. The scope is finite mathematics: uniqueness of abstract record assignments, packet cardinalities and arithmetic cost estimates. No deployed targets.

## Source provenance and status

Read RESEARCH_CHARTER.md, latest Dec 21 log and audit 019 before work. Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged.

Candidate [AR], *Arithmetic tensor geometry*, Dec 11 2026, pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read lines 2600–2775 (parameters and chronological trace), 3858–4088 (one compression step, exact tagged sort, packet verifier, grouping and size); particularly 3933–3953, 3954–3987, 3988–4044, 4045–4082. [ET] protocol.tex blob b43f29840dd3f5d34a75da4fdfaf49e3a1b63d2d and audit 019's exact.tex source give relevant candidate model context.

Historical sources checked separately, 2026-12-21:
- Gurevich–Shelah, *Nearly Linear Time*, LNCS 363 (1989), pp. 108–118, [author paper at university host](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf), section 3, Theorem 2 proof (trace-based acceptance simulation, not signed multiplicity by itself).
- Batcher, *Sorting Networks and Their Applications*, AFIPS 1968, 307–314, [DOI](https://doi.org/10.1145/1468075.1468121), pp. 309–310 and Appendix B. Indexed scan of page 309 confirms the bitonic merging recurrence and p levels for a length-2^p merge. This audit derives the particular fixed-bit pairing and packet calculations directly. These historical results do not establish the candidate acceleration theorem.

## 1. Abstract trace consistency and exact multiplicity

The following finite lemma does not assume a simulation time bound. Fix initial memory labels m_0(a), a deterministic sequence of local transition rules with designated choice inputs, and a finite chronological labelled record list. Each record contains address a, occurrence index t (globally unique and fixed by the chronological slot), before value b, after value c, and the local event type. Local checks must bind the event type, address, read/write values and consecutive state to the rule, including all choice inputs and initialization; for a read require c=b. For each address, sort records by (a,t). Require the first before value to equal m_0(a), and the next before value to equal the preceding after value at that address. Fixed padding, unique record IDs, and deterministic sign/terminal rules are required. If m_0(a) depends on supplied data it must be checked against that data; it is not an extra free witness.

**Proof.** Soundness: reconstruct the actual partial memory state in chronological order. For the record at t, either no earlier record shares the address, in which case b=m_0(a), or the last such record has exactly the after value forced by the sorted adjacency chain. Hence at every t its before value is the actual current state. Its after value and next processor state are the checked local transition, or the unchanged read value. Induction gives a legitimate complete run. Conversely a legitimate run yields all checked records; sorting their distinct IDs gives a unique order. Once initial memory and designated choice sequence are fixed, determinism forces every before/after value, auxiliary state, header and padding bit, so exactly one trace extends the sequence if it accepts; it contributes the prescribed sign. Rejection yields none. Sum over designated choices to preserve the signed sum exactly. This is the needed pointwise assertion, stronger than merely preserving whether a witness exists.

For a tagged sort, each output word and address is checked against the source at that address, and addresses form a permutation. With actual original IDs included in the ordered key, every genuine record is distinguishable; fixed sentinel IDs distinguish pads. The sorted order fixes the unique address sequence, even when bare values agree. Every subsequent field uses the same source address. Thus under the exact tagged-permutation relation and deterministic local checks, a sort contributes no extra multiplicity. If identical records were sorted without distinguishing IDs, merely testing data ordering would permit multiple address permutations. A single pair of indistinguishable inputs gives two such permutations, not one. The conditional canonical-extension lemma of audit 018 applies to the aggregate.

For actual [AR] word verification, memory initialization can be represented by prescribed chronological writes (including inputs and program advice) starting from zero; then the sorted first-value test is constant zero. This is an equivalent formulation provided all initialized words are included in the cap and fixed by the external input and advice. Verify every memory event including instruction fetches and multiple accesses per instruction with subindices. If unused record slots or optional sign events are not canonical, the lemma's uniqueness condition fails; the source specifies canonical padding and bounded-step checking. The exact machine-level realization of all of these conditions is a remaining implementation obligation.

## 2. Packet partition and finite advice cardinality

In [AR] a small task has L'<=h^c records for a fixed c; record width r<=C log_2 h with C allowed to depend on fixed parameters. Choose a positive power-of-two t at most h/(100 C log_2 h), maximal with that property. Then t=Theta(h/log h), and each packed packet uses <=h/100 bits. Pad to a power-of-two number of records at least t. The packet count is O(1+L'/t), with a constant also allowing a fixed number of records per step.

For a comparison layer pairing record index i with i xor 2^j, write i=pt+s, 0<=s<t. If j<log_2 t, the partner is in packet p at position s xor 2^j. Otherwise the partner is in packet p xor 2^(j-log_2 t), position s. Both assertions follow from the binary expansion with the low log_2 t bits reserved for s. Layer and packet index determine comparison orientation. For a length-2^m bitonic sort, the merge depth m follows by one compare-split layer and two parallel merges of depth m-1 (Batcher); concatenating merges of depths 1 through m gives m(m+1)/2 layers. Here m=O(log h); within each layer disjoint packet pairs or individual packets suffice. This verifies O((1+L'/h) polylog h) word operations for packet comparisons and adjacent-record tests assuming lookup of each deterministic local packet function in one word operation.

A recorded dictionary query of q<=h^.8 key bits plus O(1) marker/answer records satisfies q+O(1)<t for sufficiently large h because h^.2/log h tends to infinity. Starting anywhere in one packet, it ends no later than the next packet. Therefore all query data are within at most two consecutively ordered packets. Proof is the integer inequality: starting offset s<t and length <=t, the end index within the two-packet window is <=2t-2. Every query start must be checked, and validity must include marker/length/answer placement and the absence of unattached continuations. The smaller task's word reads establishing key bits are also subject to the trace lemma, not trusted advice. If a query crosses the end of the whole trace it must reject or be rejected by prescribed cap/padding.

The combined content of two packets is <=h/50 bits. Finite control parameters such as layer, local index and packet position take O(log h) bits for fixed c, so a fixed finite family of such deterministic local packet functions can be tabulated with key length <h/4 for large h, producing O(h)-bit outcomes. Equivalently allow h^O(1) separate function tables of key length <=h/4. Their total size is at most

    h^O(1) * 2^(h/4) * O(h) <= 2^(h/2)=V^(1/2)

eventually, including the h^.8-bit-key contraction dictionary from audit 018. This is a cardinality/advice bound, not a uniform algorithm for generating the full table or proof of its content. Initializing this common advice in O(V^.6) large-word operations has slack if the advice is supplied and addresses use O(h) bits; it does not allow arbitrary costly construction to be called initialization. Likewise checking input initialization must bind the correct supplied input segment, whose consecutive order is needed for the quoted packing cost. Under these explicit prerequisites the packet abstraction does not change signed multiplicities.

## 3. Exact cyclic cap-balancing lemma

Let nonnegative caps a_0>=...>=a_(I-1) with I=q*d. Assign to q groups cyclically, giving group j the entries a_(j+kq), k=0,...,d-1. For k>=1, a_(j+kq) is no larger than every member of the preceding q-entry consecutive batch [ (k-1)q, kq ). Hence it is no larger than their average. Summing the d-1 preceding averages gives

    max_j sum_(k=0)^(d-1) a_(j+kq)
      <= a_0 + (sum_i a_i)/q.

If sum_i a_i<=L_tot and a_0<=d L_tot/I, the bound is <=2d L_tot/I. The group count is q=I/d, and equal padded caps at most a constant times that quantity have total O(L_tot), subject to integer rounding O(q). Tie order of caps must be fixed by block ID to make grouping deterministic.

For [AR], I_s=T/(bH), q=I_s/d_b, d_b a power of two polynomial in h dominating the ratio of max cap to average upper bound. Because log_2 T=(log_2 h)^4 and log_2 b=O((log h)^2), fixed H=h^K and polynomial d_b divide the power-of-two block counts for sufficiently large h. For global caps L_tot=(D/h) polylog h, e=TP and D=Yh^(-a)+e, I_s<=T=V^o(1) whereas D/h>=e/h=V^(1+o(1)), so integer rounding is negligible. This proves the grouping estimate without a probabilistic balancing assumption.

## 4. Conditional size arithmetic for one compression step

With S=Y+O(T), s=ceil(Y/(I_s H)), and Y>=e=TP, we obtain s>=bP>=V^.9 eventually. Taking X_0=C_S S with constant C_S>=1 gives X_0>=e. Let N be the clipped integer minimum of floor(a log_2 h) and floor(log_2(X_0/e)), at least 1. Before forcing N>=1, X_0/2^N lies between M=max(X_0 h^(-a),e) and 2M; forcing 1 changes by at most 2 for large h, so X_*=Theta(M)=Theta(D). No numerical equality of thresholds assumed.

If the compressor supplies the uniform-table bound used in audit 018, the task startup work per graph block is s times a basic polynomial; the fixed K can dominate its exponent plus 1.04. The shared advice initialization O(V^.6) is o(S_i h^(-1.04)) since S_i>=s>=V^.9. Thus the stated L_i bound follows conditionally on input packing and bounded task verification:

    L_i=O((F_i+W_i+S_i h^(-.04))/h * polylog h).

With sum F_i<=e+V^o(1), sum W_i=O(D), S=Y+O(T), and a<.001<.04, sum L_i=O(D/h * polylog h). Also the per-block upper bound is at most a fixed polynomial in h times L_tot/I_s under the open-pin and message bounds. In the grouped stage the charge for an additional padded sort per group is bounded by T n_0 <= e/h^10 because n_0=P/h^10. Multiplying by O(h polylog h) per record gives O(D polylog h) conditional total. Padding every data word to ceil(g_0^(1+kappa)) with zero extra bits has ratio O(h^kappa) as g_0~h. The abstract incidence and cost ledger therefore agrees with the claimed D h^kappa polylog h scale. This does not certify the prerequisite uniform local task caps, all public descriptor computations, the exact precision premise or the next permutation-shortening argument.

## 5. Exact finite reproducibility checks

Python 3 standard library; abstract label histories, packet-index identities, and finite cap lists only. The binary histories are a toy finite combinatorial object, not a model of a deployed system. Exhaustively enumerate before/after labels for six records and each of eight designated histories; check read-preservation, chosen writes, address adjacency and signed sum. The tests do not establish the asymptotic runtime or full machine-level realization.

```python
from itertools import product
from random import Random

# Abstract binary label sequence with predetermined positions.
# This is a finite combinatorial check, not a deployed program trace.
addresses=(0,1,0,1,0,2)
histories=8
valid=0
signed=0
rejected=0
for x,y,z in product(range(2),repeat=3):
    # Fixed writes; remaining rows preserve their before-label.
    writes={0:x,1:y,4:z}
    for bits in product(range(2),repeat=2*len(addresses)):
        rows=[(a,i,bits[2*i],bits[2*i+1]) for i,a in enumerate(addresses)]
        if any((after!=writes[i] if i in writes else after!=before)
               for a,i,before,after in rows):
            rejected+=1
            continue
        prev={}
        ok=True
        for a,i,before,after in sorted(rows):
            if before!=prev.get(a,0):
                ok=False
                break
            prev[a]=after
        if not ok:
            rejected+=1
            continue
        valid+=1
        # Sign depends on the two read labels and the designated third choice.
        signed+=(-1)**(rows[2][2]*rows[3][2]+z)
assert valid==histories and signed==0 and rejected==histories*4096-histories

# Check the abstract cyclic group load inequality.
groups=0
for q in (1,2,3):
    for d in (1,2):
        for caps in product(range(4),repeat=q*d):
            a=sorted(caps,reverse=True)
            loads=[sum(a[j::q]) for j in range(q)]
            assert q*max(loads)<=q*max(a)+sum(a)
            groups+=1

# Partner decomposition for fixed index-bit comparisons across packets.
partners=0
for nbits in range(1,9):
    for pbits in range(nbits+1):
        t=1<<pbits
        for k in range(nbits):
            for i in range(1<<nbits):
                j=i^(1<<k)
                p,r=divmod(i,t)
                P,R=divmod(j,t)
                if k<pbits:
                    assert (P,R)==(p,r^(1<<k))
                else:
                    assert (P,R)==(p^(1<<(k-pbits)),r)
                partners+=1
print("signed histories",valid,"rejected label assignments",rejected,"signed sum",signed)
print("cyclic load checks",groups,"packet partner identities",partners)

```

Observed:
```text
signed histories 8 rejected label assignments 32760 signed sum 0
cyclic load checks 4452 packet partner identities 29692
```

All assertions passed, exact arithmetic. The zero signed sum is the explicitly calculated cancellation over the eight unique histories, not evidence that no paths exist.

## 6. Next obligation and status

Next [AR] 4089 onward: geometric local distance tests, probe activation and routing-length potential (verify the Euclidean directional estimate and consistency/shortening assumptions before any subsequent reduction). The conditional one-step cost arithmetic and canonical trace lemma are reconstructed, with the stated input, dictionary and deterministic-control qualifications. Full compressor/acceleration, modular-flat induction, field-extension descent, general [36] comparisons, packet law (4.108) and BSD remain unverified. No decisive global proof gap established. No changes to pre-cutoff baseline.
