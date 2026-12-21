# Audit 023 — potential descent and two-error ledger

Date 2026-12-21 (Central). Continued audit 022; scope: abstract convex inequalities, finite sums and numerical error accounting. No deployed targets.

## Sources and chronology

Read RESEARCH_CHARTER.md, latest Dec 21 log and audit 022. Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged.

Candidate [AR], *Arithmetic tensor geometry*, Dec 11 2026, pinned public revision 25d68c071b4859f800ddbe07a3d51f37830104d2, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6. Read 2775–2865 (substitution lemma, signed digits), 4365–4445 (routing lemma assumptions), 4560–4638 (half-restoration and total length), 4639–4694 (histories and truncations), 4695–4777 (enabled/physical volume and delayed verification). [ET] protocol.tex blob b43f29840dd3f5d34a75da4fdfaf49e3a1b63d2d supplies geometric candidate context audited in 021–022. Historical source: L. M. Bregman, *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*, USSR Computational Math. and Math. Physics 7(3) (1967), 200–217, [DOI](https://doi.org/10.1016/0041-5553(67)90040-7), [university-hosted scan](https://www.lix.polytechnique.fr/~nielsen/Bregman1966.pdf), section 1 checked separately. This historical convexity context is not a result about the candidate spectral hypotheses.

## 1. Conditional half-restoration accounting

Use normalized inner product, fixed box X=[0,a], nonnegative differentiable mu-strongly convex f with f(0)=0, bounded norm of gradient C, and nonnegative bounded demands. F_s(z)=max_X (<z,x>-sf(x)). In audit 022 proved unique maximizer x_s(z), and nonnegative first-order remainder <= (||delta z||+C|delta s|)^2/(mu min(s,s+delta s)). Directly routing any clipped excess at a preserves the sum of length counter S_0 and F_s (for the source separable hinge-square f).

Fix old z,s>0 and maximizer x; assume the probe selection of audit 021 with frozen probes and padding cost P yields, at every subsequently accepted test, (s/2)D_f(y,x)>=P+xi for xi>0. For an initial rounded x, replace xi by a smaller fixed margin to absorb the O(mesh) error in x; bounded Lipschitz gradient and diameter suffice. The uniform liminf assertion from 021 gives such a uniform margin at fixed s, positive excess threshold, and sufficiently small tolerances: otherwise select a diagonal sequence with discrepancies tending to zero, excess bounded below and difference tending to <=0, contradicting the strict liminf. In the outer schedule s takes finitely many fixed positive values. This argument does not assert an effective modulus for the spectral tests.

By old optimality, <z/s,y>-f(y)<=F_s(z)/s-D_f(y,x). With half the original demand and s/2 the starting potential contribution is exactly F_s(z)/2. Pay P once and add the missing half in increments Delta_j of the parameter, sum Delta_j=s/2, with demand increment (z/s)Delta_j. Between increments perform local rounds; assume each failing-test round decreases S_0+F by at least gamma>0, uniformly in numerical precision, and preserves the clipped demand regime. This is the substitution premise, not a consequence of convexity.

For each accepted increment at current parameter r>=s/2, the increase before clipping is at most

    Delta_j (F_s(z)/s-2(P+xi)/s)
       + [2(||z||/s+C)^2/(mu s)] Delta_j^2.

This follows by applying the remainder estimate at r to the displayed direction; clipping preserves the potential including the paid length. Let mesh max Delta_j = m. Sum of squares <=m s/2; total remainder <=m(||z||/s+C)^2/mu. The initial F_s(z)/2 and P plus all increments are therefore <=F_s(z)-xi + this remainder, even without counting additional local decrease. For s fixed positive choose mesh so this remainder <=xi/4. Integer rounding increments by cumulative floors to w-bit units, restoring exact totals, produces at most 1/w coordinate error per cumulative value, <=2/w per difference. With O(n) coordinates and bounded box, each fixed-step cost changes by O(1/w) by the support-function Lipschitz bound; finite capped rounds and fixed mesh give o(1). For sufficiently large g the total is <=xi/4, giving net decrease >=xi/2. This establishes the abstract restoration bound conditional on the uniform tests/reduction premise, not a proof of the whole actual reduction implementation.

**Hard cap without lower bound on S_0.** If within restoration local rounds exceed L (integer) with L gamma>P+B_clip+2xi, finish remaining additions directly and increase r to s. Added demands cost <=<z,a><=B_clip; increased r cannot increase F since f>=0. All prior and remaining exogenous additions are counted in this B_clip budget, not just remaining ones. Therefore the net change relative to F_s(z) is at most P+B_clip-L gamma (the starting half contributes no more than F_s(z) since F>=0), plus rounding; this is < -xi. It is irrelevant whether S_0 has a lower bound; the cap uses an upper bound for all exogenous costs and directly terminates at the cap. A proof that merely invoked monotone decrease with negative-unbounded S_0 would be invalid.

## 2. Outer schedule length bound

Take j(s)=W^-2 min(s^-1,t^-8), t=2^-W, W fixed. Split at t^8:

    integral_0^1 j(s) ds = W^-2(1+8W ln 2)<1 for W>=9,

using ln 2<1. Start zero demands at s=1 (F=0) with padding <=1. Add total unit data demand per data pair on a fine mesh; for accepted excess<=1/2 the directional derivative is the normalized mean data distance <=3/2 (audit 021). Additive increase <=3/2 plus mesh/rounding slack <=2. Lower s from 1 to fixed s0>0 with s0 f(a)<1; derivative with respect to -s is f(x)<=j(s)+1/2 at each accepted increment. On [s0,1] j is continuous Lipschitz, so the mesh upper bound differs from integral by O(mesh); total increase <=2 with slack. Local or completed probe rounds decrease the potential uniformly (conditional on all preceding margins). Final demand payment satisfies <z,a><=F_s0(z)+s0 f(a), so increases by <1 relative to the potential. Total <=1+2+2+1=6 before any additional conservative slack; hence the source's bound 10 is sufficient.

Alternatively without either excess test passing, all data injections cost <=N, all decreases of s cost <=f(a), and final direct completion costs <=B_clip. A hard cap on number of decreasing operations H with H*min(gamma,xi/2)>N+f(a)+B_clip+initial padding+rounding slack suffices to finish directly and still meet the upper bound. Internal restoration caps separately bound its local rounds, so a fixed total padded D_0 follows given the stated structural uniformity. This verifies the logical cap argument, conditional on actual round declines for every histogram and bounded demand widths. In particular D_0 must be fixed BEFORE choosing numerical accuracy; no reordering of quantifiers is permitted.

## 3. Two-error and summary separation

Assume exactly D_0 before/after substitutions on the same external tensor entries, each satisfying the candidate digit lemma (2775–2865), with z=(c+1)U integer. Let E_j=2^z integer tensor + low tensor of infinity norm <=2^-z. Telescoping the *differences* gives high sum divisible by 2^z, hence by 2^(cU), and low norm <=D_0 2^-z<=2^-cU when D_0<=2^U. As U>=V^.9 and D_0 fixed, the last condition holds uniformly for sufficiently large h. Errors removed at earlier stages are kept as errors on the external indices, not processed through later substitutions; applying later maps to error terms would require different estimates. This proof applies equally to arbitrary signs. The integer nature of the high summands is required; untracked denominators cannot be ignored.

For each of D_0 rounds, two independently weighted correction cutoffs <=delta U, and structural per-width code length factor C_corr; extra code length <=2 C_corr D_0 delta U. Fix delta<=1/(2 C_corr D_0), independently of precision, before selecting templates. Then total ordinary length allowance plus correction codes is K+11U, K=2MrmN_c, under the preceding descent bound. The weighted digit lemma must verify its hypotheses on every output entry, including all cut-path settings and scalar exponents, not only valid configurations. In the source O_c(rmn(g+log g)) control bits / U = O_c((g+log g)/g^(1+kappa))=o(1) uniformly as g>=(log h)^2 tends to infinity for fixed c. Structural buffers width O(U) would then give the required 2^O(U) bound independent of c (eventual threshold may depend on c); this is conditional on all buffers and deterministic auxiliary checks actually respecting that width, even after freeing call incidences. This ledger does not independently construct those checks.

For each cell i finite local choices H_i, integer tensor weights A_i(h), and summary sigma_i(h), any global predicate depending only on the tuple of summaries factors after fixing it: sum over retained tuples sigma of a scalar 2^a(sigma) times tensor product over i of sum_(h: sigma_i(h)=sigma_i) A_i(h). This is finite distributivity, including zero sums and signed cancellation; incompatible summary tuples contribute zero. Histograms determine width counts and scalar changes but not order-independent values, so all ordered words within each histogram must be included exactly once in the local sum. This yields the asserted factorization under the summary sufficiency and canonical multiplicity assumptions. Per-cell summaries contain finitely many fixed-denominator totals <=V^O(1); each uses O(h) bits since V=2^h; r<=T=2^((log h)^4)=V^o(1) so total bits V^o(1). Finite counting alone does not prove the claimed Boolean circuit for generating all summaries.

## 4. Conditional length and small-volume arithmetic

From total K+11U, discard retained-summary terms with C_cross<K-U as a **spectral classification**, not a numerical error. Their fixed-history values after scaling layers by 1/M are <=C_cross/M; summation overhead o(U) requires the source sum inequality (audit remains conditional) and log history count O_c(rmn(g+log g))=o(U). Thus for fixed M and large h the spectral bound <=K/M-U/(2M) follows. For other summaries C_cross>=K-U, so same-layer weighted length including t-links and all padding <=12U, simply by subtraction of nonnegative cross length.

Let w(g)=ceil(g^(1+kappa)), g'=floor(tg)-b_0, fixed t>0,b_0, 1<p_0<1+kappa/2. Then w(g')/w(g) tends to t^(1+kappa)<t^p0 and eventually >=(1/2)t^(1+kappa). Per-link last-strip padding <w(g') is covered by the allowance t^p0 w. Under the fixed group capacity counts, full enabled batches of half capacity contribute at most twice the transported bits, <=24U; leftover group overhead divided by U=rm 2^g w(g) is

    O((1+2^g/2^(tg))*2^(floor(tg)-b_0)*w(g')/(2^g*w(g)))
       = O(2^-b_0) uniformly for large g.

The group-count constant must be structural and independent of b_0 for the claimed choice to make the overhead <=U; source fixes groups before b_0. Thus <=25U, permitting public weaker cap 100U; physical volume remains a different quantity. This is arithmetic under the stated capacity and padding hypotheses rather than construction of a circuit.

For delayed height l=Theta(g^(1-d)) with fixed bounds in lemma, choose 0<d<min(1/10,kappa/(C_0+3+kappa)). This is exactly sufficient for 1+d(C_0+2)<(1+kappa)(1-d). A pack of b'~g^(d(C_0+2)) records of O(g) bits fits w(l)=Theta(g^((1-d)(1+kappa))) with asymptotic slack. The claimed per-pass bottom slots O(L+(L/b')(1+log L/l)^C_0)=O(L) follows when L=O_c(2^g polylog g), since (1+log L/l)^C_0=O(g^(d C_0)) and b' dominates. If per-pass expansion factor really is 1+O(b'2^(-2l/3)) plus O(2^l) end padding, then O(g/l)=O(g^d) passes keep this length bound: the product of expansion factors is 1+o(1), and total end padding is o(2^g) because l=o(g). Therefore delayed volume O_c(n polylog g*w(l)*g/l)=O_c(R polylog g*g^(-d kappa))=o(R). This verifies exponent arithmetic, not the detailed stable packing and uniqueness of dummy assignments. Those are implementation premises; audit 019 showed abstract stable lifting separately.

