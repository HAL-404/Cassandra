# Audit 119 — Stacked exterior maps, read-only diagonal specialization, and the conditional flat contradiction

2026-12-27 (America/Chicago). Continued checkpoint 118. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), log (f2334d5fa8fb777b2bf43b126a35392fcc3e7299), audit 118 (277a9eb162123b04191305a6d477793e4b4579a8), and prior 025 (9cd5a1a64db378a7d43def57d43c46e14dea4fdc), 026 (717a1668246756c0e6d22aae128080799ad1242a). Starting private main 25176cd165146d5025cf0539315980894c31db8b.

## Provenance and citation resolution

Candidate [AR], Arithmetic tensor geometry, [OpenAI/math pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read 2480–2556 (coordinate barrier and induction), 2668–2714 (accelerator uniformity), 2910–3004 (compressor statement), 3580–3660, 3750–3815 (proof-level dependence on exterior sums, canonical records, advice), 4980–5130 (remaining unsigned count and assembly), 5140–5222, 5280–5345, 5478–5560 (target). Uploaded BSD PDF rehashed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; introduction printed p.11 cites [66, Theorem 5.8] and [67]. No source theorem promoted from candidate status.

Resolved previous audit 026's missing primary historical citation: AR 8038–8040 identifies Kleene, *On notation for ordinal numbers*, J. Symbolic Logic 3(4), 150–155 (1938), DOI https://doi.org/10.2307/2267778 (publisher record https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/on-notation-for-ordinal-numbers/8E7DD0884850CD48531D480762321541). Indexed scan of original article, printed p.153, recovered at https://www.thatmarcusfamily.org/philosophy/Course_Websites/Readings/Kleene%20-%20Ordinals.pdf, extracted lines 148–154. It gives effective specialization of parameters and the existence of an index f of the function obtained by inserting f into the first argument of a partial recursive function. This is the historical functional fixed-point statement; it supplies neither resource bounds nor a literal numerical fixed point for every index transformation. No need to invoke it as a premise in the explicit read-only diagonal construction below. Also checked the directly cited candidate OGeometry diagonal.tex 280–305, blob e69332dc1b12d4c5bc4033b6a38262b9aececb09, same revision: universal machine fixed first, controller bytes passed as input, trace layout fixed before actual bytes. Its finite-field identity is exact, whereas AR uses the separate approximate accelerator/compressor and exact identity Z=I+F. Preserve historical baseline and candidate track separately.

## 1. New simultaneous exterior-map lemma (uniformity alternative)

Audit 026 established the abstract labeled-fiber identity, and 115–118 reconstructed concrete routing, activity, trace and packing. A remaining quantifier issue is whether advice or compressing choices could depend on the eventual controller program; merely having for every u *some* compatible advice does not give a self-parameter controller with advice held fixed. The following construction avoids a choice for each individual u, conditional on the compressor's literal stated domain of arbitrary linear maps with per-output-entry term limits.

For fixed public parameters and fixed universal elementary-factor hardware, let U_h be all h^2-bit padded program strings (invalid opcodes/programs simply reject under the capped interpreter). Let A0(r,b) be the fixed main graph, no controller values baked into its topology. For any q in U_h and exponent j0 in [-V^4,V^4], define the component map on any A of that format
    L_(q,j0)(A)(r)=sum_(d,theta admissible when running code q on (Y,q,d)
                         and j_d+j(theta)=j0) A(r,b_(q,d,theta)).
Its admissibility depends on fixed advice Y and supplied data q, not on any evaluation of A. Assume a fixed advice/graph data package independent of program *values*, as specified in AR 5320–5325, 3811–3814. For clarity avoid a second apparent circularity involving Y itself: the compressor dictionary, motif/shear data and graph packages are determined before the interpreter uses Y. The source proof 3600–3644 uses the exterior map only through its bound on number of summands per row; graph choices and task descriptions are made from graph/parameter data and report strings, not by interrogating L. The dictionary keys encode local trees, integer fields and table rules already fixed by the main graph (3750–3763). Thus the literal construction permits that package independently of the exterior map; *if* one had only a black-box existential compressor with arbitrary map-dependent advice this would remain an additional premise, not a consequence of stacking alone.

Define one stacked operator for each j0 by
    (L^stack_(j0) A)(q,r)=L_(q,j0)(A)(r).
It is a finite linear map by componentwise linearity. Each row has the same upper bound 2^(m+1+q_theta(h)+O(1)) on repeated input-entry summands as in audit 116, where q_theta(h)=V^o(1). There is no factor |U_h| in the row count, since the other q are distinct output coordinates, not terms in that row. In particular m+q_theta=o(X_*) uniformly. Even if an implementation attaches q as a public label in addition to j0, its h^2-bit length is V^o(1), and h^2=o(X_*), since X_*=V^(1+o(1)); this is not a claim that the number 2^(h^2) is V^o(1).

Invoke the compressor for the single family L^stack with exterior label j0, output coordinates (q,r). Its stated precision and unsigned-count bounds are per output entry. The source statement places no cardinality bound on the number of output entries of a linear map; proof 3600–3644 counts row summands only. The stacked family is a conceptual operator, never enumerated or stored as a dense matrix. Its row is interpreted by the same side computation with q as data. This gives all q comparisons simultaneously using nested public parameter choices once. The report strings xi,tau and plan/exponent computation of 2935–2989 depend on j0 and geometry/graph data, not on q outputs. Projecting the expansion to any q coordinate commutes with each linear map, scalar dyadic multiplication and the fixed exponent-window truncation, by finite linearity. Thus one may define F(q) from the same labels/plans for every q; projecting the stacked per-coordinate high/low bounds preserves them, and unsigned paths for that row still include exactly its own labels. This alternative does not add a q register to the main graph or charge an exponential output expansion to the controller. If a stronger unstated hypothesis constrained the output shape of L, the stacked interpretation would need rechecking; the original proof's uniform row-count and fixed graph data suffice for the same conditional conclusion without that variant.

The corresponding first comparison is uniform directly by accelerator statement 2680–2704 (fixed elementary hardware, uniform in all pin assignments), plus audit 025's weighted sum proof. The approximation C,G,L may vary with q; only bounds, topology/advice and the public checking algorithm need to be uniform. We do not need a single C valid for every q. Thresholds and basic exponents for the estimates depend on fixed parameters as allowed; none depends on eventual q values.

## 2. Explicit two-variable diagonal lemma and realization

Separate actual executed program a from data q in the read-only program slot. Write Z(a;q) for the original contraction produced by running code a on (Y,q,d_pub), with capped deterministic execution and legal-output checks as in 5140–5222. Then source Z(q)=Z(q;q). This notation is only for auditing the two arguments, not a new theorem about arbitrary off-diagonal programs.

Construct a fixed plan-writing routine P using only the data slot q and public selector d_pub. It executes this finite sequence:
1. Check a canonical branch tag; the unique identity selector writes fixed legal rail assignments and equality-check programs, exponent zero and ell=0.
2. In the second branch parse exactly one canonical v=(j0,xi,tau_1), validate reports and the exponent window, and produce the main plan from fixed graph/parameter data. Build the side trace *description* with the initialization interval containing (Y,q,j0) and the code of a universal capped interpreter, not an execution of q. The side trace on old labels d_old,theta will simulate code q on (Y,q,d_old) and check its output and exponent. No requirement d_old=d_pub; the two have independent roles.
3. Balance, transfer and pack by audit 118, compute interval routing order by 115, and write worker instructions and auxiliary pins. Copy the specified h^2 input program bits into the initialization checks at their routed positions. The plan generator never calls the side trace or evaluates any F(q) entry. Its own output consists of plan/layout bytes, not their eventual contraction values.

In this construction the fixed program P can be written using q as a read-only formal argument. Its code need not contain its own literal encoding; no infinite self-expansion, and no algorithm searches for a code satisfying Z(q)=I+F(q). A finite common interpreter and fixed procedures suffice, with numeric parameters/graph packages provided as data. Under the source's fixed machine/code assumption, the finite routine has a padded h^2-bit encoding for sufficiently large h; h^2 copying cost is negligible vs m. Audit 118 verifies o(m) controller time and o(L_fac) worker time, basic exponents and disjoint legal pin capacities for every q. These are conditional on the bounded implementation and fixed advice; no actual machine compilation or size verification of P performed. An interpreter must reject invalid codes, noncanonical fields, overflow, any attempt to guess in its deterministic controller and any cap violation. Its simulation of old labels is a finite capped computation even when q=P; because P only builds plans, the simulation does not recursively evaluate those plans. The old selector may itself request a compressed setting, but this yields plan-description bytes during simulation, never an evaluation of those bytes.

For fixed q, exterior rail bits r, and valid public v, construct the following correspondence rather than equating signed totals by assumption:
    intended labeled tuple = (d_old, theta, accepting main history & message assignment)
with old controller acceptance and j_d+j(theta)=j0, and the prescribed nonrail pins. Use 116 for activity/copy and multiplicities, 117 for a unique positive side trace with those output bits, 118 for one checked packed message assignment including forced rail transfers and zero pads, and 115 for deterministic interval label transport. Retain every local nondeterministic choice that is part of an original main history. No added bookkeeping choice is free; each forced record has one encoding. Conversely an accepted worker path and w, with fixed v, determines exactly one such tuple by decoding ordered ports and the side trace; rejection produces nothing. The product of signs is the main history's sign. The canonical selector encodes v only once; any different legal (d_old,theta) giving identical pins stays a separate label. The public weight 2^(j'_v) is applied exactly once, not once per factor. Summing over all intended tuples therefore gives
    Z(P;q)(r) = I(r) + sum_v 2^(j'_v) L_(q,j0(v))(N'_v)(r)
              = I(r)+F(q)(r).
