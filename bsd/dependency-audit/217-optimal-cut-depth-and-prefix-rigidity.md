# Audit 217 — higher-station leakage and prefix rigidity of optimal cuts

2026-12-31 (America/Chicago). Follow-up to audit 216, uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, printed/PDF pp.486–487, §7.6.5. SHA-256 recomputed: `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Also read §7.2.1–2 pp.419–423, §7.2.4 pp.426–427, Prop.7.7 pp.421,429, §3.8.2 p.114 and §7.6.1 pp.479–480. Ordinary inequalities proved below; categorical transfer remains conditional. No change to pre-2026-12-19 historical baseline.

## 1. Higher station: exact leakage estimate

Distinguish original scales (g,f,Ω,G) from the new intermediate station (denote its scales g_h,f_h,Ω_h,W_h,T_h,J_h,R_h). The text requires power gaps between Ω and G and f_h≪W_h≪T_h≪J_h≪R_h≪working_h≪Ω_h. Keep original f in ε=1/f. Let C be an exact tangent maximizer at width b=T_h with x(C)=α, and score H(C)=M. Here H is the *linearized cut score* from audit 216, not manuscript height. Assume H supermodular and every legal cut D satisfies M−H(D)≥(x(D)−α)²/f. For an invertible underlying scalar action a, assume H(aC)≥M−η, aC is legal and |aC|=|C|. By supermodularity,
H(C∨aC)≥H(C)+H(aC)−H(C∧aC)≥M−η.
Hence |aC|−|C∩aC|=|C∨aC|−|C|≤b√(fη). The same directed inequality holds without invertibility if the image score has the lower bound, using the join identity; however equality of lengths and degree comparison may then fail. Approximate optimizer H(C)≥M−ζ instead gives leakage ≤b(√(f(η+ζ))+√(fζ)). If η is J_h-negligible and b,f are J_h-moderate, this length is J_h-negligible: for b≤J_h^B, f≤J_h^F and target J_h^(−N), use η≤J_h^(−2N−2B−F). Supremum over scalar actions requires a joint legal representative or independently uniform η. Multiplication by a moderate summation length preserves negligibility with the corresponding power adjustment. This is stronger than plain standard-part zero: for b=f=K infinite, η=K^(−1), b√(fη)=K, so infinitesimal score loss alone is insufficient.

Why the hypothesis is substantive: p.486 claims negligible pole of a and its conjugate to sections by width return and critical degree; to infer H(aC)≥M−η one needs the subdegree pole bound, center pairing invariant at the retained precision, length preservation, and legality/finite degree. §3.8.2 p.114 gives pole(f^(-1))−pole(f)=deg B−deg A for an underlying isomorphism. This supports the conjugation bookkeeping if both directions are controlled (and compositional pole comparison holds); does not establish negligible conjugation or center preservation by itself. §7.6.1 p.480 claims critical whole degree negligible at J_h for a global band, using the degree formula. We do not infer negligible raw-slot inverse pole from that global statement. Proposition 7.7(3) explicitly requires J_h-negligible leakage under *every* J_h-moderate-cost scalar; the bound above establishes the implication under the stated score-loss assumptions.

For ordinary finite subspaces, leakage r(V|U)=dim(V)−dim(V∩U) = dim((V+U)/U). For endomorphisms A,B, r((A+B)U|U)≤r(AU|U)+r(BU|U) by inclusion in AU+BU+U. Also r(ABU|U)≤r(AU|U)+r(BU|U): map BU to the quotient by U, choose its kernel BU∩U, and note A(BU∩U)⊂AU, leaving at most r(BU|U) additional image dimension. These prove finite stability under sums and compositions provided the constituent errors are uniform and the number of steps moderate; generalization requires exact length and the appropriate maps in the manuscript category.

## 2. Node bound and rebate: conditional reconstruction (p.486)

Let U be evaluation of the optimizer at section width b≥µ, µ slot length. The higher global band length is T_h; critical evaluation identifies the section optimizer with a global cut of length αT_h (requires critical evaluation is an underlying isomorphism and compatibility). Prop.7.7(3) says specializing a global cut of finite degree and required scalar leakage gives length ν times its normalized length, where ν=∫(t/s)d log s for the chosen slot; §7.2.2 specifies |n(C)|=ν|C| in unnormalized lengths, up to T_h-negligible error. If prefix compatibility, specialization and node incidence identify the low-side node image with a subobject of that of this higher cut, then |n(U)|≤ανT_h+e_n with e_n≥0, manuscript e_n=O(W_h^c) for fixed standard c. This requires simultaneous compatibility of the critical optimizer at width T_h with evaluation from b, not an implication of equal normalized fractions alone. Since T_h lies by a power gap above W_h, e_n/T_h is W_h-negligible; this division is indispensable.

For graph Γ of evaluation into the raw slot, assume evaluation integral on the whole section and restricted graph identifies degrees, i.e. deg Γ=deg C. Let K be kernel of projection Γ→U. The separation inequality (§3.8.2 (3.14), [34] §7.5.5) gives
deg Γ + R_b ≤ deg K+deg U,
where R_b=Σ_v n_v d_v(Γ)≥0. If section semistability implies deg K≤0 and raw quotient slope provides deg U≤D_raw (whole raw degree at critical or sufficiently enlarged width), then
deg C≤deg U≤D_raw,  0≤R_b≤D_raw−deg C.
This bounds both raw subdegree and summed graph deficit if deg C and D_raw have W_h-moderate absolute values. A normalized degree bound at g and b moderate at Ω gives that lower bound after multiplying by b if the retained representative survives W_h coarsening. If the graph reduction is contained in the graph of evaluation on the reduced cut, the deficit of filling the reduction of U by that evaluated cut is at most the graph projection deficit (projection of reduced Γ is inside it). This proves the claimed rebate bound under the comparison hypotheses; neither an upper bound on deg U alone nor integrality of an ambient map alone gives these conclusions.

Equation (7.2), §7.2.4, requires a W_h-moderate RAW subdegree, and is a lower bound |n(U)|/T_h≥L(U) up to W_h-negligible error. It is for the admissible slot and cell system; it relies on [34] §§7.5,16.1–16.3 and prime weighting. Thus L(U)≤αν+e_upper, e_upper=e_n/T_h+e_72. This is conditional on all reductions, not an independent proof of (7.2).

## 3. Quantitative prefix lemma (proved)

For a finite sequence of ordered cells of positive frequencies 0<s_1≤…≤s_m, let w_j=1/s_j, capacities µ_j≥0 and successive lengths u_j≥0, with Σµ_j=µ and Σu_j=|U|. In ordinary vector spaces these graded lengths are u_j=dim P_j(U∩ker(P_{<j})); the cumulative sum to j is dim P_{≤j}U by the exact kernel/image sequences. The same holds in an abelian category with additive length, provided the chosen projections form an exact direct sum. Merely using dim P_j U generally overcounts.

Write E_j=Σ_{k≤j}(u_k−αµ_k), E_0=0, L=Σ w_j u_j, ν_grid=Σw_jµ_j. Telescoping gives the exact identity
L−αν_grid=w_m E_m+Σ_{j<m}(w_j−w_(j+1))E_j.
It follows from substituting u_j−αµ_j=E_j−E_(j−1) and shifting the second sum; valid over any ordered field, finite internal lists if representative telescoping is valid. For prefix lower error E_j≥−e (uniform e≥0), all coefficients nonnegative, so
L−αν_grid≥w_m E_m−e(w_1−w_m).
If |ν_grid−ν|≤e_ν and L≤αν+e_upper, 0≤α≤1, we obtain
−e≤|U|−αµ≤[e_upper+αe_ν+e(w_1−w_m)]/w_m.  (**)
For exact hypotheses (all errors zero), |U|=αµ. If all successive frequencies strictly increase, equality further forces E_j=0 for every j, but for repeated frequencies equality of total length alone does not force every graded length αµ_j. If E_j≥0 and w_m>0, even when frequencies repeat, total equality still holds. No need for a mesh-independent lower bound on successive differences; the error in (**) uses telescoping w_1−w_m, not the number of cells.

The p.486 prefix hypothesis is nontrivial: it requires the projection to the first j cells to contain critical evaluation of the smaller-width optimizer, whose length is α times that prefix capacity. Width b must literally be ≥ the required critical width (not only after coarsening); zero-capacity prefixes are automatic, positive-at-higher-scale widths need legal comparisons. If total fractional equality were assumed rather than proved from prefix comparison, the weighted argument would be circular. Counterexamples to weaker hypotheses: w=(2,1), µ=(2,2), α=1/2, u=(0,2) gives a negative weighted difference despite exact total and fails prefix bound. With µ=(4,4), u=(0,3), α=1/4, the total length exceeds αµ, yet L=3=αν_grid; thus node upper plus total lower alone cannot imply total equality. With reversed weights w=(1,2), µ=(4,4), u=(3,0), α=1/4, all prefix excesses ≥0 and total exceeds αµ while L=αν_grid: weight monotonicity essential. These are counterexamples only to relaxed finite implications, not to BSD.

Scale transfer: with s_1,s_m and reciprocals moderate at original Ω, positive µ and reciprocal moderate there, and all three errors negligible at W_h (higher), (**) proves (|U|/µ−α) negligible at Ω; multiplication by s_m or division by µ preserves it. If errors only infinitesimal in standard value, or µ can disappear at Ω, the fraction claim does not follow without a bound relative to µ. For zero-length subbands one should compare absolute length rather than divide. The test on each *whole* subband is needed for splitting; equality of graded pieces or whole length alone does not imply splitting (diagonal line in a two-dimensional direct sum).

## 4. Radial splitting, width transport and degree transfer (p.487)

For a partition of the slot A⊕B let P_A U,P_B U be projections. The injection U→P_A U⊕P_B U has cokernel length d=|P_A U|+|P_B U|−|U|≥0. If each projection length differs from αµ_A or αµ_B by ≤e_A,e_B and whole length differs from αµ by ≤e_0, then d≤e_A+e_B+e_0. Strictification identifies U with the direct sum if d is negligible at the retained scale, provided it is a Serre length quotient. If one piece has zero length, its projection length is zero and the same formula applies. If U_critical⊂U_b for all b≥µ with equal length to this precision, the quotient is negligible; hence all those images are equal in strictification. This uses actual prefix inclusion, not mere equal sizes.

For an Ω-moderate-cost scalar a, choose larger section widths with literal slack for its integral section map; the section optimal cuts are compatible by audit 216's conditional shear argument. Since the evaluations intertwine, the resulting containment aU⊂U holds in Ω-strictification, and applying it also to a^(-1) when allowed gives equality for units. Together with all radial projectors this is exactly depth as specified in Prop.7.7(1), not merely depth at the original f. The choices and diagram maps must be legal uniformly over cuts, widths and radial intervals; the proof of the underlying width/prefix rule still depends on the generalized category.

For the transfer of minimum, at critical width µ the normalized grid degrees and cap must be g-moderate and all cuts deep. Prop.7.7(1) then gives corrected degree = original degree. §7.6.1 gives the placement estimate (7.11) with j=C0 t log(2/l)/s_left, and normalized height error ≤M j: integrate the nonnegative degree gains of the two integral maps into the critical slot, each bounded by its whole gain, assuming whole gains sum ≤µj. If using rounded flags of cap 20M, replace M by the actual cap 20M. Thus the section lower bound has aggregate error at most cap*j + grid error + joint-law penalty error, where audit 216 grid contribution includes 40M/f and λδ²/8 (expected) for normalized joint mass one. It is not sufficient just to know each cut's degree error tends to zero; quantify its total layer-weighted error. The manuscript needs these errors infinitesimal for its thin-slot parameters independently of arbitrary competitor width; reducing only the critical optimizer avoids losing positive widths at G. The formal argument is sound under all indicated bounds, depth, legal width-independence and thin-slot lower/placement premises; none here establishes the full construction.

## 5. Source/prime-counting dependency and alternative conditional bound

The manuscript §7.2.1 p.419 explicitly imports [36, Lemma 3.20], an estimate for θ(x)=Σ_{p≤x}log p with exponent .6, weakened to 2/3. This is a newer Dec.19 claim: public source catalog and history confirm [36] is the companion symmetric-powers RH paper, not historical baseline. [34] (same release) supplies weak-curve degree, family and square-restriction rules. README and source-release links located; neither cited full theorem chain independently reproduced in this checkpoint. URLs: https://github.com/openai/math/blob/main/overview.tex ; https://github.com/openai/math/blob/main/history.md ; https://github.com/openai/math/tree/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026 . No assumption of new RH/ERH proof.

Independent ordinary arithmetic reduction: IF |θ(x)−x|≤C x^(2/3) uniformly x≥2, then for 2≤Ra≤Rb,
|Σ_(Ra<p≤Rb)(log p)/R−(b−a)| ≤ C R^(−1/3)(a^(2/3)+b^(2/3)).
This is immediate subtraction at endpoints. Changing closed/open endpoints adds at most (log(Ra)+log(Rb))/R. For endpoints and reciprocals J_h-moderate and R_h above J_h by a power gap, these are J_h-negligible, even after moderate products and sums (requires standard uniform constant C). The factor in §7.2.4 p.427 for a cell with log-width ℓ≤C_ℓ δ², δ=1/J_h, equals
(1−4δ)/δ · [exp(δ−ℓ)−1]/s_j.
If 0<δ≤min(1/8,1/(2 max(1,C_ℓ))), multiply e^z−1≥z for z≥0 and e^δ−1≤δ+δ² for δ≤1: this coefficient lies between (1−(4+C_ℓ)δ)/s_j and (1+δ)/s_j. The cell prime-count error must also be multiplied by (1−4δ)/δ and summed with cell lengths; this is negligible at W_h with the stated power gaps and moderate sizes. Boundary cell capacity, rebate and representation still require separate estimates, so this is not a proof of (7.2).

Historical alternative only conditional on classical RH: L. Schoenfeld, “Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II,” Mathematics of Computation 30 (1976), 337–360, Thm.10, gives an explicit O(√x log²x) bound under RH; hence O(x^(2/3)) with a standard constant (log²x/x^(1/6) has finite maximum over x≥2). The publicly indexed article scan was checked; AMS publisher search blocked by robots. https://electronicsandbooks.com/edt/manual/Magazine/M/Mathematics%20of%20Computation/1960-2002/pdf/1976_v030_n134/2005976.pdf . This conditional result cannot be used as unconditional historical evidence. For the proved discrete Abel identity, NIST DLMF §2.10(ii), Eq.2.10.9, https://dlmf.nist.gov/2.10.E9 , cites Olver (1997), pp.295–299; dated UC Davis note, “Abel Partial Summation Formula,” Jan.28 2012, Eq.(1), https://www.math.ucdavis.edu/~tracy/courses/AbelSummation independently displays the telescoping form. Historical dated references segregated from Dec.19 claims; source access 2026-12-31.

## 6. Exact finite evidence

Python standard library; rational arithmetic only, finite subspace lattices over F2, no elliptic-curve or cryptographic target. 100,000 weighted prefix/robust-bound cases, 3,760 exact-rigidity subcases, 1,072 projection splitting cases, 1,280 scalar-map pairs (two leakage inequalities each). Total 106,112 enumerated check cases, including the rigidity subcases (not disjoint). No floating error or Lean run. Code and output:

```python
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
counts=[0]*4
# Three cells, capacities 0..3; all feasible integer increments.
for mu in product(range(4),repeat=3):
    for u in product(*(range(m+1) for m in mu)):
        for alpha in (F(0),F(1,3),F(1,2),F(2,3),F(1)):
            E=[sum(u[:k])-alpha*sum(mu[:k]) for k in range(1,4)]
            e=max(0,-min(E))
            for w0 in combinations_with_replacement(range(1,5),3):
                w=w0[::-1]
                D=sum(wj*(uj-alpha*mj) for wj,uj,mj in zip(w,u,mu))
                assert D==w[-1]*E[-1]+sum(E[j]*(w[j]-w[j+1]) for j in range(2))
                assert D>=w[-1]*E[-1]-e*(w[0]-w[-1])
                # D<=eta is always true for eta=max(0,D).
                eta=max(F(0),D)
                assert -e<=E[-1]<=(eta+e*(w[0]-w[-1]))/w[-1]
                counts[0]+=1
                if not e and D<=0:
                    assert E[-1]==0
                    if w[0]>w[1]>w[2]:
                        assert E==[0,0,0]
                    counts[1]+=1
