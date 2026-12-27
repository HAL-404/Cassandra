# 121 — Accelerator spectral sum and fixed-exterior SIMD assembly
Date: 2026-12-27 (Central). Continuation from 120; independent BSD pure-mathematics track.

## Source control and scope
Read charter (blob 69cd9bb0086b34a0db82e7916852ed943cd0dada), current log through 120 (blob 2d504a967aa00e543164403da6a14414d2368ae1), audit 120 and comparators 024, 026 and 115. Private repo HEAD fd4c7ca7de713b9214a643c1bbc1a33d7ffd51b8 before edits. [AR] candidate *Arithmetic tensor geometry*, dated 2026-12-11, [source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5044), blob 0a77d073455e0aad605714aed0fc009598b633a6. Relevant lines 593–691 (spectral definition and modsum), 2531–2554 (coordinate frame), 2616–2704 (theorem parameters/statement), 2935–2989 (compression quantifiers), 3876–3925 (stage definition), 4794–4815 (descent hypotheses), 4888–4912 (block merger), 5044–5104 (target), 5141–5175 (subsequent controller budget). Uploaded BSD manuscript directly rehashed and first page reread: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; rank equality claim only, not proof validation.

Historical sources (separate from candidate track): Strassen, *The asymptotic spectrum of tensors*, J. reine angew. Math. 384 (1988), 102–152, DOI [10.1515/CRLL.1988.384.102](https://doi.org/10.1515/CRLL.1988.384.102), cited in AR at p.119 (3.5–3.9); bibliographic record checked at [MaRDI](https://portal.mardi4nfdi.de/wiki/The_asymptotic_spectrum_of_tensors.), original EuDML page inaccessible in this run. Independent authoritative exposition: J. Zuiddam, *Asymptotic spectra of tensors* (2018), [doctoral thesis §1.2](https://eprints.illc.uva.nl/id/eprint/2162/1/DS-2018-13.text.pdf#page=19), directly confirms restriction monotonicity, direct sum additivity, multiplicativity and diagonal normalization. V. E. Beneš, *Permutation Groups, Complexes, and Rearrangeable Connecting Networks*, BSTJ 43 (1964), 1619–1640, [DOI](https://doi.org/10.1002/j.1538-7305.1964.tb04102.x); companion *Optimal Rearrangeable Multistage Connecting Networks*, 1641–1656, [DOI](https://doi.org/10.1002/j.1538-7305.1964.tb04103.x), publisher abstracts rechecked for rearrangeability/symmetric binary-stage architecture; AR cites Section IV Theorem 1. Exact theorem text not reopened; audit 115 gave an independent cycle-color proof sufficient for the binary schedule. No historical baseline changes.

## 1. Spectral aggregation on the actual fixed output frame (proved implication)
Use Ψ for a logarithmic spectral functional (to distinguish from lane count H). For a finite placement S of positive diameter, suppose Ψ(T)=δ(S) log_2 φ(T) for one restriction-monotone additive/multiplicative spectral point φ on tensors grouped at S, as in AR 593–691. For tensors C_i with common local output spaces U_s at each s, form direct sum at each point ⊕_i U_s; define the local map L_s((u_i)_i)=Σ_i u_i. The tensor product of L_s maps the direct-sum tensor (only same-label blocks) to the ordinary sum. Consequently
    φ(Σ_i C_i) <= Σ_i φ(C_i),
    Ψ(Σ_i C_i) <= max_i Ψ(C_i) + δ(S) log_2 m
for m>=1, with Ψ(0)=-infinity. If all C_i=0 or their sum cancels to zero, the upper bound is immediate (m=0 is handled separately). Any nonzero scalar multiple is mutually restrictive with the original tensor by multiplication at one point and the inverse multiplication there; hence dyadic signed coefficients do not add an extra spectral penalty. A zero coefficient contributes zero. Repeated summands count with their original labels. Group multiple rail ends located at the same point into one local tensor factor. Delete trivial one-dimensional output factors after each construction on auxiliary points before applying this direct sum; it is the *common output* support, not a union of intermediate grid locations, that controls the overhead. This is exactly AR 683–691 under its spectral-space compatibility axiom.

For S_k={±e_i:1<=i<=k}, AR 651–655 gives δ(S_k)<=sum of tree edge lengths<=2(2k-1) on an ordinary flat, independently of h, of the number of rails at a point, and of which functional is used. This deliberately avoids needing the sharper common mean-width identification δ(S_k)=Δ_k in AR 822–823. If a support subset is used, insert trivial factors on the full S_k before evaluating. It is permissible to form a single dyadic C as the sum of the discarded tensors even when their constructions use different auxiliary grids, because each discarded tensor has precisely the original pins fixed in advance.

Let j<=J_* be the number of descents, J_* fixed, and use the lemma's uniform δ>0 and per-descent discarded count m_i<=2^{L_i(h)}, L_i(h)=V^{o(1)} uniformly over all permitted stages and pin assignments (AR 4808–4815). Then log_2 m <= log_2 J_* + max_i L_i(h) = V^{o(1)}, for m=Σ_i m_i>0. Since e=TP=2^{h+(log h)^4-A log h} and E=Θ_k(e), this quantity is o(E). For h sufficiently large independent of the chosen functional or fixed nonrail assignment, 2(2k-1) log_2 m<=δ E/2. Therefore the summed discarded C obeys Ψ(C)<=(2-δ/2)E for every ordinary real functional simultaneously; supremum also obeys this bound. If δ varies among the finitely many descent implementations, take their positive minimum provided each is uniform in h and the allowed input stage. This is a uniform bound, not interchange of maximum and integration.

Every discarded term has a dyadic denominator dividing 2^B for some integer B<=e h^c for fixed c, uniformly over the finite stages (enlarge c and threshold if necessary). Their sum still has denominator dividing that common power of two, not a product of denominators. Telescoping exact successive stage differences yields the total C+G+L, with G∈2^(1800E)Z subset 2^(1000E)Z and ||L||_∞<=J_*2^(-1800E)<=2^(-1000E) once log_2(max(1,J_*))<=800E. These are additive errors, not errors multiplied through subsequently shortened stages. If no descent is needed, C=G=L=0. This completes the last aggregation implication missing from 024, conditional on the descent statement, common original output placement, and spectral-space axioms.

Why the spectral-point assumption is essential: the integrated log cut-rank alone need not obey the max-plus bound, as AR 561–581 notes. With three points 0,1,2 and dimension d>1, a label on (0,1) and one on (1,2) each have integrated log cut-rank log_2 d. Place both in distinct direct-sum local blocks at all points. On each of the two threshold intervals the rank of the combined tensor is d+1. The cut integral becomes 2 log_2(d+1)>log_2 d+2 (equivalent to (d-1)^2>0). Here the diameter/width of the three-point line is 2. This is a counterexample to a weakened spectral hypothesis, not to the spectral-point lemma. The source's actual sum law uses additivity of φ, not integration of maxima.

## 2. Block divisibility and stage uniformity (conditional arithmetic)
Take h=2^ℓ, V=2^h, T=2^(ℓ^4), H=2^(Kℓ), P=2^(h-Aℓ). Compression parameter a is asserted before K in AR 2935–2940; choose κ<min(a/10,ε/8), then sufficiently large fixed K, then fixed A as in theorem 2675–2678. Audit 024 already solved the affine recurrence; no repetition. For a stage with Y>e h^(ε/2), the next cap divided by Y is <=h^(-(a-4κ))+h^(4κ-ε/2)<1 eventually. Thus before stopping, Y<=TV=V^{1+o(1)}<=V^1.1 and Y>=e; the size hypotheses of speed/descent remain available. The original product uses b=1; each descent increases log_2 b by O(ℓ^2) (AR 4803–4804, 4908–4912). With at most a fixed J_* descents there is a fixed C_b such that log_2 b<=C_b ℓ^2 for all stages, and b is a power of two dividing T. Hence
    log_2(T/b)>=ℓ^4-C_b ℓ^2>=Kℓ
whenever ℓ^2>=2C_b and ℓ^3>=2K. Consequently H divides T/b, not just T, and grouping entire identical blocks into H lanes is possible. This is arithmetic under the uniform per-descent block multiplier claim; it does not prove the uniform physical merger or local path count.

A similar calculation justifies divisions into grids during stages: a prescribed merger by a power of two of size <=h^c for fixed c consumes <=cℓ additional index bits, while ℓ^4-O(ℓ^2) remain. This addresses power-of-two divisibility only; actual availability of catalyst positions and uniform layouts comes from the descent construction. If A or K grew with h the proof of divisibility or uniformity could fail; the theorem fixes both before h tends to infinity.

## 3. Fixed exterior network and SIMD packaging (proved local representation)
Assume the final trivalent stage has identical fixed block tensor B on b ordered groups of P binary pins, with prescribed setting pins, and a legal descriptor θ determines (i) a bijection from T exterior factor labels to T internal slots and (ii) all block settings. This is the stage condition AR 3876–3895. Number each internal slot by (group, slot-within-block, lane) with lane r in {0,...,H-1} the low log H bits; each group contains H copies of the same b-slot block. This numbering is a fixed bijection because H|T/b. Number exterior factor labels with the same low lane bits. Every rail and nonrail pin position within each factor is moved intact by the permutation of factor labels; no rail-end swapping or change of a pin's within-factor index occurs. Rail locations are the **exterior** fixed coordinates; the bookkeeping permutation does not relocate the output frame of the resulting tensor.

Use the fixed sequence of address-bit switch stages from the binary Beneš proof in 115; depth <=2 log_2 T-1 for T>=2, each layer pairs v and v XOR 2^i. In place of a variable wire graph, use at every address v a deterministic Boolean selector
    y_(v,p) = x_(v,p) if s_v=0, else x_(v XOR 2^i,p)
for each pin position p=1,...,P. The setting s_v is copied from the unique corresponding switch setting, so s_v=s_(v XOR 2^i) at the two addresses. If that equality fails the outputs can duplicate a word instead of permuting it (e.g. on two words choose controls 0 and 1). Legal descriptors supply the pairwise-consistent settings deterministically; do not sum over independent new settings or over alternate routings. For each exterior assignment the switched layer has one internal extension; all P-bit words and all their trivalent mux/copy auxiliaries are forced. The sign stays in the original block. Composition gives the exact descriptor-dependent block contraction as a tensor entry; this holds before any fixed nonrail restriction, so evaluating arbitrary nonrail bits afterwards commutes with the equality. No extra spectral or numerical error results from replacing variable wiring by the fixed stage.

To fit the SIMD definition AR 2656–2667, write v=H d+r and b_i=2^i. The partner is
    (d XOR floor(b_i/H), r XOR (b_i mod H)).
If i<log H, the base vertex stays and a fixed lane XOR is applied; otherwise the base address is XOR-translated and the lane is unchanged. Build copies in separate base input/output vertex layers to avoid ambiguous self-edges, with only fixed displacements. All mux/bit-copy tables are the same at every lane; setting values may vary, but they are supplied as external pins, not variable gates. Unselected values and settings do not give extra witnesses because the mux, fanout, and inactive branches are deterministic. All local gates decompose into trivalent 0/1 tables with bounded overhead (AR 2616–2630). There is no requirement to calculate the permutation efficiently from a changing internal graph; the descriptor's route settings are prepared by the finite cycle-color algorithm.

Each of O(log T) layers uses O(TP) expanded gates/incidences, including fan-out of each switch bit to P muxes (bounded-degree copy tree); entire network O(e log T)=O(eℓ^4). The previous final size <=e h^(ε/2) plus this quantity is <=e h^ε at large h. At most O(T log T) expanded setting pins (even with both endpoints and canonical zeros) are required, and the planning/checking circuitry is T^{O(1)} by 115, so log_2 of both counts is O(ℓ^4)=o(h). If a small configuration list needs H-aligned padding, a factor H=2^(Kℓ) still keeps V^{o(1)} and canonical unused pins must be fixed, not summed. All θ-dependent connections now reside in the settings of one fixed network. Original stage settings/validity/exponent checks are inherited; their V^{o(1)} bound must hold uniformly as assumed in the stage lemma.

A useful downstream budget check: number of base vertices/incidences <=O(e h^ε/H) since they come in H identical copies. Each entry (base vertices, ports, fixed lane displacement, table ID) uses O(log(e h^ε)+log H)=O(h) bits. Explicit bounded-degree base graph listing takes O(e h^(ε+1)/H) bits, within D=e h^(-K+c) of AR 5172–5174 for fixed c>1+ε (allowing slack). The V^{o(1)} descriptor circuit/advice sizes are also o(D), as log D=h+O(ℓ^4). This checks listing capacity, not a uniform algorithm to synthesize the base graph or prove the compressor. The source theorem explicitly allows the fixed hardware and descriptor circuits to depend on the elementary factor.

## 4. Reproducibility
Python 3, standard library. Tests legal switch masks on fixed-bit schedules (all 64 masks at T=4 and 128 seeded masks at each of T=8,16), lane decomposition, fixed-exterior signed products with nonrail bits, a matrix spectral-point instance of sum subadditivity, the cut-integral counterexample inequality, and explicit exponent-divisibility bounds. Distinct T=4 permutations are a subset of the mask tests; row counts include multiple lane groupings. These are synthetic finite mathematical tests, not a compilation of AR or tests on cryptographic targets.
```python
from itertools import product
from random import Random
from math import prod
# Legal fixed-bit switch schedule, output labels carry input addresses.
def levels(t):
    return list(range(t-1,-1,-1))+list(range(1,t))
def routed(values,t,H,settings):
    a=list(values); n=2**t
    for bit,mask in zip(levels(t),settings):
        b=1<<bit; new=[]
        for v in range(n):
            base,lane=divmod(v,H)
            # Express fixed partner as base edge + XOR lane displacement.
            other=(base^(b//H))*H+(lane^(b%H))
            assert other==v^b
            new.append(a[other] if mask[v] else a[v])
        a=new
    return a
def masks(t,choices):
    n=2**t; it=iter(choices)
    for bit in levels(t):
        b=1<<bit; m=[0]*n
        for i in range(n):
            if i&b==0: m[i]=m[i^b]=next(it)
        yield m
def table(u,v):
    # signed order-sensitive two-slot table, each slot = (rail, nonrail)
    a,b=u; c,d=v
    return 0 if a==d and b!=c else (-1 if a*b+c+2*d in (1,3) else 1)
rng=Random(121); rows=0; layouts=0; distinct=set()
for t in (2,3,4):
    n=2**t; q=n//2; depth=len(levels(t))
    choices=product(range(2),repeat=q*depth) if t==2 else (tuple(rng.randrange(2) for _ in range(q*depth)) for _ in range(128))
    for choice in choices:
        settings=list(masks(t,choice))
        perm=routed(range(n),t,1,settings)
        assert sorted(perm)==list(range(n))
        if t==2: distinct.add(tuple(perm))
        for H in (1,2,4,8):
            if H>q: continue
            assert q%H==0
            assert routed(range(n),t,H,settings)==perm
            xs=product(range(2),repeat=2*n) if t==2 else (tuple(rng.randrange(2) for _ in range(2*n)) for _ in range(12))
            for bits in xs:
                values=list(zip(bits[:n],bits[n:]))
                got=routed(values,t,H,settings)
                # internal address = (group*2 + within-block-slot)*H + lane
                r=prod(table(got[(2*g)*H+l],got[(2*g+1)*H+l]) for g in range(q//H) for l in range(H))
                expected=prod(table(values[perm[(2*g)*H+l]],values[perm[(2*g+1)*H+l]]) for g in range(q//H) for l in range(H))
                assert r==expected
                rows+=1
            layouts+=1
assert len(distinct)==24
# Matrix-rank spectral point: common output spaces; direct-sum block merging.
def rank(a):
    return 2 if a[0]*a[3]!=a[1]*a[2] else int(any(a))
checks=0
for a in product((-1,0,1),repeat=4):
    for b in product((-1,0,1),repeat=4):
        c=tuple(x+y for x,y in zip(a,b))
        assert rank(c)<=rank(a)+rank(b)<=2*max(rank(a),rank(b))
        checks+=1
# Exact cut-integral failure: (d+1)^2>4d means 2 log(d+1)>log(d)+2.
counter=0
for d in range(2,101):
    assert (d+1)**2>4*d
    counter+=1
# H divides T/b once ell^4 >= C*ell^2 + K*ell, check safe threshold.
div=0
for C,K in product(range(1,21),range(1,21)):
    ell=1
    while ell**4<2*C*ell**2 or ell**4<2*K*ell: ell+=1
    for L in range(ell,ell+10):
        assert L**4-C*L**2>=K*L
        div+=1
print("legal layout cases",layouts,"signed fixed-exterior rows",rows,"distinct permutations T=4",len(distinct),"rank sum checks",checks,"cut-integral failures",counter,"divisibility bounds",div)
```
Observed: legal layout cases 1024; signed fixed-exterior rows 43520; distinct permutations T=4 24; rank sum checks 6561; cut-integral failures 99; divisibility bounds 4000. All exact integer checks passed; no floating-point error or Lean kernel run.

## 5. Status and next obligation
The final aggregation and fixed-exterior packaging follow from explicit uniform descent/stage hypotheses and spectral axioms. No new obstruction found at this last assembly. This is not proof of the descent lemma, its uniform local geometric construction, or existence of modular planes. In particular 120 identified the independent structural buffer and malformed-trace issue in AR 4653–4663 and 4766–4776. Next audit those source-level corrected block budgets: derive a concrete precision-independent incidence bound using the digit decomposition (including correction widths, local decoding, padding and validation even when calls are cut). Compare 021–023/120 before attempting; either prove a uniform bound, give an alternative deterministic encoding, or isolate a precise missing premise. Full accelerator/compressor, rational modular-plane existence, AR seed, SA, ERH and BSD remain independently unestablished; no decisive global gap proved.