This conclusion rests on the concrete lemmas 115–118 and all named checks; it is stronger than the earlier abstract 026 implication but still conditional on actual main networks satisfying the compressor hypotheses. It is *not* asserting Z(q;q)=I+F(q) for arbitrary q. Now choose q_*=pad(code(P),h^2), which exists independently of these equalities and without searching for a fixed-point index. As executable code q_* is P, Z(P;q_*)=Z(q_*;q_*)=Z(q_*); hence the exact source identity at this particular admissible q_*. The uniform comparisons from section 1 apply to that q_*.

Failure modes: if advice were recomputed after seeing actual q and introduced a further dependence on that code, this argument would require a new uniformity lemma; if P evaluated the side computation while generating its checks, the work cap and finite construction would no longer follow. Likewise replacing independent old labels by the public selector, or demanding Z(q)=I+F(q) at every q, gives incorrect identities. The finite experiment below makes these distinctions concrete. Kleene's historical theorem does not remove any of these resource/encoding prerequisites.

## 3. Barrier application on the original frame, conditional only

Retain the hypothesis M_k and not M_(k+1) of AR's acceleration and compressor, plus the coordinate barrier from the modular shared-label theorem. For the constructed q_* assume the two inequalities established conditionally in 025 and 116:
    Z(q_*)-Zhat(q_*)=C+G+L,
    P_k(C)<=2E-d_* E/2,
    G in 2^(100E) Z entrywise, |L|<=2^(-100E),
    F(q_*)-Zhat(q_*)=2^(20E)g+delta, g integral entrywise,
    |delta|<=2^(-19E).
