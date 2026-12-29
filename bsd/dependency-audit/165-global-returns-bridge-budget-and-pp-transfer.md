# Checkpoint 165 — global return heights, bridge budgets and PP transfer

2026-12-29 (America/Chicago). Continuation of [164](164-sampled-clipping-and-remote-support.md); BSD §5.1.2.6 pp.314–316, Theorem 4.14(G)(1)–(7) pp.124–125, forward read §5.2 pp.316–319. Read charter, today's log and latest audit first. Main at intake 0425ba97897353c05c5fe95d1248e06509fc31d6. Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline through Dec.18 unchanged.

**Status:** finite quotient-pullback, joint projection budget, sharp relative marginal loss, PP perturbation and normalized width estimates proved. Reconstructed the implication from prior rank/height lemmas to Theorem 4.14(G), conditional on actual legal categories, stabilization, integral evaluations, twist/lattice realization, uniform selection and the mass input. No independent validation of Theorem 4.14 as an unconditional theorem. No decisive global gap established.

## 1. Normalized section heights and width error (p.315, G1 and G3)

Retain B=2A lambda, common grid of gap sigma, t_i∈(0,B) the selected regular mesh times from 164, J the height at B, J/lambda<=H through g, and P(t_i)>=0 with sigma sum_i P(t_i)<=J/[lambda(1-epsilon)] (epsilon f-negligible). The height of the actual lifted cut at mesh width a_i>=t_i is at most J+(a_i-t_i)P(t_i). When making it a prefix at actual width a>=a_i by an integral bundle isometry, its height is unchanged. For a>0 with a and 1/a g-moderate, a>B at the relevant scale and all the t_i are eligible. The whole section has degree zero (neutral section hypothesis; see p.103 proof of 3.80), so no bottom-score term contributes to normalized flag height. Hence
 h(section flag at a) <= [sum_i sigma (J+(a_i-t_i)P(t_i))]/a
 <= 2AJ/a+J/[lambda(1-epsilon)].
The first term is (2A lambda/a)*(J/lambda), g-negligible as A,1/a and J/lambda are g-moderate and lambda is smaller than any power of g. Thus h<=H through g, including when H is large within its moderate range. As section cut heights are nonnegative, each individual h(cut) <= a*h(flag)/sigma. This does not bound raw individual *slot* cut heights by a positive sum unless the slot's bottom and signed components are controlled.

Rank: define r(t)=len T(t), x(t)=digit rank profile. Formula (5.1) yields for an ideal generated cut G_t(a_i)
 len(G_t(a_i))/a_i = x(t) - [t x(t)-r(t)]/a_i.
Since x is nondecreasing in [0,1], the telescoping expression for r(t) gives 0<=t x(t)-r(t)<=t, so deficit <=B/a_i. If actual lift differs by discrepancy d_i and width a_i is rounded down by at most delta, its normalized rank at width a differs from x(t) in absolute value by at most
 (B+delta+d_i)/a.
This is g-negligible uniformly, by f-negligible clipping discrepancy, delta and B. On a test slot the stabilized image has normalized rank x(t) through f; radial splitting and restriction compatibility of 163 also apply to scalar/spectator actions. Shorter prefixes evaluate into the same cuts in strictification by embedding into a common sufficient width. The rank and degree claims are different: two representatives that agree through f or g can have different raw degree. E.g., ordinary lattices p^m Z_p and Z_p have the same rank-one rational span, but their index is m. This is a classical comparison showing why rank equality alone is insufficient, not a counterexample to the candidate's stated degree hypotheses.

At main slot length mu the giving width a=mu+(2A+1)lambda exceeds mu+B by lambda, much larger than mesh rounding. The evaluated cut is an actual subbundle image, not just a chosen rank-equivalent object. Integral evaluation on the section cut S gives deg S <= deg ker+deg image (pole zero, [34] graph inequality). The kernel lies in a neutral section so its degree <=0. Thus deg image>=deg S. At offset a the canonical upper bounds for all subdegrees and the bound nu*a (nu=horizontal length<=mu/u) on offset change give two-sided g-moderate cut heights also when returning to offset zero; no use of arbitrary degree preservation under strictification.

## 2. Pulling back a smaller competitor (p.315, G2) — finite exact lemma