## 5. Reproducibility

Python 3 standard library and exact rational arithmetic. Small scalar convex toy with synthetic reductions (not spectral evidence), finite signed summary-factorization and dyadic telescoping checks.

```python
from fractions import Fraction as F
from itertools import product
from math import ceil
# Pure convex toy: f(x)=x^2, x in [0,1], F_s(z)=max zx-sx^2.
def max_x(z,s): return min(F(1),max(F(0),z/(2*s)))
def val(z,s):
    x=max_x(z,s)
    return z*x-s*x*x
checks=0
for m in (4,8,16,32,64):
    P=xi=F(1,32); s=F(1,2); z=F(1)
    initial=val(2,F(1))
    tot=val(z,s)+P
    dt=F(1,2*m)
    for j in range(m):
        # Synthetic local reduction makes x<=1/2; no actual spectral claim.
        zz=min(z,s)
        change=val(zz,s)-val(z,s)
        assert change<=0
        tot+=change
        z=zz
        x=max_x(z,s)
        assert (1-x)**2/2>=P+xi
        delta=val(z+2*dt,s+dt)-val(z,s)
        # Derivative bound and explicit quadratic remainder for s>=1/2.
        assert delta<=dt*(initial-2*(P+xi))+16*dt*dt
        tot+=delta
        z+=2*dt; s+=dt
        checks+=1
    assert tot==val(z,s)+P
    assert tot<=initial-xi/2
# Finite summary-factorization test using signed integer weights.
items=[(-1,0),(2,1),(3,1),(-2,2)]
def weight(v): return v[0]
summaries=0
for r in (2,3,4):
    for target in range(2*r+1):
        direct=sum(prod for hist in product(items,repeat=r)
                   if sum(x[1] for x in hist)==target
                   for prod in [__import__('functools').reduce(lambda a,b:a*b,map(weight,hist),1)])
        accum={0:-1,1:5,2:-2}
        factored=sum(__import__('functools').reduce(lambda a,b:a*b,(accum[i] for i in keys),1)
                     for keys in product(range(3),repeat=r) if sum(keys)==target)
        assert direct==factored
        summaries+=1
# Integer/dyadic telescoping: signs and tiny errors on common scalar entry.
tel=0
for U,c,D0 in product(range(1,17),range(1,5),range(1,17)):
    if D0>2**U:continue
    z=(c+1)*U
    highs=sum(((-1)**j)*(j+1)*2**z for j in range(D0))
    lows=sum((F((-1)**j,2**z) for j in range(D0)),F(0))
    assert highs%(2**(c*U))==0 and abs(lows)<=F(1,2**(c*U))
    assert F(D0,2**z)<=F(1,2**(c*U))
    tel+=1
print("restoration increments",checks,"summary equalities",summaries,"two-error telescopes",tel)

```

Observed:
```text
restoration increments 124 summary equalities 21 two-error telescopes 888
```

All assertions passed, no floating-point error. The synthetic toy checks numerical inequalities, not the actual existence of local modular replacements.

## 6. Next obligation

Audit [AR] 4778 onward descent/assembly: grouping enabled calls, reserve catalysts and subtracting their lengths, multi-height error and volume recurrence. The conditional restoration, termination and two-error accounting now have explicit proofs, and delayed volume exponents checked. Full machine-level local round realization, precision-independent structural widths, sum inequality application, genuine modular spectral premises, compressor/acceleration, modular-flat dimension induction, field-extension descent, general [36] comparisons, packet law (4.108), and BSD remain unverified. No decisive global gap established. Historical baseline unchanged.
