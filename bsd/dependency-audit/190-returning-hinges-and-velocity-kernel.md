# Audit 190 — Returning hinge equality and measurable velocity kernel

**2026-12-30 (Central); continuation of audit 189.** Target: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §6.5.2, printed pp.409–412, SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. PDF pages match printed pagination here. Only this proof segment is examined. The pre-December-19 baseline is unchanged.

## 1. Independent elementary return and length lemmas

Let p be a prime, π its ordinary Frobenius complex root with |π|=sqrt(p), ζ=π/sqrt(p), Lp=log p. For every δ>0 and integer N≥1 there is n≥N with |ζ^n−1|<δ. Partition the unit circle into M equal half-open arcs. Two among 1,ζ,…,ζ^M lie in one arc, so 1≤q≤M and |ζ^q−1|≤2π/M. Set n=Nq; the telescoping geometric sum yields |ζ^n−1|≤2πN/M. Choose M>2πN/δ. This works for rational or irrational angle, with explicit n≤NM. At fixed arc and starting index j, k=j+n, s_k=p^(−n)s_j, z_k=p^(−n/2)z; the angle z_k/sqrt(s_k)=z/sqrt(s_j) is exactly preserved, whereas the phase error is |zπ^j| |ζ^n−1|. Apply this to both times. Audit 189's conditional uniform phase Lipschitz estimate and pair hinge bound give uniform o(1) hinge change, regardless of rectangle dimensions, at fixed arc and depth.

**Length lemma (independent, arbitrary abelian length category).** For subobjects F,G of E put e(F,G)=ℓ(F)−ℓ(F∩G). If q is an epimorphism with kernel K, then
e(F,G)−e(F∩K,G∩K)=ℓ(qF)−ℓ(q(F∩G)),
by the two image/kernel exact sequences. In particular one must not replace q(F∩G) by qF∩qG (manuscript Example 6.57: two distinct lines in a plane both mapping onto a 1-dimensional quotient). For a vertical projection E'→E_b, with cut images F_b,G_b and remainder kernel cuts F_r,G_r, let J=image(F'∩G'). Then
D=ℓ(F_b∩G_b)−ℓ(J)=e(F',G')−e(F_b,G_b)−e(F_r,G_r)≥0.
This is an identity, not an estimate. If an additional projection to E_t agrees on a horizontal slice with a map from E_b, taking qF_b onto qF_t and qJ into q(F_t∩G_t), we obtain
Δe_t≤ℓ(qF_b)−ℓ(qJ)≤Δe_b+D.
Indeed the first quotient maps onto qF_t/q(F_t∩G_t), and the difference in the second inequality is ℓ(q(F_b∩G_b)/qJ)≤ℓ((F_b∩G_b)/J). No whole-suffix map E_b→E_t is asserted. These identities require compatible cut images and kernels; arbitrary identification by equal dimensions does not suffice.

## 2. Conditional reconstruction of returning-slot argument (pp.409–411)

Use Prop.6.17 and audit 188's projection margins and exactness; use audit 189's thickness infimum for all fixed rational suffix depths h1, nonnegative hinges and uniform phase bound. Suppose a rectangle one-axis normalized hinge falls short by δ>0. The radial grading and the predicted log-uniform mixture allow finite subdivisions with an arbitrarily short subarc retaining deficit at least δ (weighted average); keep original rational depth h>0. On an arc of log length L>0, return as in §1. With s the returning left frequency choose t=Ls, b=(1+L)t and b'=cb where
c>max(1,(1+h exp(L)/(Lp L))/(1+L)).
Then b'−t>h s exp(L)/Lp, so the large rectangle projects over the full suffix. Pick an integer m>h exp(L)/(Lp L²). Slices of depth h/m satisfy b−t=L²s>(h/m)s exp(L)/Lp. These strict inequalities allow mesh rounding at each fixed k by taking the inner mesh limit; the margin tends to zero as k increases, so this is not a uniform finite-mesh assertion. c,m are fixed for the chosen L,h,p and independent of k. b,b',b'−b are all positive in each inner limit. Use the two diagrams in the manuscript: the large rectangle maps to both smaller objects on each full suffix, while the intermediate rectangle maps to the slot on each slice only. Apply §1 to the two hinge threshold cuts. Horizontal kernel identification on cuts and intersections uses Prop.6.17; vertical remainder identification uses scalar stability, not mere length additivity.