Let E:A_0→V be the integral evaluation, S⊂A_0 a subbundle with image Y, and Z⊂Y a competitor subbundle. Form S'=S∩E^{-1}(Z). In the underlying abelian category, E(S')=Z, ker(E|S')=ker(E|S), and the induced arrow S/S'→Y/Z is an isomorphism. Proof by kernel/image of the composite S→Y→Y/Z, which is an epimorphism. With induced bundles, the arrow is integral by [34] 13255–13350 (finite pole calculus); thus
 deg(Y)-deg(Z)>=deg(S)-deg(S').
In a common combined increasing score list (use trivial full/zero cuts as needed), the pullback cuts remain nested. Apply this inequality to each cut with its nonnegative score gap. The bottom terms in both height *differences* cancel since each difference uses the same ambient bundle and score list, even if the bottom score is negative. Therefore
 mu (h(Y)-h(Z)) <= a (h(S_flag)-h(S'_flag)) <= a h(S_flag).
The second inequality is section nonnegativity, not monotonicity of ordinary height under arbitrary inclusions. At giving width a, a/mu=1+(2A+1)lambda/mu is one through g. Since mu and reciprocal are g-moderate and H g-moderate, conclude h(Y)<=h(Z)+H through g. This only applies to **literal cutwise inclusion on the combined list at that offset**, as (G)(2) states. Merely rank-zero discrepancy would give a categorical isomorphism but not an integral isomorphism of the two bundles; no corresponding unconditional height inequality follows. If a map has pole p_i rather than zero on the relative quotient, the inequality loses at most sum_i sigma_i p_i/mu, by the graph inequality. This explicit collar permits a uniform pole-error check if needed.

## 3. Critical evaluation and scalar/radix compatibility (p.315, G4)

Definition 3.31 p.52: at a=sum fine lengths mu_j of a moderate disjoint band list (or disjoint selected branch projections), the underlying critical evaluation is an isomorphism; Theorem 3.80 proof p.103 retains it in the final category, even if matching widths are only equal through g. It is integral, **not in general a bundle isomorphism** (p.114 §3.8.2). This is an input of the present proof.

At a positive g-moderate width, let E(S)⊂⊕Y_j through g for the corresponding section cut. By §1 above, both len S and sum len Y_j equal x(t) a through g, uniformly on the legal list. Since E is underlying isomorphism, len((⊕Y_j)/E(S))=0 through g; hence the cuts are identified by strictification. More quantitatively, if |len S-x a|<=e_s a and each |len Y_j-x mu_j|<=e_j mu_j, actual inclusion at an underlying isomorphism gives normalized cokernel <=e_s+max_j e_j. If containment only holds through g, adjoin image to get actual inclusion and account for the additional rank discrepancy before dividing. The common width must have moderate reciprocal; an absolute zero-length object must not be used as a nonzero denominator. Arbitrarily many negligible pieces cannot be discarded without a bound on their total length: for a legally g-moderate list with uniform g-negligible widths, their sum is g-negligible.

For scalar/spectator preservation choose a single disjoint test slot starting at frequency 1, log width about 1/5 and thickness about 5a, with exact critical length or a fine rounding. Anchor starts at R, so this slot avoids anchor. The rule carries scalar image of the source cut into the target cut by evaluation intertwining and known invariance on the test slot. Transfer back by underlying critical isomorphism. Radix maps from disjoint section blocks preserve cuts by inclusion and equality of lengths: their domain cut length is sum of block cut lengths, target same fraction of total width. This requires integral action for the actual width rule. If width condition holds only through g, increase target by a g-negligible collar; prefix inclusion induces an underlying iso in g-strictification, and the sections have equal degree zero so the integral prefix arrow is a bundle iso by pole comparison (p.103). At g-negligible widths the whole object vanishes through g, hence absolute inclusions are trivial; the theorem does not supply normalized rank agreement at division by such width. Uniformity, legal family joins and exactness of the category remain prerequisites.

## 4. Crossing discrepancy from one-sided rebate (pp.315–316, G6)

This is a useful finite budget lemma which does not require a second rebate on the low side. In any finite length category let q:H→⊕ H_i be an epi and S⊂H. Then sum_i len(H_i/pr_i q(S))<=len(H/S). Indeed ⊕ H_i/q(S) maps onto ⊕(H_i/pr_i q(S)), and H/S maps onto the former. Additivity of length proves it. Factorization with q_i at successive quotients has the same effect. It is **essential** that H maps onto the direct sum, not merely each H_i separately. Example in F_2^2: H diagonal line, S=0, two coordinate projections each surjective onto a line, deficits sum 2>1=len H. The candidate explicitly uses radial splitting on disjoint pieces at a prime for this reason.

Let X_i,Y_i denote high projection and low reduction of corresponding return cut on bridge i, I_i common section image. Measure with weights w_i>=0. For any I_i⊂X_i∩Y_i, exact length identity
 Delta(X_i,Y_i) = len X_i+len Y_i-2 len(X_i∩Y_i)
 <= 2 len(X_i/I_i)+|len X_i-len Y_i|.
The coefficient 2 cannot be universally reduced (e.g. two distinct lines in a plane with I=0, both of length 1). If high colength sum <=R and marginal absolute difference <=eta_i B_i where B_i bridge length, then
 sum w_i Delta(X_i,Y_i) <= 2R+sum w_i eta_i B_i
 <=2R+(max eta_i) B_total.
This proves the form of (G)(6) exactly under those hypotheses; (G6) only asks g-moderate additive term and g-negligible relative term, so factor 2 is harmless. No independence of crossings needed.

Marginal bound refinement: high lens L_i→bridge of length B_i with kernel length kappa_i, so len L_i=B_i+kappa_i. Suppose lens cut has fraction x of L_i within relative error e_H, and low cut fraction x of B_i within e_L. Under epi, the high cut loses between 0 and kappa_i. Hence
 |len X_i-len Y_i| <= max(x,1-x) kappa_i + e_H(B_i+kappa_i)+e_L B_i
 <= kappa_i+e_H(B_i+kappa_i)+e_L B_i.
In particular a small lens-bridge kernel ratio to the bridge controls the normalized mismatch; no assumption that cut meets the kernel in the same proportion. The bound max(x,1-x) is sharp as an abstract finite inequality at endpoint loss choices. The fractional lens hypothesis here follows from stable radial proportions in (L), i.e. reciprocal-frequency horizontal length of the cut is the same fraction of that of whole lens (up to uniform rank residue error). Need to normalize before any scale kills B_i; applying (L) at f does so.

For candidate local ratios (p.300), lens/bridge volume factor is
 L_i/B_i=(1+t/(Pw))(1-w/t)^(-1)(exp(r)-1)/r
 with thickness t high, w low, P=p^j and low log length r. For 0<r<=.54 and w/t<=1/2, the elementary inequalities (exp(r)-1)/r<=1+exp(.54)*r/2 and 1/(1-w/t)<=1+2w/t prove ratio-1=O(t/(Pw)+w/t+r) if each factor near 1. This applies to higher powers separately, not a first-power prime count. With remote w~lambda^2, r~lambda^.1, main t and reciprocal g'-moderate and P>=lambda^-7 (p.304, g' with power gap to 1/lambda), t/(Pw)=O(g'-moderate * lambda^5), w/t=O(g'-moderate * lambda^2), r=O(lambda^.1). All relative errors are g'-negligible apart from rounding, controlled at F/f by (L). No prime density estimate needed for this one-crossing ratio.

At a fixed main high slot choose one sufficiently long bar per prime to evaluate supplying section cut; depth can be chosen uniformly f-moderate from the upper crossing ratio Q(2.4)/lambda, bounds on t,w,u and log p. Likewise the number of crossings is f-moderate: each prime power <=Q(2.4)/lambda is an integer, and for one prime disjoint high bands P I carry log lengths at least constant times lambda^.1, so multiplicity bounded by main log length divided by that minimum plus endpoint slack. Place weights over p sum to one. Apply [34] separation with rebate (13645–13684) to the graph of integral E|S onto actual high cut Y; graph degree is deg S, kernel deg nonpositive. This bounds total weighted colength on long bars by R=deg ker+deg Y-deg S>=0 in the stated residue, g'-moderate from §1. **Count each prime once with one common bar**, not once per crossing. The reduced high cut projects onto the direct sum of its projections on the disjoint radial pieces by stability. The joint projection budget above prevents summing the same R anew on each piece. Low and high evaluations of the supplying sections agree on each bridge by (L), so the projected image lies in both cuts through f by specialization and the common-width containment of §3 (use adjoining image for literal representatives). Legal sums of negligible discrepancies over f-moderate depth/count remain f-negligible. Then the displayed discrepancy inequality proves (G6) with 2R+relative error. This remains conditional on long-bar compatibility, exact radial splitting, specialization on actual maps and the legal rebate.

## 5. PP comparison, relative pool normalization (p.316, G5)

For finite-length subobjects Delta(U,V)=len(U+V)-len(U∩V). For any linear projection pi and fixed W, Delta(pi U,pi V)<=Delta(U,V) and Delta(U∩W,V∩W)<=Delta(U,V). Proof: compare both images with the image of U∩V (contained in their intersection), and use epimorphisms from U/(U∩V), V/(U∩V); for intersection use injections of the quotients into those same two quotients. Triangle inequality and the one-at-a-time replacement yield Delta(U∩W,V∩Z)<=Delta(U,V)+Delta(W,Z). Direct sum discrepancies add exactly. Thus for a flattened PP definition with each occurrence receiving an independent copy, the discrepancy between solution images for two predicate lists is at most sum of the occurrence discrepancies, including those of graphs if they change. No independence of predicate values or common law of three flags is needed. The occurrence multiplier is necessary even in a product condition: replacing U by V in k different coordinates changes U^k to V^k with Delta=k Delta(U,V). Count k times, not once. Graph copying and projection are treated as fixed exact operations here, separate from the transfer-vs-operation error in (L).

For a remote low slot and main high slot, apply Lemma 5.3 to first-power crossings only. Keep N high/low frequency ratio, r low and R' high log lengths, w low and t high thickness. With main parameters and reciprocals g'-moderate, N>=lambda^-7, w~lambda^2, r~lambda^.1, the four error terms r/R', w/t, t/(Nw), N^(-.4)/r are bounded respectively by g'-moderate times lambda^.1, lambda^2, lambda^5, lambda^2.7. All negligible at g'. For earlier sharper N≈lambda^-8 up to moderate factor, last power improves to lambda^3.1. This is substitution into **candidate mass lemma**, not an independent prime estimate; [36] RH/ERH input remains unverified. Bridge total B_total=(mu_low mu_high/u)(1+O(eps_mass)). Since mu_low~lambda^2.1 and u<=lambda^8, inverse of this total <=O(lambda^5.9 /mu_high), g'-negligible. Divide using the low u/length scale first, before taking residues.

On high side occurrence-summed height/degree budgets R_H are g'-moderate, including graph pole bounds: graph degree >=domain degree minus pole, as in [34] 13255–13350. Stable predicates and graphs commuting with radial/scalar actions imply stability of PP solutions by equivariance; height bounds refer to actual cuts. On low side return height scaled by u/(mu_low lambda) is g-moderate by (R); thus u/mu_low times unnormalized cut height is lambda times g-moderate = g'-negligible. Canonical degree bound at offset zero under u/mu_low normalization is O(w log(2/r)) (plus separation depth O(w log root discriminant) if used), g'-negligible. For a graph of g'-negligible cost c, pole bound c nu and u nu/mu_low<=1 give a g'-negligible normalized cost. All occurrence sums retain negligibility since PP system size g'-moderate. In [34] 13769–13826 and BSD p.304 the separate projection and meet rebates cancel intermediate degree, leaving height/degree terms plus kernel losses at final lens quotient counted on every tuple copy (audit 162). Normalized bound R_H/B_total + R_L/B_total is g'-negligible: first by large bridge total, second since R_L u/mu_low is negligible and 1/mu_high moderate. Lens kernel part is relative g'-negligible by §4. Each predicate difference has normalized discrepancy g'-negligible by §4 and exact specialization of matrix graphs on bridges. Use triangle inequality with the two transfer-vs-operation defects and the direct PP perturbation lemma to compare transferred solutions, including requested projections. Then (L) and mass formula give original high normalized length equal to its transferred length through g', and exact low preservation gives low length agreement. Tuple normalizations use **one carrier length**, so a system in n copies may have normalized length up to n, and the O(n eps_mass) relative mass error must be retained. No normalization by tuple count or per-crossing average.

On sections take critical slot as in §3, evaluate all section cuts there. A negligible-cost matrix maps into slightly longer prefix; by width rule and intertwining, identify prefix extension via underlying critical iso after coarsening. Graphs of these arrows then agree in strictification; this is a legitimate PP comparison among copies of one section width. For pair laws of two inputs, apply PP to intersection of their cuts on common grids, giving all normalized joint upper-tail lengths. Recover cells by four successive differences (boundary rows included), hence pair law and distances with controlled grid-size error; any total variation bound multiplies uniform tail error by at most four times number of cells. Marginal equality alone not sufficient: on a 2-dimensional vector space two indicator flags can be supported on the same line or on distinct lines; individual fractions 1/2 identical, intersection fractions 1/2 versus 0. PP comparison is precisely additional information needed. Multiple main slots/section widths compare via same remote slot, not by separately picking arbitrary marginal representatives.

## 6. Enlarged scales (p.316, G7), error ledger

Definition 3.12 and §3.3.1 p.35 define power gap: every standard power of g' smaller than 1/lambda. Hence each fixed positive lambda power times a g'-moderate factor is g'-negligible; f remains higher, delta and clipping residue errors survive. The enclosing-band mesh from Definition 3.46 p.70 has B0 within factor 2 of e_.48, e_j=exp((log d)^j) in §3.3.1; 1/B0 is therefore negligible even at f and after multiplication by any fixed power of g'. Outward log-endpoint error <=2/B0 and thickness error <=1/B0 (p.103), so critical-width rounding does not create a new obstruction in these enlarged ranges. The chosen times and sample need not be reselected. In J expectation, anchor slot canonical degrees and offset-B differences divided by slot length are O((B+w_anchor log(2/r_anchor))/u_anchor), with B=2A lambda, w_anchor~2Ak lambda^.98, r_anchor~lambda^.04, k~lambda^(-.005), u_anchor≥R>1; these errors are bounded by moderate factors times positive lambda powers even after dividing the total active length normalization by lambda (B/lambda=2A). Rounding does not increase the height; no claim sigma itself is negligible at *every* enlarged g'. In remote minimization the original accuracy scale, amplitude and grid remain fixed; bounded differences error and bad-sample probability in 164 are unchanged and the latter is smaller than every lambda power. Thus the J/lambda<=H bound goes through g' using its explicit estimates rather than simply transporting a g-negligible statement. Width collars O(A lambda) and reciprocal-normalization errors similarly persist; §4–5 checked mass and bridge error exponents for enlarged ranges. Legal uniform representatives plus allowed index/cardinality rules are still needed. An arbitrary g-negligible error not tied to f or a lambda power cannot be assumed g'-negligible. At g'=1/lambda the argument would fail even for width a~lambda, since B/a need not vanish. The theorem expressly excludes that boundary.

The G conclusions now follow conditionally from audits 161–165. This closes only the internal implication audit of §5.1.2 on the stated hypotheses. The hypothesis burden (actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD) remains.

## 7. Dependencies and source versions

- Uploaded BSD §5.1.2.6 pp.314–316, Theorem 4.14(G)(1)–(7) pp.124–125, Definition 3.31 p.52, Theorem 3.80 proof p.103, §§3.8.2 pp.114–117, §5.1.1 pp.300–301, §5.1.2.2 pp.303–304. §5.2 pp.316–319 forward-read only; Proposition 5.12–5.16 not established here.
- Candidate [34], pinned [source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), checked lines 13255–13350 bundle interval/pole/graph inequalities (including integrality on intervals), 13645–13732 separation rebate and descent of reduction not degree, 13769–13826 PP flattening, 13862–13920 modification rebate, 37120–37290 local diagrams and radix/width rules, 37290–37380 degree/restriction and module hypotheses, 37775–37906 node and layer realization. These are candidate assumptions or deductions, not classical independent theorems. The actual local realizations remain unverified.
- [36] candidate prime input: pinned TeX lines 10226–10255 in [source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L10226-L10255), checked earlier audit 162. RH/ERH input not established; ordinary PNT not enough for stipulated relative error without further quantitative estimate.
- Classical comparators: Stacks Project [Lemma 10.52.3 Tag 00IV](https://stacks.math.columbia.edu/tag/00IV) (short exact sequence length additivity), and [Lemma 12.10.6 Tag 02MS](https://stacks.math.columbia.edu/tag/02MS) (Serre quotient exact functor, essentially surjective and kills precisely Serre subcategory). Fresh checked statements and proof. These explain abstract finite length and categorical steps, not the existence of candidate internal length/degree model or joint legal families. No edits to the dated baseline.

## 8. Exact finite controls

Python 3 standard library. All length spaces are tiny F_2 vector spaces, plus rational mesh profiles and coordinate lattice degree analogues. Not arithmetic security testing or a model of candidate coordinates. Counts are loop checks, not statistical samples. Zero floating-point rounding error; no Lean run.
```
pullback=298; marginal=520; radial=402; bridge=460 (sharp=162); PP=32768; meet=65536; mesh=11970; degree=19683; total=131637
```
```python
from itertools import product, combinations_with_replacement
from fractions import Fraction as F

# All subspaces of F_2^3. Integer labels are bit vectors.
L=[]
for mask in range(1,256,2):
    u=frozenset(i for i in range(8) if mask>>i&1)
    if all(a^b in u for a in u for b in u): L.append(u)
def dim(u): return len(u).bit_length()-1
def join(u,v): return frozenset(a^b for a in u for b in v)
def D(u,v): return dim(u)+dim(v)-2*dim(u&v)
def image(u,mask): return frozenset(a&mask for a in u)
# Pullback isomorphism for nested cuts; also kernel-loss marginals.
pullback=marginal=0
for u in L:
    for mask in range(8):
        v=image(u,mask)
        k=dim(u)-dim(v)
        for z in L:
            if z<=v:
                new=frozenset(a for a in u if a&mask in z)
                assert image(new,mask)==z
                assert dim(new)==dim(z)+k
                assert dim(u)-dim(new)==dim(v)-dim(z)
                pullback+=1
        for s in L:
            if s<=u and dim(u)>0:
                x=F(dim(s),dim(u))
                b=dim(image(s,mask))
                assert abs(b-x*dim(v))<=max(x,1-x)*k
                marginal+=1

# Joint projections onto disjoint output pieces: total colength and bridge discrepancy.
radial=bridge=sharp=0
for s in L:
    for u in L:
        if not s<=u: continue
        for mask in range(8):
            a=image(u,mask); b=image(u,7^mask)
            # Only assert combined surjectivity when ambient actually splits.
            if dim(a)+dim(b)!=dim(u): continue
            assert dim(a)-dim(image(s,mask))+dim(b)-dim(image(s,7^mask))<=dim(u)-dim(s)
            radial+=1
        for v in L:
            if s<=v:
                e=2*(dim(u)-dim(s))+abs(dim(v)-dim(u))
                assert D(u,v)<=e
                if D(u,v)==e and e>0: sharp+=1
                bridge+=1

# Single predicate perturbation under PP operations: intersection with fixed graph, projection.
pp=0
for u,v,w in product(L,repeat=3):
    assert D(u&w,v&w)<=D(u,v)
    for mask in range(8):
        assert D(image(u&w,mask),image(v&w,mask))<=D(u,v)
        pp+=1
# Two independently changing predicates: simultaneous meet bound.
meet=0
for u,v,w,z in product(L,repeat=4):
    assert D(u&w,v&z)<=D(u,v)+D(w,z)
    meet+=1

# Section normalization: exact generation formula using rational monotone profile.
mesh=0
for xs in combinations_with_replacement([F(i,4) for i in range(5)],6):
    for t in range(1,7):
        r=sum(xs[:t]); x=xs[t-1]
        for a in range(t,13):
            rank=r+(a-t)*x
            assert 0<=x-rank/a<=F(t,a)
            mesh+=1

# Degree comparisons for diagonal integral isomorphisms of finite-rank lattices:
# degree = negative valuation on each coordinate. Every cut is a coordinate subset.
degree=0
for source in product(range(3),repeat=3):
    for gain in product(range(3),repeat=3):
        target=tuple(a-b for a,b in zip(source,gain))
        for old in range(8):
            for new in range(8):
                if new&old!=new: continue
                ds=lambda mask:-sum(source[i] for i in range(3) if mask>>i&1)
                dt=lambda mask:-sum(target[i] for i in range(3) if mask>>i&1)
                assert dt(old)-dt(new)>=ds(old)-ds(new)
                degree+=1

print(f"pullback={pullback}; marginal={marginal}; radial={radial}; bridge={bridge} (sharp={sharp}); PP={pp}; meet={meet}; mesh={mesh}; degree={degree}; total={pullback+marginal+radial+bridge+pp+meet+mesh+degree}")
```

## 9. Next obligation

§5.2.1 pp.316–318 and proof in §5.3: transfer of branch matrices and local modulus in Proposition 5.12, affordable lifts and uniqueness of **reductions** (not raw lifts), Proposition 5.14 projection contraction, convexity and cancellation of the height normalization. Then pp.318–319 Proposition 5.16 and Theorem 5.18. Keep actual legal hypotheses, proof obligations and historical sources separate. No paid services, public publication, unrelated repository changes or real cryptographic tests.