The exact identity gives I-C=G-2^(20E)g+L-delta. Since E is an integer >=1, the high part lies in 2^(20E) Z, and |L-delta|<=2^(-100E)+2^(-19E)<=2^(-18E). In particular high divisible and low magnitude satisfy the coordinate barrier's 2^(4E) and 2^(-4E) tests, on the same fixed opposite-coordinate terminals (no cross-terminal permutations). Use the distinct notation B_den for denominator exponent, not AR's auxiliary-output cap B. By 025 and accelerator uniformity, B_den <= e h^b+100E for a basic b up to a fixed constant, so with E=Theta(e)=2^(h+o(h)):
    log2(1+B_den/E)=O(log h),
    log2(B_den+1)=O(h+log h)=o(E).
This checks both distinct hypotheses of AR 2500–2523 even if B_den=0. Inserting into the entropy estimate independently reconstructed in 025 gives P_k(C)>=2E-O_k(log h), whereas a fixed d_*>0 and E/log h -> infinity give the contradictory upper bound. For each fixed k, sufficiently large admissible h is all that is needed; no uniform k limit is used. Thus the conditional logical implication to M_(k+1) is sound if the full accelerator, compressor, modular shared-label/coordinate-barrier and bounded signed realization premises hold. It does not prove these earlier premises, and it does not establish any counterexample to BSD.

## 4. Exact finite checks

Python standard library, seed 119, finite abstract program codes and signed tensors only. No actual RAM compiler or recursion engine, no security or external target; the toy routine stores a program-parameter value without performing any recursive evaluation. The comparison with the source uses the logical two-variable specialization rather than claiming this toy realizes the entire candidate. The finite stacked-row map is synthetic; no compressor theorem is tested. No Lean kernel execution.

