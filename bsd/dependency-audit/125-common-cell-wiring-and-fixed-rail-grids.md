# 125 — Common cell wiring, active-parent replacement and fixed rail grids
Date: 2026-12-27 (Central). Independent BSD pure-mathematics track, continuation of 124.

## Source control
Private HAL-404/Cassandra initial HEAD d6a004f22395e0ffe65db2d5c4a686154fb95684; read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (982a132119d70bbe06ee12676d79fc538b8b4d17), audit 124, and 019, 024, 118, 120, 123. [AR] candidate *Arithmetic tensor geometry*, Dec 11 2026, [pinned main.tex 4840–4939](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4840), blob 0a77d073455e0aad605714aed0fc009598b633a6. Also 2630–2682 (parameters), 3872–3908 (stage invariant), 4010–4088 (uniform block sizes), 4390–4445 (routing lemma), 4780–4840, 4945–5043 (descent and error ledger). [ET] *Euclidean geometry in the asymptotic spectrum of tensors*, Nov 24 2026 candidate, [width.tex 95–127](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L95), blob 9284d3abd9a8e50a835e7fa9d5e5a363fd119dd1, compacts active correction modules with deterministic graph advice and canonical padding. [descent.tex 34–95, 144–171](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex#L34), blob 5cb781b316dd549f789f528e639fbaba64fb5433, gives lens estimate and grid reuse with distinct passages at each cell. ET uses external catalyst rails; AR instead borrows original rail ends with one original cell imposing its old tensor. Do not assume ET's global bound transfers automatically. Uploaded BSD PDF rehashed directly and opening rank-only claim reread, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

Historical sources (separate established pre-cutoff baseline): Hoory–Linial–Wigderson, *Expander graphs and their applications*, Bull. AMS 43 (2006), 439–561, [original](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf), §10.1.2 Definition 10.3, lossless expansion for small sets; not the specific deterministic compaction algorithm by itself. Use audit 019's reconstructed existence of fixed bounded-degree advice and deterministic greedy/reserve peeling. No uniform efficient advice generation assumed; nonuniform fixed hardware is permitted. Batcher, *Sorting networks and their applications*, AFIPS 32 (1968), 307–314, [author original](https://www.cs.kent.edu/~batcher/sort.pdf), DOI [10.1145/1468075.1468121](https://doi.org/10.1145/1468075.1468121), bitonic sorting network (audit 117 gives the combinatorial calculation). Gurevich–Shelah, *Nearly Linear Time*, LNCS 363 (1989), 108–118, [original](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf), §3 Theorem 2 proof, verifies chronological traces via sorted memory records; does not itself certify signed path multiplicity. None of these historical results establishes BSD or the candidate full accelerator. Historical baseline files unchanged.

## 1. Exact active-parent reduction (new local lemma)
Fix one height g_i, n=2^g_i, w=w(g_i), R_i=nw. The tag relation T(X,Y,pi) is 1 iff pi is a permutation and Y_j=X_pi[j] for all j; the full bundle (X,Y,pi) has b=n(2w+g_i)<=3R_i bits since w>=g_i. Let z be the canonical inactive bundle (zero input/output lists, identity tags), so T(z)=1 even though z is not an all-zero bit string. Let s<=Cm slots, each with either an actual enable bit e_s or a fixed one for a nonswitchable tag. Inherited actual flag count check fixes the descriptor's prescribed count a<=m/8. Original relation for fixed slot bundles and flags:
    F = product_{e_s=1} T(B_s) * product_{e_s=0} 1[B_s=z].
All flags are bound to the actual old call ports; nonswitchable flags constant 1. If the descriptor's count fails, reject.

Use 019 with m outputs and s slots, ratio at most C (take ceil(C)); active count <=floor(m/2), including m small as handled by advice lemma. Choose each size's graph adjacency lists and tie rules once. Given actual flags, its deterministic algorithm computes an injection f from enabled slots to m parents. Relation implementation, fixed for this size:
1. Ordinary circuit checks e and prescribed count, also B_s=z on each disabled slot. For each incident edge (s,j), compute mask M_sj=1 iff e_s=1 and f(s)=j. Check each enabled source has exactly one selected edge and each parent at most one incoming chosen edge (fixed degree); these checks remain even when calls are cut.
2. Use the same mask for **every bit of the entire bundle**, not separate source, destination, and tag matchings. For each edge copy its masked word M_sj B_s, else all zero. Compute parent occupancy u_j as OR of its incident masks. Fold masked words by coordinatewise OR (at most one selected) to form aggregate A_j. Feed parent bundle P_j=A_j if u_j=1, otherwise z. The latter branch is essential: zero tag bits alone would not give identity tags for spare parents. Do not enforce B_s=z on a live tag merely because its payload is zero.
3. Replace original tag calls by m nonswitchable exact T(P_j) calls. All masks, intermediate wires, occupancies, parent bundles, and planning records are deterministic from fixed original flags/bundles and advice. No extra signs or numerical error.

Proof: if e_s=1, P_f(s)=B_s by injectivity. If a parent is vacant, T(z)=1. The product of new parent factors equals the original enabled factors, and separate disabled tests give F exactly. For valid flags and bundle, there is one assignment to all added auxiliaries before the T predicates; after the predicates there is exactly one extension if F=1 and none otherwise. Hence gluing to any old signed network preserves its signed summands pointwise, even for nonsymmetric tensors with different X/Y. Does not require inverting a mux or giving a separate label to a destination. Example of failure if tags use an independent matching: with n=2, x=(0,1) in both slots, one slot has y=(0,1), pi=(1,0) and the other y=(1,0), pi=(0,1). Both are invalid; exchanging only tags makes both valid. Choosing any matching instead of the fixed algorithm may multiply a satisfying summand.

For the fixed bounded-degree graph (#edges<=D_C(s+m)), fanout, masks, OR and vacancy selection use <=K_C (s+m)b = O_C(mR_i) ordinary gates and incidences (constants independent of accuracy c). Sorting guessed RAM trace records with a fixed bitonic network is possible here without delayed calls: O_C(m) accesses/steps on O(log(m+2))=O(h) bit words, fixed advice O_C(m) such words, known initialization and canonical padding. Batcher uses O(m log^2(m+2)) compare-exchanges of O(h)-bit records; if each fixed instruction/range/queue check has O(h^p) ordinary gates for a fixed p, all control costs O_C(m h^{max(3,p)+O(1)}). Use 020's actual time/phase binding and initialization checks to force the trace for each flag vector. Since R_i>=2^((log h)^2), this is uniformly o(mR_i), including all control bits if a check is cut. The graph advice and program are fixed hardware; the actual matching is computed inside the cell, not encoded as large per-descriptor settings. Trivalent realization uses ordinary deterministic finite Boolean tables with equality copies; all new vertices have unique elementary gate extensions.

## 2. Common geometry and finite descriptor budget
Keep AR's stage invariant: common fixed block shape (including all slot types/heights), b elementary-factor pin positions per block, external factor-label assignment is a permutation carried by descriptor. Let B_old=T/b, d_b be a fixed power of two >=16C, r=B_old/d_b. Cyclic assignment from 024 sorts old *blocks* by prescribed enabled load, tie by old named block number, and puts the sorted blocks into cells in cyclic order (within cell use round index as slot). Do not sort actual internal flags publicly or relabel individual call slots. Each physical block has the same height-i call slot list and types; the descriptor rearranges factor labels and existing small settings of an entire block. Therefore same d_b copies plus same fixed graph and controller layout in every cell. Nonswitchable flags are ones (they need not be identical to switchable flags but their slot type and place are common). Given descriptor, the permutation has unique inverse. Existing check gates and their actual flag incidences travel with their block. Sum counts by ordinary binary addition and compare with the public prescribed cell count directly on those same flags; even after cutting calls the cap holds. This is not an inference from the validity of an exact Tag. Grouping does not add a witness or identify independent exterior labels.

Per-cell physical s<=C W_i/(rR_i)<=Cm, and enabled a<=W_i/(8rR_i)<=m/8 by 024 and m=ceil(W_i/(rR_i)); also U_i=rmR_i∈[W_i,2W_i]. Public cell layout, graph size, q below, and future heights depend on h, b, i and W_i, not on flag values or descriptor contents. Public block label permutation and count lists length O(T h) bits (log T=O(h)); compare/exchange sort O(T poly(h)) ordinary gates. Composing with the old elementary-factor label permutations and settings and generating counts costs V^{o(1)} using T=2^((log h)^4). Include O(h) extra per cell as stipulated by routing lemma. Global descriptor stores only such counts/permutations/settings and exponent, not O(m) flags, O(m) assignments, or a list of E rails. Actual flag assignments, matching controls, and catalyst incidences are internal hardware/local advice. Deterministic layouts may be fixed nonuniformly. This relies on incoming equal hardware and small settings, as stated by AR, and on routing lemma's identical retained hardware premise, not on an independent proof of all routing geometry.

## 3. Explicit slot-based rail assignment and exact feasibility
In AR E=kpT, p per elementary factor per axis, so cell contains L=E/(kr)=p b d_b original rails per axis, an integer. For each parent let N_j be its fixed number of catalyst pairs in coordinate direction j, sum N_j=N_c<=K_N R_i, K_N structural. Each identical cell requires mN_j in that axis. Choose fixed power of two
    q = least power of 2 >= max(2, 1+2 k K_N W_i/E).
Then (q-1)L >= (2 K_N W_i)/r >= mN_c >= mN_j. Also q<=2 max(2,1+2kK_N W_i/E)=O(W_i/E) since W_i>=e>=E; and if K_N>0 the choice has the desired lower scaling. For K_N=0 one can still choose q comparable to W_i/E (use max(1,K_N)); this keeps the geometric comparison. In what follows take K_N>=1 as a harmless upper bound. W_i/E<=h^{O(1)} from 024 and Y<=TV, E=Theta(e). Thus q^k=h^{O(1)}. With h power-of-two, fixed rational exponents/constant bounds may be used for public rounded size arithmetic.

Grid feasible throughout: initially log b=O((log h)^2) plus polynomial speed-stage occupancy factor; each height adds log d_b + k log q=O(log h); J=O(log h). Inductively b_i<=2^{O((log h)^2)}, whereas log T=(log h)^4, so at every actual height T/b_i is large enough for d_b and then r large enough for q^k. Powers of two ensure divisibility, not just inequalities. This induction uses only upper bounds on the prescribed occupancy factors, not the existence of a previously completed larger grid. Partition cells in lex order into disjoint q^k cell grids and label each cell by coordinates x in {0,...,q-1}^k. Original rail label (owner x, axis j, local index z in [0,L)). For each cell y, direction j, enumerate candidate originals owned by the q-1 other cells differing only in coordinate j, in lex coordinate then local index order. Assign the first mN_j distinct rails in that list to catalyst pairs in parent then local catalyst order. All choices are fixed by the slots, with no enumeration in the descriptor. Different y may choose same rail, but each rail can then have at most one catalyst visit at each y and no catalyst at its original owner. Counterexample to forbidding reuse: q=4,L=1, each cell on a line needs three borrowed rails. There are 12 visits but only four original rails; global distinctness among borrowers is impossible, while series reuse solves it.

For each rail, sort its event cells by coordinate j (strict order, original owner exactly once). Connect negative exterior pin to first event's negative port, neighboring events' positive to negative ports, last event's positive to positive exterior pin. An ordinary original event takes its two external old pin occurrences (not an identity unless its old tensor imposes one); each new event is an independent identity on its two catalyst ports prior to substitution. For fixed exterior (x_minus,x_plus), equalities force every segment before the original event to x_minus and after it to x_plus. Both old port values thereby equal the prescribed exterior independently. Every original signed assignment extends uniquely and weights are preserved; replacing the owner by a single shared bit would wrongly enforce equality of arbitrary old pins. This is a fixed wiring proof, not the spectral inequality. For later spectral placement, all events are collinear in that axis, distinct cells separated by three, catalyst radius one and old ports centered; hence the axial count used by 024 applies, and the total marked length is exactly 2rmN_c. The residual transverse excess and homogeneous functional assumption remain those of 024/AR.

Total new catalyst events H_c=rmN_c<=K_N U_i. Each rail with v catalyst visits has v additional identity pairs and v+2 connecting segments (the original event has two port occurrences); unused rail is just its original two segments. Counting all E rails and all segments, #connecting edges=2E+H_c, and E<=W_i<=U_i. Each cut identity has its two endpoint bits plus constant-many incidence bits per connecting edge. Thus O(K_N U_i+E)=O(U_i) extra cut log-count with structural coefficient. No independent guessing of a rail identifier or selecting an arbitrary rail assignment. Every grid uses the same port ordering; after substitution it is a block with d_b q^k b factor slots and the same hardware as every other grid. Existing elementary labels and exterior pins remain distinct, in a deterministically transported order.

## 4. Close the noncircular physical capacity ledger (conditional)
Assume the routing lemma's physical first-child coefficient C_F independent of c and independent of entering compactor capacity C, as 123's lemma gives for fixed layout (first parents themselves always m). At height i+1 first children have physical volume <=C_F U_i<=2 C_F W_i. Delayed calls reaching later heights are nonswitchable, physical=enabled, and by 124, volume from height j<=epsilon_c(h) U_j with epsilon_c(h)->0 uniformly over all active heights for fixed c. Across all j<i+1, sum due <=2 epsilon_c(h) W_(i+1)/8191, even if all due at that height. The initial height physical volume <=W_0 eventually by speed-stage estimate; there are no other newly created height-i+1 calls besides first and scheduled delayed descendants. Choose a structural C>=max(1,2 C_F+2), e.g. rounded integer, before numerical precision. For sufficiently large h for each fixed c, epsilon_c(h)<=1, and total physical <=C W_(i+1). The looser C avoids any circular dependence through d_b or compactor graph degrees. New common blocks preserve equal physical capacities per future height (same fixed list copied d_b q^k times, plus common new calls). Enabled <=200W_i+2epsilon_c(h)W_(i+1)/8191 <= W_(i+1)/16 eventually (indeed slack 512-200 in units W_i). Individual/exposed flag checks survive regrouping as above. This establishes scalar and layout propagation conditional on the stated routing output and initial stage invariants.

Combining §1-3 with 120 and 124, each stage adds at most structural O(U_i) log cut-count (all wider incidence bits), plus control o(U_i), plus inherited retained-hardware bound. Count all potentially invalid cut traces; no assumption that they still represent valid exact computation. Fixed graph degree depends on chosen structural C, not c. Because all later additions sum geometrically, and global descriptor count contributes V^{o(1)}, this supplies structural contribution to C_1 independent of c without using a per-gate O_c estimate for wide data wiring. Error from this layer's exact regrouping/compaction/identity insertion is zero; numerical replacement of parents still requires routing lemma's G,L and discarded spectral estimates. This is a conditional reconstruction of AR 4854–4939 and the interface to 4989–5042, not proof of those spectral premises.

## 5. Reproducible exact finite tests
Python 3 standard library. Small fixed graph has two candidate slots / 16 parents and at most two active; its degrees suffice for these slots only; asymptotic graph existence from 019, not tested here. Grid tests include reuse and independent endpoints; synthetic q bound examples cover admissible integer rail capacities, not full AR scaling. No security targets or external compute.
```python
from itertools import product, permutations
from fractions import Fraction as F
from math import ceil
Z=(0,0,0,0,0,1)  # x0,x1,y0,y1,t0,t1
def tag(b):
    x=b[:2];y=b[2:4];p=b[4:]
    return sorted(p)==[0,1] and tuple(x[i] for i in p)==y
def old(flags,bs):
    return all(tag(b) if f else b==Z for f,b in zip(flags,bs))
# Toy fixed sparse graph (2 candidate slots, 16 parents, <=2 enabled).
G=((1,2),(1,3))
def control(flags):
    selected={};used=set()
    for s,f in enumerate(flags):
        if f:
            j=next(j for j in G[s] if j not in used)
            selected[s]=j;used.add(j)
    return selected
def new(flags,bs,expected):
    if sum(flags)!=expected or any(not f and b!=Z for f,b in zip(flags,bs)):
        return False,None
    matching=control(flags)
    # Full bundle routed along each edge, not independent tags and data.
    outgoing={ (s,j): tuple(v*(matching.get(s)==j) for v in bs[s])
              for s in range(2) for j in G[s]}
    parents=[]
    for j in range(16):
        edges=[outgoing[s,j] for s in range(2) if j in G[s]]
        active=any(t==j for t in matching.values())
        y=tuple(int(any(e[i] for e in edges)) for i in range(6))
        parents.append(y if active else Z)
        if not active:assert y==(0,)*6
    return all(tag(b) for b in parents),(matching,outgoing,parents)
rows=accepts=signed0=signed1=0;alts=0
for flags in product(range(2),repeat=2):
    active=[s for s in range(2) if flags[s]]
    alternatives=[v for v in product(*(G[s] for s in active)) if len(set(v))==len(v)]
    assert tuple(control(flags)[s] for s in active) in alternatives
    alts+=len(alternatives)-1
    for b0 in product(range(2),repeat=6):
        for b1 in product(range(2),repeat=6):
            bs=(b0,b1)
            a=old(flags,bs);v,w=new(flags,bs,sum(flags))
            assert a==v
            assert not new(flags,bs,3-sum(flags))[0] if sum(flags)!=3-sum(flags) else True
            sign=(-1)**(b0[0]+b1[3]+flags[0])
            signed0+=a*sign;signed1+=v*sign
            rows+=1;accepts+=a
assert signed0==signed1
# Independent tag/data assignments can turn two invalid slots into valid parents.
b0=(0,1,0,1,1,0);b1=(0,1,1,0,0,1)
assert not tag(b0) and not tag(b1)
assert tag(b0[:4]+b1[4:]) and tag(b1[:4]+b0[4:])
# Grid fixed by cell slots. Select first 'need' candidate rails per axis per cell.
grids=rails=eqrows=reused=0
for q,k,L in product((2,4),(1,2,3),(1,2)):
    cells=list(product(range(q),repeat=k))
    for need in sorted(set((0,1,(q-1)*L))):
        borrowers={(x,j,z):[] for x in cells for j in range(k) for z in range(L)}
        for cell in cells:
            for j in range(k):
                candidates=[(x,j,z) for x in cells if x!=cell
                            and all(x[a]==cell[a] for a in range(k) if a!=j)
                            for z in range(L)]
                assert len(candidates)==(q-1)*L
                for rid in candidates[:need]:borrowers[rid].append(cell)
        assert sum(map(len,borrowers.values()))==len(cells)*k*need
        grids+=1
        for (owner,j,z),users in borrowers.items():
            assert len(set(users))==len(users) and owner not in users
            assert len(users)<=q-1
            events=sorted([owner]+users,key=lambda p:p[j])
            reused+=len(users)>=2
            # Each borrowed identity has one value; old break has two independent values.
            for left,right,x,y in product(range(2),repeat=4):
                ways=0
                for bits in product(range(2),repeat=len(users)):
                    values=dict(zip(users,bits));cur=left;ok=True
                    for event in events:
                        lo,hi=(x,y) if event==owner else (values[event],values[event])
                        ok &= cur==lo;cur=hi
                    ways+=int(ok and cur==right)
                assert ways==int(left==x and right==y)
                eqrows+=1
            rails+=1
# Fixed q rounding and per-axis capacity in synthetic exact arithmetic.
caps=0
for W,E,r,m,R,K,k in product((64,128,256),(8,16,32),(1,2,4,8),(1,2,3),(2,4,8),(1,3,7),(1,2,3)):
    U=r*m*R
    if W<E or not W<=U<=2*W:continue
    if E%(k*r):continue
    threshold=1+F(2*k*K*W,E)
    q=2
    while q<threshold:q*=2
    assert (q-1)*E//(k*r)>=m*K*R
    assert F(q)<=2*threshold
    caps+=1
print("bundle rows",rows,"accepted",accepts,"signed sums",signed0,signed1,"noncanonical matchings",alts,"grid layouts",grids,"rail chains",rails,"chains reusing rail",reused,"endpoint rows",eqrows,"capacity cases",caps)

```
Observed: 16,384 full bundle/flag rows (81 accepted, equal signed sums 1), 4 alternative noncanonical matching choices across flag patterns, 33 grid layouts, 2,324 rail chains (798 with repeated borrowing), 37,184 endpoint rows, 126 exact q capacity cases. All assertions passed. No floating rounding, no Lean kernel run or synthesized full compiler.

## 6. Next obligation
Continue AR 4945–5043 with exact spectral marked-length cancellation and the old exterior-label permutation, compare 024/120/121 and ET lens. Verify homogeneity/domination hypotheses (rather than repeat Euclidean inequality) and fixed nonrail pin treatment, then reconcile cut bound with exponent and numerical error windows and exact terminal heights. The finite common wiring interface is reconstructed conditional on fixed incoming and retained stage shapes and routing lemma premises. Full acceleration, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global mathematical gap found.