# F2^4 subspaces: construct by successive joins with lines.
L={frozenset([0])}
for a in range(1,16):
    L |= {u|frozenset(x^a for x in u) for u in L}
assert len(L)==67
dim=lambda u:len(u).bit_length()-1
proj=lambda u,m:frozenset(x&m for x in u)
for u,m in product(L,range(16)):
    p,q=proj(u,m),proj(u,15^m)
    defect=dim(p)+dim(q)-dim(u)
    split=frozenset(a^b for a in p for b in q)
    assert defect>=0 and u<=split and dim(split)-dim(u)==defect
    assert (defect==0)==(u==split)
    counts[2]+=1
# leakage of composition and additivity under sum for linear maps
# all endomorphisms of F2^2.
L2=[frozenset([0]),frozenset([0,1]),frozenset([0,2]),frozenset([0,3]),frozenset(range(4))]
maps=[(0,a,b,a^b) for a,b in product(range(4),repeat=2)]
image=lambda u,A:frozenset(A[x] for x in u)
leak=lambda u,v:dim(u)-dim(u&v)
for u,A,B in product(L2,maps,maps):
    assert leak(image(u,tuple(A[B[x]] for x in range(4))),u)<=leak(image(u,A),u)+leak(image(u,B),u)
    assert leak(image(u,tuple(A[x]^B[x] for x in range(4))),u)<=leak(image(u,A),u)+leak(image(u,B),u)
    counts[3]+=1
print(counts,sum(counts))
```

stdout: `[100000, 3760, 1072, 1280] 106112`.

## Verdict and next task

Reconstructed p.486–487 through conditional transfer of minimum. Proved quantitative leakage, exact weighted-prefix bound, finite splitting and scale-error bookkeeping; no actual realization of the legal category, [34]/[36] chain or all-dimensional modular seed established. No global contradiction and no independent validation of AR/AH/SA, ERH or BSD. Next: §7.6.6 pp.487–488, varying translation at low frequency: legal observable, spectator permutation invariance, swap identity §6.2.2 / Lemma 6.12, averaging and uniform grid/relaxation error. Keep historical baseline unchanged.