```python
from itertools import product
from fractions import Fraction as F
from random import Random
rng=Random(119)
# A finite abstract controller alphabet, P=0 is a plan writer.
# Atomic outputs contain an exponent and a pin bit. No plan is executed
# while writing it; q is just stored data.
P=0; codes=range(4); oldlabels=range(5); Vset=range(4)
def run(a,q,d):
    if a==P:
        if d==0:return ('I',0,0,q)
        if 1<=d<=4:return ('plan',d-1,(d+q)%2,q)
    elif (d+a)%4!=0:
        return ('atom',(d+a)%3,(d+q+a)%2,q)
    return None
def pin(rec,theta):
    return (rec[2]^theta, (rec[1]+theta)%3)
def labels(q,j0):
    return [(d,theta,pin(rec,theta)[0])
            for d in oldlabels if (rec:=run(q,q,d)) is not None
            for theta in range(2) if pin(rec,theta)[1]==j0]
def identity(r):return int(r[0]==r[1])
def Fq(q,r,N,j0,jp):
    return sum(F(2)**jp[v]*sum(N[v,r,b] for d,t,b in labels(q,j0[v]))
               for v in Vset if -3<=jp[v]<3)
def contract(Pcode,q,r,N,j0,jp,wrong=False):
    total=F(0)
    for selector in oldlabels:
        rec=run(Pcode,q,selector)
        if rec is None:continue
        if rec[0]=='I':total+=identity(r)
        elif rec[0]=='plan':
            v=rec[1]
            if not -3<=jp[v]<3:continue
            # Check the copied parameter binding before interpreting the old code.
            for d,t,b in labels(rec[3],j0[v]):
                if wrong and d!=selector:continue
                total+=F(2)**jp[v]*N[v,r,b]
        else:total+=rec[2] # primitive toy factor
    return total
cases=diag=off=wrong=0
for _ in range(500):
    R=list(product(range(2),repeat=2))
    N={(v,r,b):rng.randrange(-2,3) for v,r,b in product(Vset,R,range(2))}
    j0=[rng.randrange(3) for v in Vset];jp=[rng.randrange(-4,5) for v in Vset]
    for q,r in product(codes,R):
        val=contract(P,q,r,N,j0,jp)
        assert val==identity(r)+Fq(q,r,N,j0,jp)
        cases+=1
        if q==P:
            assert contract(q,q,r,N,j0,jp)==val
            diag+=1
        else:
            off+=contract(q,q,r,N,j0,jp)!=val
        wrong+=contract(P,q,r,N,j0,jp,True)!=val
# Stacked row maps, including duplicate input indices and signs.
# M is a dyadic divisor in the abstract modular error calculation.
stack=proj=0
for _ in range(400):
    U=range(5); J=range(3); R=range(3); B=range(4)
    rows={(u,j,r):[(rng.randrange(4),rng.choice((-1,1))) for i in range(rng.randrange(8))]
          for u,j,r in product(U,J,R)}
    A={(r,b):rng.randrange(-4,5) for r,b in product(R,B)}
    def row(u,j,r,T):return sum(s*T[r,b] for b,s in rows[u,j,r])
    stackmap={(u,j,r):row(u,j,r,A) for u,j,r in product(U,J,R)}
    assert max(map(len,rows.values()))<=7
    for u,r in product(U,R):
        assert sum(F(2)**(j-1)*stackmap[u,j,r] for j in J)==sum(
            F(2)**(j-1)*sum(s*A[r,b] for b,s in rows[u,j,r]) for j in J)
        stack+=1
        # Reweighted finite compressed expansion; restrict before/after projecting.
        ap={(v,r,b):rng.randrange(-3,4) for v,r,b in product(range(6),R,B)}
        jj=[rng.randrange(3) for v in range(6)];ex=[rng.randrange(-5,6) for v in range(6)]
        a=sum(F(2)**ex[v]*sum(s*ap[v,r,b] for b,s in rows[u,jj[v],r])
              for v in range(6) if -3<=ex[v]<2)
        by={uu:sum(F(2)**ex[v]*sum(s*ap[v,r,b] for b,s in rows[uu,jj[v],r])
                   for v in range(6) if -3<=ex[v]<2) for uu in U}
        assert a==by[u];proj+=1
print(cases,diag,off,wrong,stack,proj)
```

Observed: `8000 2000 5790 7461 6000 6000`. 8,000 two-variable identity checks (2,000 diagonal cases subset); among 6,000 off-diagonal cases, 5,790 show the erroneous generalization Z(q;q)=Z(P;q) fails; in 7,461 cases forcing old selector equal to public selector changes the correct sum. These counterexample counts can overlap the first group. 6,000 stacked linear row identities and 6,000 projection/exponent-window identities independently checked, exact rational arithmetic. All assertions passed.

## 5. Disposition and next proof obligation

Conditional source-level diagonal path completed using 115–119; resolved historical Kleene page reference and supplied alternative stacked-map uniformity argument, explicit argument separation and barrier height check. This is not a global verification: the common graph/dictionary construction independent of exterior maps, full precision-independent unsigned path count, and acceleration/modular geometric premises remain essential, not certified merely by conditional diagonal assembly. Next AR 4989–5041 (compare 023/024): independently verify precision-independent unsigned incidence/path bound before choosing precision c and the final exact tagged-call elimination, including whether catalysts/outstanding cut calls or descriptor multiplicity could change the count; if necessary trace back to AR routing lemma and structural restoration widths. Then bridge to modular-plane existence and BSD packet dependency. Rational modular-plane existence, AR seed, SA, ERH, BSD remain independently unestablished. No decisive global gap found.
