# Audit 188 — common initial cuts and digit projections
Date: 2026-12-30 (Central). Continuation of audit 187. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read Proposition 6.17 p.373, Definition 6.56 and proof pp.405–407, Theorem 4.16(1) pp.125–126 and 4.14(G)(1–4) p.124, Lemma 3.87 pp.115–116, Definition 3.66 p.91. Historical baseline through Dec.18 unchanged. All assertions about actual cuts are conditional on the manuscript's legal generalized-category realization; independent algebra separated below.

## 1. Source dependency actually checked
[34] *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, Dec.19 2026, [pinned main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L37025), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52.
Freshly fetched lines 37025–37122: critical width evaluation, compatible restrictions, digit/station tags, local length measure, natural prefix projections and multiplicative suffix insertion. Lines 37120–37235: node and product tower, branch labels, radial direct sum, vertical exactness, quotient map epimorphisms and specialization via digits. In particular the local diagram realization is an explicit axiom, not the result of the elementary module computation; matching section width to digit count in the relevant residue gives a digit isomorphism, and evaluation factors through sufficiently tall digits. Lines 37775–37906: kernel of theta composed with Witt Frobenius, regular factors, length calculation, digit capacity bound, node and vertical exact sequence. This is new-claim-track evidence, not a pre-cutoff authority.
Historical comparator: Stacks Project Lemma 10.52.3 [00IV](https://stacks.math.columbia.edu/tag/00IV) (2018 discussion on page), verified additivity of ordinary module length in short exact sequences. It does not prove the nondiscrete integrated length or existence of the local category in [34].

## 2. Both digit/slot projection directions, exact integer slack (independent lemma)
Let R be any commutative ring, P=X+T, positive integers a,d,c, and a truncation ideal J containing T^c. If d>=a+c−1, each binomial term of P^d either has X-exponent >=a or T-exponent >=c. Hence (J,P^d)⊆(J,X^a), giving a natural epimorphism R/(J,P^d)→R/(J,X^a). If a>=d+c−1 apply X=P−T instead, giving the reverse natural epimorphism. The bound is universal and sharp: in Q[X,T]/(X^a,T^c) the monomial X^(a−1)T^(c−1) has nonzero coefficient in (X+T)^(a+c−2), and the same holds for X=P−T with P and X interchanged. Sharpness here does not assert necessity in the particular Witt ring (binomial coefficients can improve divisibility).

Apply to A=A_inf(C_p), J=(Theta_H), H=nh rho, X=p−Theta_g, P=p, T=Theta_g, g=L_p p^j in the BSD convention s_j=p^(−j)r. With coherent Teichmüller powers, T^c∈J for c=ceil(H/g). Thus d−a+1>=ceil(H/g) suffices for rectangle→station, a−d+1>=ceil(H/g) for station→rectangle. These improve the safe bound in [34] 37804ff by one integer digit; no assumptions about regular factors needed for this inclusion. All are maps induced by the identity of the presenting free module, compatible under further quotienting. Distinguish the common quotient (sum of defining ideals) from the two-target fiber product; see audit 159.

For a station on a shell piece r∈(1,p), [34] shift k=−j, rho/r∈[1,1+1/n] by Lemma 3.87 & [34] §15.1.5; H/g=n h (rho/r) s_j/L_p. Suppose d,a are actual rounded orders with |d−nb|,|a−nt|<=1, and M=h sup(s_j)/L_p on the arc. Then d−a+1>=n(b−t)−1, H/g<=nM+M; a sufficient rounded margin is n(b−t−M)>=1+M (and similarly reversed). If a,d already exact mesh integers, the sufficient margin improves to n(b−t−M)>=M−1 (or symmetrically with t−b). In particular the printed strict residue inequalities on p.406 suffice whenever n dominates the moderate reciprocals and errors at that scale. This gives an explicit rounding test, not an assertion of uniformity without the scale hierarchy.

For a single tag, [34] gives length per coordinate aH or dH using regularity of the truncating factor on the factor modules; do not infer equality from just binomial expansion. With ND coordinates and integrated dr/(n²ND r²), the length is ht∫(rho/r)dlog r, or hb∫(rho/r)dlog r. Relative rounding error <=1/n under the stated mesh. In residue the lengths are htL, hbL for log arc length L. Negative j is harmless since p^j is positive rational; shell's end points are discarded at length zero.

## 3. Full-shell critical evaluation (conditional)
Theorem 4.14(G)(3–4), imported by 4.16(1), provides slot proportions and scalar/spectator stability, section containment and critical evaluation identification in the appropriate strictification. With equal thickness t, extend the starting main band to a full log-period L_p; log p−.54>=log 2−.54>0 and a finite/moderate subdivision into equal positive log pieces <=.54 is available if p moderate. Last frequency p times the initial one remains moderate. Shift-shell projection covers once: under x=log s, reduction modulo L_p identifies a half-open interval of length L_p with the shell except the identified endpoints. Different adjacent slots do not overlap except endpoints. If endpoint rounding is necessary the errors must be negligible for the retained length; not an assertion for arbitrary inaccessible bands.

Take total width t L_p and a bar of depth h. Fix any admissible 0<b<t with positive residual margin e=t−b. Let s_max be the largest frequency among the selected bands. Choose a moderate integer m>2h s_max/(e L_p), partition the bar into m equal rational slices of depth h/m (for rational endpoints); order rounding then leaves >e/2 margin. On each slice every station projects onto the digit rectangle of thickness b on its piece. Their radial direct sum is the full-shell rectangle. The composite from the section slice to these pieces agrees with the digit map by computing through a common taller rectangle: all quotient arrows are induced by identity, evaluation factors through digits, so reductions commute. The width-matched digit isomorphism followed by digit truncation is onto. For widths equal only at scale g, this uses the ability to choose a nearby digit count at F with the same width at g and to discard its zero-length difference *at the final common scale*. Equal lengths alone do not produce a map; compatible digit-prefix maps must already exist.

Elementary rank inequality: for f:A→B preserving a suffix A_1→B_1, let I=im f. The sequence 0→I∩B_1→I→im(f on prefix)→0 is exact. Since im(f|A_1)⊆I∩B_1, len I>=len im(f|A_1)+len im(f on prefix). Inductively the image length is at least the sum of the lengths of induced graded images. No equality unless the image on the suffix is the entire intersection. This works in an abelian category with nonnegative additive length. On m slices each graded image has length >=(h/m)b L_p because its composition to the full-shell digit rectangle is epi. Hence len im f>=hbL_p, and the defect from target length htL_p is <=(t−b)hL_p, at the common residue scale (raw model lengths have the rounding errors quantified above). Source and target equal length at the chosen strict scale. If a positive defect D survived, select e with 0<e<t and e h L_p<D, choose m as above and apply the bound: contradiction. This requires e and 1/e both moderate in the scale in which D is positive, enough mesh resolution and a legal m-slice filtration there; arbitrary real tolerances alone would not eliminate a nonzero infinitesimal in a non-Archimedean residue. In the manuscript Definition 3.66, strictification removes zero-length objects: here both kernel and cokernel lengths vanish and strictness gives iso. Same fraction alpha for each cut in source and target plus containment then forces image equality. Wider-section containment under prefix inclusion and evaluation into the targets sandwiches the same cut, conditional on the stipulated compatibility.

## 4. Radial splitting, common images and vertical grading
Fix a full-shell rectangle of digit thickness b positive in residue, section width matching or larger than bL_p, and a cut proportion alpha∈[0,1]. Its matching rectangle cut has length alpha bhL_p and is contained in the wider-section image by prefix compatibility. On a radial partition with arc log length <=.54, choose a main slot over each arc of thickness b+e. Choose station j large enough to make h sup s_j/L_p<e/2 with the reciprocal frequency still moderate; this is possible by choosing the first p^j past the required threshold, with overshoot at most p, provided the required moderate bounds and low-band return eligibility hold. Work through a taller section/rectangle if needed so that the digit projection factors via that slot bar. The cut image in that arc is contained in the projection of the slot cut, hence length <=alpha (b+e)h L_arc. Arbitrariness of e at the correct residue scale gives <=alpha bhL_arc (for alpha=0 already zero). The total image is contained in the direct sum of its arc projections. Since it contains the matching cut, its length is >=alpha bhL_p, while the sum of upper bounds equals alpha bhL_p. Therefore all inequalities are equalities and the image splits as the direct sum in strictification. Same argument for arbitrary allowed finer subdivision with negligible arcs discarded. This is a length squeeze, not a general claim that reductions commute with arbitrary intersections. The same proportion alone does not force radial splitting without the upper image bounds and common containment.

Now take a common tall rectangle covering all active station pieces (increase digit count by Section 2's margin uniformly for a finite/moderate list, assuming the sup is moderate). Its cut maps onto each slot cut. On a common quotient Q, the images of these slot cuts are both the image of that one rectangle cut, because the composites are the identical module quotient. This is valid even if the slot cuts are not A-modules. Lemma 3.87's node quotient on a long bar is A/(X_i^a,X_j^d) in the notation for two station exponents (not the digit modulus), with length and sufficient long-bar depth proved in audit 159. The probability weight from (3.15) is proportional to dlog s_low/s_high for fixed thicknesses, not plain dlog s. The sign change j↔−j matches the [34] convention and that audit. No joint velocity independence follows from this initial-cut equality.

For vertical grading, write the rectangle exact sequence 0→D_rem→D_full→D_pre→0, inclusion by p^i where i prefix digits, and projection D_full→D_rem by reduction in digit count. Write C_full for the cut and C_rem for its onto projection on the remaining-width rectangle, C_pre for onto prefix projection. Stability under p^i follows by projecting an invariant slot cut from a slightly taller compatible slot; p^i commutes with those maps. Thus p^i C_full=incl(C_rem)⊆C_full∩D_rem. Additive lengths and identical proportions give len(C_full∩D_rem)=alpha(len D_full−len D_pre)=len C_rem. Hence equality in strictification. Horizontal transitions use the prescribed exact section subtower, and spectator matrices commute and preserve the corresponding slot cuts, subject to legal cost and specialization at f before coarsening. All statements apply to each cut, with joint legal flags as required. Without p^i stability, lengths/proportions do not identify suffix cuts: take two prefix and two suffix lanes over F2, N sends prefix e1,e2 to suffix e3,e4 and kills suffix; C=span(e1,e4) has correct half-length and projected prefix span(e1), but suffix span(e4) differs from N(C)=span(e3). This is an independent counterexample to an inference without stability, not a counterexample to Prop.6.17 with its hypotheses.

## 5. Exact bounded reproducibility tests
Python standard library. Universal binomial exponent test in a truncated two-variable polynomial ring over F_101, both signs, degrees <101; all nonzero binomial coefficients remain nonzero. Suffix-filtered rank tests for all binary 3x3 maps preserving either coordinate suffix, and vertical suffix tests for all 2-dimensional subspaces having one-dimensional prefix projection in a 4-dimensional binary vector space. The finite examples are ordinary algebra, not tests of the weak-curve realization or real cryptographic systems.
```python
from itertools import product
from math import comb
# Test sharp universal exponent in k[X,T]/(X^a,T^c).
power=0
for a,c in product(range(1,13),repeat=2):
    for d in range(a+c+2):
        survives=any(i<a and d-i<c and comb(d,i)%101
                     for i in range(d+1))
        assert survives==(d<a+c-1)
        survives_reverse=any(i<a and d-i<c and ((-1)**(d-i)*comb(d,i))%101
                             for i in range(d+1))
        assert survives_reverse==survives
        power+=2
# Rank lower bound for a map preserving a suffix S.
def dim(A): return len(A).bit_length()-1
def space(vs):
    A={0}
    for v in vs:A|={x^v for x in A}
    return A
rank=0; strict=0
for cols in product(range(8),repeat=3):
    for k in (1,2):
        S=space(1<<i for i in range(k))
        if not all(c in S for c in cols[:k]):continue
        im=space(cols); sim=space(cols[:k])
        pim={x>>k for x in im}
        assert dim(im)>=dim(sim)+dim(pim)
        strict+=dim(im)>dim(sim)+dim(pim)
        rank+=1
# A 2-layer, 2-lane digit model: N sends prefix to suffix.
# All subspaces of F2^4, identify normalized half-length cuts.
spaces={frozenset(space(vs)) for vs in product(range(16),repeat=4)}
vert=0; unstable=0
for C in spaces:
    if dim(C)!=2:continue
    P={x&3 for x in C}
    if dim(P)!=1:continue
    K={x>>2 for x in C if x&3==0}
    assert dim(K)==1
    NC={x<<2 for x in P}
    if NC<=C:
        assert P==K
        vert+=1
    else:
        assert P!=K
        unstable+=1
print(power,rank,strict,vert,unstable)

```
Observed exit 0: 4320 binomial checks, 256 filtered maps (42 strict rank inequalities), 6 stable and 12 unstable half-length vertical cuts. 4594 total primary cases; strict counter is a subset of the 256 maps. All exact; no floating errors or Lean run.

## Disposition
Independent universal two-way exponent lemma, explicit rounding margin, filtered-rank bound, and scalar-stability counterexample; conditional reconstruction of Proposition 6.17. Prior Lemma 3.87 dependency and [34] local diagram assumptions checked at pinned source. No new decisive global gap. The unresolved legal realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Next §6.5.2 pp.407–409: rectangle hinge/overflow estimate by stacking, axis motion and Frobenius relation factorization (including marker correction sum and exact cancellation), then polynomial interpolation rank bound and joint laws.