Integrate D over the threshold. For a starting suffix of depth h1 and slot total length htL, the normalized integrated defect is

(h1/h)[(b'/t)F_h1(b') − (b/t)F_h1(b) − ((b'−b)/t)F_h1(b'−b)],

where F for this display uses returning motions and all lengths are in standard part. Each F tends to the same infimum for the original times at that suffix depth, by replacing times using the uniform phase estimate and using the thickness infimum. If E_k is the maximum absolute error from the corresponding infimum over the three thicknesses and m suffixes, cancellation of the common infimum bounds the normalized integrated defect by 2c(1+L)E_k, since h1≤h. E_k→0 at fixed L,h,p. Sum over m slices: slot hinge ≤(1+L) inf F_h+o(1), with total defect ≤2mc(1+L)E_k and an additional (1+L) times the small rectangle's hinge error. The lower bound on slot deficit is therefore δ−LH−o(1), H the predicted hinge on that arc. H is bounded on the original arc for the fixed times and threshold; choose L so LH≤δ/4, then select the return and inner limits so combined error≤δ/4. No rate uniform in L is needed.

For the resulting family L→0, (t/s)log(2/L)=L log(2/L)→0. The rational depth is fixed and positive; choose ordinary slots and fixed positive row forms as in Lemma 6.33. The bounded left angles have limits along the outer filter; replacing by those constants is legitimate by the motion estimate (relative shear perturbation Δθ gives row d2 error at most sqrt(2)|Δθ| when frequency ≥s), projection contraction, and hinge continuity. The hypotheses of Lemma 6.33 are thus matched at this step, conditional on the earlier slot/PDF framework: its hinge prediction contradicts a preserved deficit ≥δ/2. In particular this is **not** a separate proof of Lemma 6.33 or of the ambient category. Taking any real offset, equality of stop-loss hinges determines the law: the right derivative of E[(X−a)_+] is −P(X>a), including at atoms. Uniform integrability of squared scores from the earlier bound yields convergence of the second moments, not from hinge convergence alone.

## 3. Tangent flat and layout independence (p.411)

Scale depth, thickness and times by ε>0 (mesh limit first at each ε), then scores by 1/ε. Single-axis law just recovered and asinh linearization give the centered Gaussian mixture with variance 2/s_j at the radial parameter ρ. Since ρ lies in a compact positive interval and j in a fixed finite list, Gaussian second moments are uniformly controlled; the earlier square-overflow/UI estimates must hold for these scaled scores as required by the tangent filter. Parallel line speeds agree by commuting motions; chaining yields the finite-list bound. Invoke conditional Lemma 6.38 (CAT(0), parallel unit-speed-scaled lines and flatness) and Cor.6.44 (chart law on a dual vector space). Equal complex phases already coincide at every fixed ε in standard part by audit 189, so the flat factors through the real plane; 1,π form a real basis in the ordinary case. The chart law is on real linear functionals W, with W(π^j) the j-axis velocity. Enlarging the finite axis list without changing the fixed filter/base does not alter the law on the basis chart. No joint Gaussian assertion is needed.

For any Borel B in the dual plane denote the law by ν_{h,b}(B). Kernel stability for motions identifies whole projected flats whenever base cuts agree, and the chart grading and domination from §6.4.1 (audit 182) apply to the *unnormalized* measures. For fixed h, f(b)=bν_{h,b}(B) is nonnegative additive on positive dimensions, hence monotone and linear by rational squeeze, so ν is independent of b. Horizontal translation and rational suffix grading give the same conclusion for rational h. This uses the joint chart compatibility, not merely the scalar hinge identity. Radial grading now gives ν_I=Σ |I_l|ν_{I_l}/|I| for a finite partition by subarcs in log frequency.

## 4. Measurable-kernel lemma (independent conditional probability argument)

Let x=log ρ/Lp on a fundamental interval of length one (translate origin if necessary); the parameter marginal is uniform. For every sufficiently fine dyadic partition prescribe joint mass 2^(−n)ν_I(B) of W∈B and a dyadic word specifying I. For coarse levels sum fine laws. Radial mixing makes these finite measures consistent, with marginal masses 2^(−n). The state spaces ℝ² (W's values on the basis) and {0,1} are standard Borel, so Kallenberg (2002), Thm 5.14, supplies their countable joint law. The digit map yields uniform x and null dyadic endpoints. Approximate arbitrary intervals by unions of dyadic cells: the discarded mass is at most the discarded Lebesgue length (both sides), proving that the interval joint law agrees with the original arc mixture on all Borel B. By Thms 5.3–5.4 there is a regular conditional law of W given ρ, unique a.e. for this filter/layout-independent chart.

For each fixed integer j and rational a, equality of interval mixtures gives
P(W(π^j)≤a | ρ)=Φ(a sqrt(s_j(ρ)/2))
for almost every ρ, where Φ is the standard normal CDF. Indeed the two bounded measurable functions have identical integrals over all intervals, so agree a.e. Countable intersection over j,a and right continuity identifies the conditional marginal simultaneously: U_j=sqrt(s_j)W(π^j) has law N(0,2) conditionally a.e. This is not inferred from an unconditional Gaussian marginal; W(π^j) alone generally has a nontrivial mixture law. Since sqrt(s_j)π^j=sqrt(ρ)ζ^j, linearity gives exactly
U_{j+k}+U_{j−k}=2 cos(kθ_p) U_j
for every integer j and k≥1 (log s_{j±k}=log s_j∓kLp). This is the recurrence (2.2) for a single chart kernel. Neither layer independence nor independence of separate runs is obtained from this construction.

## 5. Tangent slot comparison (pp.411–412)

Take t/ε→T>0 and depth εh with ordinary mesh rounding performed in the inner limit. Choose B with 0<B<T, let b=εB and m>h sup_I s_j/[Lp(T−B)]. At sufficiently small mesh/ε (nested limits as above), each equal rational horizontal slice projects onto a rectangle of thickness b with strict slack. Translation identifies the slice laws; projection from a taller rectangle and compatible chart cuts give the same flat on the slot, conditional on Prop.6.17 and the chart theorem. On each Borel set A, unnormalized measure domination gives ν_slot(A)≥(B/T)ν_rect(A) in the limit, since the rectangle law is independent of its dimensions. Thus ν_slot is the mixture (B/T)ν_rect+(1−B/T)η for some probability η, and sup_A |ν_slot(A)−ν_rect(A)|≤1−B/T. Sending B↑T proves equality on all Borel sets, with no assumed independence. This argument alone cannot identify laws on intersections of two distinct thickness filtrations.

## 6. Source checks; dated separation

- **Pre-Dec-19 baseline:** O. Kallenberg, *Foundations of Modern Probability*, 2nd ed., Springer 2002, chapter 5, Thms 5.3 (Borel target regular conditional law, a.e. uniqueness), 5.4 (disintegration), 5.14 (projective finite laws on Borel spaces). Public copy examined: https://lms.uoh.edu.iq/admin/ebooks/6552-foundations-of-modern-probability---olav-kallenberg.pdf . The standard Borel hypotheses are satisfied here. Historical recurrence comparator: 2019 Claremont mathematics notes, §4.3, Thm 4.3.1, https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf ; the elementary pigeonhole proof here is self-contained and does not require irrationality.
- **Newer proof claims, not historical premises:** manuscript [34], pinned OpenAI math source commit `25d68c071b4859f800ddbe07a3d51f37830104d2`, `preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex`, blob `3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52`, lines 12448–12491 (hinges), 12530–12595 (squared excess), 37152–37227 (graded diagram and quotient compatibility). Rechecked these lines; this supplies the claimed diagram rules, not independent validation that the proposed generalized category realizes all of them. Target manuscript pp.389–392 Lemma 6.33, Lemma 6.38/Cor.6.44, Prop.6.17 pp.405–407, pp.409–412; audits 182, 188, 189 remain conditional prerequisites.

## 7. Exact reproducibility check (non-cryptographic)

Python 3 standard library; no external dependencies; exact finite subspace dimensions and rational arithmetic. Tests exercise the local categorical inequalities and the elementary margins, not the analytic/category realization. 67 subspaces of F₂⁴; 4,489 ordered pairs, including 1,482 positive vertical defects, 1,498 strict slice inequalities and 2,116 horizontally compatible pairs; 1,392 rational-circle recurrence cases; 81 rational margin cases using 1/(1−L)≥exp(L) for 0<L<1. Total 5,962 primary cases, all passed. No numerical rounding error; no Lean execution.

```python
from fractions import Fraction as Q

def spaces(n):
    out = {frozenset([0])}
    for x in range(1, 1<<n):
        out |= {v | frozenset(y^x for y in v) for v in out}
    return out

def dim(v): return len(v).bit_length()-1
def im(v, mask): return frozenset(x&mask for x in v)
def e(f,g): return dim(f)-dim(f&g)
def delta(f,g): return dim(im(f,1))-dim(im(f&g,1))

V=spaces(4)
R,T=5,9
K=frozenset(x for x in range(16) if x&R==0)
n=positive=compat=strict=0
for f in V:
    for g in V:
        fb,gb,ft,gt = im(f,R),im(g,R),im(f,T),im(g,T)
        j=im(f&g,R)
        deficit=dim(fb&gb)-dim(j)
        assert e(f,g)-e(fb,gb)-e(f&K,g&K)==deficit>=0
        assert delta(ft,gt)<=delta(fb,gb)+deficit
        n+=1
        positive+=deficit>0
        strict+=delta(ft,gt)<delta(fb,gb)+deficit
        tail=frozenset(x for x in range(16) if x&3==0)
        if all(im(v&tail,mask)==im(v,mask)&tail for v in (f,g) for mask in (R,T)):
            compat+=1
            for a,b in ((fb,gb),(ft,gt)):
                assert e(a,b)-e(a&tail,b&tail)==delta(a,b)
print("spaces, pairs, positive vertical defects, strict inequalities, compatible pairs:",len(V),n,positive,strict,compat)
n=0
for d in range(2,31):
    for a in range(d):
        for N in (1,2,5):
            M=12*N
            bins={}
            for j in range(M+1):
                x=Q((a*j)%d,d); i=int(x*M)
                if i in bins:
                    q=j-bins[i]; break
                bins[i]=j
            k=N*q
            r=Q((a*k)%d,d)
            assert k>=N and min(r,1-r)<=Q(N,M)
            n+=1
print("rational circle returns:",n)
n=0
for L in (Q(1,2),Q(1,10),Q(1,100)):
    U=1/(1-L)
    for h in (Q(1,3),Q(1),Q(5,2)):
        for logp in (Q(1,2),Q(1),Q(2)):
            c=int(max(1,(1+h*U/(logp*L))/(1+L)))+1
            m=int(h*U/(logp*L*L))+1
            for s in (Q(1),Q(1,16),Q(1,1024)):
                t=L*s; b=(1+L)*t; bp=c*b
                assert bp-t>h*s*U/logp
                assert b-t>(h/m)*s*U/logp
                n+=1
print("exact strict margins (U >= exp(L)):",n)
```

## 8. Disposition and next task

Independently proved the circle-return bound, length identities and slice inequality, and the measure extension/conditional marginal and TV comparison implications given their explicitly identified premises. The manuscript's hinge equality and velocity chart are reconstructed *conditionally*, not settled unconditionally. Next: §6.5.3 pp.412–414, node/product-tag depth and cut lifting, [34] §16.4.4 kernel-sum and product-cut length bounds, then surviving velocities on nodes before any independence claim. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap found here; no cryptographic target work.
