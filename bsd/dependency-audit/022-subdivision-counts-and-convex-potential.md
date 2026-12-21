# Audit 022 — subdivision counts and convex potential

Date 2026-12-21 (Central). Continued from audit 021; finite combinatorics and convex analysis only. No deployed targets.

## Sources and status

Read RESEARCH_CHARTER.md, current Dec 21 log, audit 021; rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged.

Candidate sources, pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [ET], *Euclidean geometry in the asymptotic spectrum of tensors*, Nov 24 2026, [two.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/two.tex), blob 38cda4ec6e76bc5d1da8ca0feb6f9fb0930b446f, whole standalone file (subdivision lemma and proof). As noted in 021, not directly included by the current assembled main.tex. Use its text and label instead of assuming an old section number.
- [AR], *Arithmetic tensor geometry*, Dec 11 2026, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6, 4442–4590 (local substitution, potential, probe-decrease argument). This note checks finite separation and potential regularity; does not certify the full correction-code or descent construction.

Historical literature verified separately 2026-12-21:
- V. E. Beneš, *Optimal Rearrangeable Multistage Connecting Networks*, Bell System Technical Journal 43 (1964), 1641–1656, [publisher DOI](https://doi.org/10.1002/j.1538-7305.1964.tb04103.x). Abstract and bibliographic entry confirm the historical cited recursive-network topic; not a proof of the particular candidate linear-time subdivision.
- W. Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables*, JASA 58 (1963), 13–30, [publisher DOI](https://doi.org/10.1080/01621459.1963.10500830). The particular tail estimate below is derived directly, without relying on a theorem from the candidate.
- D. Oyama, *Differentiability of the Support Function: From Berge and Danskin*, May 17, 2018, [university note](https://www.oyama.e.u-tokyo.ac.jp/notes/DiffSuppFuncEnv05.pdf), sections 1–2; historical envelope-theorem context. Derive the required quadratic remainder and strong-convexity estimate directly below.

## 1. Subdivision lemma, fixed geometry and capacity

Use [ET]'s scale t in (0,1], fixed integer d>=2, n=2^h, D=2^floor(th/(9d)), B=D^9. A list pair of length m has a partial matching with distinct endpoints. Break each side into ceil(m/B) blocks of B indices after canonical padding.

For every color use capacity 4D^8 per block. For a block at any intermediate point, its number of forbidden colors is <=floor(B/(4D^8))<=D/4, since incoming endpoint usage cannot exceed B and each forbidden color consumes capacity. Two blocks together exclude <=D/2 colors. A common admissible color thus always exists. By induction assigning pairs in fixed order leaves every color occupancy <=4D^8. Within each block reserve 4D^8 slots for each of the D colors in a fixed array (length 4B), independently of the matching. Distinct pairs use distinct counters/slots; endpoints of a partial matching are already distinct. The correct corresponding input and output slots can be associated with their unique original pair, so the two outer moves and the intervening per-color partial matching preserve endpoints. The fixed indexing of the intervening lists by (block,color,ordinal) is bijective, on every allocated position, not only occupied ones. This is an abstract injectivity and layout claim.

Each color's next pair of lists has length m'=4D^8 ceil(m/B). When m>=B, 4m/D<=m'<=8m/D. Since D^9d differs from 2^(th) by a constant factor (floor loses <1 in its exponent before multiplying by 9d), the parent m_0=Theta(D^(9d)). Inductively after j splits m_j is between c 4^j D^(9d-j) and C 8^j D^(9d-j) for fixed parent constants c,C. For j<9(d-1) the exponent >=10, so m_j>=B eventually. At j=9(d-1) the exponent is 9, yielding group length Theta(B)=2^(th/d+O(1)). The outer groups already have length 4B. Recursing the nested entering and exiting moves yields 2*9(d-1)+1 stages. At a split, total next-list length D m'<=8m; fixed recursion depth means total length O(m_0), and summing over all parents gives O(n). Fixed relabelings and pads depend on lengths alone. This establishes the fixed geometry and exact distinctness hypotheses employed in audit 021, provided the color choice control is valid.

## 2. Advice existence and size ledger

For one string of even length ell of independent uniform colors, and fixed set S of at most D/4 colors, let X count letters in S. With E[3^X]<=(3/2)^ell, Markov gives

    Pr[X>=ell/2] <= (3/4)^(ell/2).

For D^4 independent strings, probability that some such S has at least D bad strings is <=2^D binom(D^4,D)(3/4)^(ell D/2). Choose ell=48h for positive integer h. Since (3/4)^3<1/2 and D<=2^h, this bound is <2^D D^(4D) 2^(-8hD)<=2^((1-4h)D)<1. Therefore fixed advice strings satisfying the exact combinatorial property exist. This bound is a proof of existence, not a claim of efficient uniform advice generation. Number of advised letters/occurrences O(D^4 h)=O(B) at fixed positive t/d for sufficiently large h.

For the candidate word model, a record of ell=48h mask bits takes a constant number of O(h)-bit words. The source's amortization uses the fact that each failed string is bad for at least one endpoint block, and that each fixed string index fixes that endpoint's residue modulo D^2. Because the matching uses each position at most once, there are at most B/D^2=D^7 uses per indexed string in that block. The block's final forbidden set has <=D/4 colors: fewer than D strings are bad for it. Thus the candidate cost product (number of bad strings)*(uses per string)*(cost per fallback) is bounded by D * D^7 * D = B. The initialization and monotone mask updates count each advised occurrence once, also O(B). Shared table sizes 2^(h/2), 2^(2h/3) words are O(n) along with string/occurrence data; all advice is fixed independent of the matching. Summed over the fixed number of rounds and O(n) total slots, this verifies the stated abstract O(n) word-operation and word-storage ledger under the stipulated unit-cost table/address/bit-word model. It does not demonstrate actual uniform construction of the advice or all low-level implementation details. Deterministic first-choice conventions are necessary if these computations enter a signed contraction; arbitrary valid colorings are not unique.

Consequently the subdivision statement has a reconstructed finite proof with advice, not a uniform algorithm theorem. Setting parent t=1, subdivision factor d=1/t_child (large fixed integer) gives exactly the length and stage factors assumed in audit 021. It remains conditional when used inside the modular spectral argument.

## 3. Local compact separation (conditional)

Let finite list of supply constraints have original caps a_e>=0, including all demanded-pair caps and a connected core tree; demanded positive pair/catalyst list J has L_*=sum_(e in J) a_e>0. Assume the cone of spectral metrics has compact normalized base, continuous distances, all permitted positive scalings, and scale bounded by the sum of distances on a fixed core tree (as stated in the source and preceding audits). Suppose no metric respects all supply caps while attaining all demanded caps; this is positive discrepancy. For nonsingleton labels, max ratio for strictly positive enlarged caps l_e is positive on the normalized base because tree distances have a positive sum there.

Claim: there exist rational l_e>a_e (arbitrarily close to a_e) and L_-<L_* such that, simultaneously on the normalized base,

    sum_(e in J) d_e < L_- max_e(d_e/l_e).

Proof by contradiction: choose l_e decreasing to a_e and L_- increasing to L_*, positive. If all choices fail, divide violating metrics by their positive maximum ratios, so each rescaled distance <=l_e and sum demanded distances >=L_-. The tree bound ensures bounded scales. Compactness of the normalized base times a compact scale interval gives a limit; all supply caps are satisfied, and the demanded sum is >=L_* but each summand <=its demanded cap. Thus all demanded caps are attained; any zero cap has distance zero. Contradiction. This does not require choosing one alternative uniformly over metrics: only a finite list.

For fixed such l_e,L_-, continuity plus compactness gives Delta=min(L_- max_e(d_e/l_e)-sum_J d_e)>0 on the normalized base. Let B_*=max_e max d_e finite. For integer q with q Delta>B_*, the alternative with maximal ratio has floor(q L_-/l_e)d_e >= q L_- max ratio-B_* > q sum_J d_e. Each alternative's assigned length <=floor(q L_-/l_e)a_e<=qL_-<qL_*. These are strict margins, including the effect of rounding. A finite-cover argument on the compact closed subset of price arrays with discrepancy >=fixed epsilon>0 supplies finitely many substitutions: each chosen list persists near its array, with original positive demanded caps staying positive, all actual supply lengths less than its fixed l_e, and length saving remaining strict. The metric inequality only uses the fixed alternative widths, so holds on that neighborhood. Extra newly positive caps need not be demanded in this local operation. This establishes the abstract separation behind the template invocation. The actual integral tensor substitution and two-error code bounds remain prior conditional obligations, not consequences of metric compactness alone.

## 4. Conjugate potential regularity and explicit remainder

For a finite-dimensional real box X, use source normalized inner product <z,x>=n^-1 sum z_i x_i and its norm. Suppose f is differentiable and mu-strongly convex with bounded gradient norm C. Define F_s(z)=max_(x in X)(<z,x>-s f(x)), s>0. Existence by compactness, uniqueness by strict concavity. Denote maximizers x,y at (z,s),(z',s'). Their variational inequalities give

    <z-s grad f(x), y-x> <= 0,
    <z'-s' grad f(y), x-y> <= 0.

Adding and rearranging, use strong monotonicity of grad f to obtain

    mu min(s,s') ||y-x|| <= ||z'-z||+C |s'-s| = A,

with zero difference handled separately. For example isolate s(grad f(y)-grad f(x)) and bound (s'-s)grad f(y) by C|s'-s|; using min only weakens the result.

Evaluate the new maximum at x for a lower bound and old maximum at y for the upper bound. The remainder

    R=F_(s')(z')-F_s(z)-<z'-z,x>+(s'-s)f(x)

satisfies 0<=R<=<z'-z,y-x>-(s'-s)(f(y)-f(x))<=A||y-x||<=A^2/(mu min(s,s')). Hence derivatives (x,-f(x)) and a uniform explicit quadratic remainder for s,s' bounded away from zero. Applies to a nonempty closed box even at transitions of its active faces. No appeal to differentiating an arbitrary maximizer.

For the source f=c_0||x||^2 plus nonnegative multiples of hinge-squares, mu=2c_0 and gradient bounded on the fixed box (number of coordinates O(n) and bounded coordinate heights). Coordinate optimization with z_i>=0 yields z_i>=s grad_i f(x)>=s mu x_i at the upper/interior/lower faces; the lower-face value of that derivative is zero in this separable formula. So x_i>0 forces z_i>0. Above a cap exceeding all gradient coordinates and s<=1, optimal x_i=a_i; reducing z_i to the cap and directly paying the removed amount at a_i preserves the potential exactly. The exact incremental scaling identity F_(s/2)(z/2)=F_s(z)/2 follows by factoring 1/2 from the objective.

**First probe inequality:** by old box optimality, <z/s-grad f(x),y-x><=0. Thus <z/s,y>-f(y)<=F_s(z)/s-D_f(y,x), where D_f is the Bregman divergence. This checks the sign and derivative used in the source's half-restoration argument. A sequence of small steps on a bounded interval of positive s has sum of quadratic remainders O(mesh) if each change is O(mesh), by the explicit bound. The actual interleaved local reductions, uniform margins and correction costs over the entire potential descent are not yet certified in this audit; the identity alone cannot guarantee finite termination.

## 5. Reproducibility

Python 3 standard library; exact Fraction calculations only. List-size recurrences on integers without allocating huge arrays, exact binomial tails for p<=1/4, and explicit scalar quadratic/hinge conjugate at rational parameter pairs. These tests do not reproduce the entire fixed-layout construction or certify the spectral metric hypotheses.

```python
from fractions import Fraction as F
from itertools import product
from math import comb

# Recurrences for child list lengths (integer arithmetic, no large lists).
sizes=0
for D,d in product((2,4,8,16),range(2,6)):
    B=D**9
    for ratio in (F(1,2),F(1),F(3,2),F(2)):
        m=int(ratio*D**(9*d))
        for j in range(9*(d-1)):
            assert m>=B
            child=4*D**8*((m+B-1)//B)
            assert 4*m<=D*child<=8*m
            m=child
            sizes+=1
# Exact tail versus elementary exponential-moment bound.
tails=0
for ell in range(2,42,2):
    for p in (F(0),F(1,8),F(1,4)):
        tail=sum(comb(ell,j)*p**j*(1-p)**(ell-j) for j in range(ell//2,ell+1))
        assert tail<=F(3,4)**(ell//2)
        tails+=1

# Box-constrained conjugate of f(x)=x^2+(x-1)_+^2.
def f(x):return x*x+max(0,x-1)**2
def grad(x):return 2*x+2*max(0,x-1)
def opt(z,s):
    x=z/(2*s) if z<=2*s else (z+2*s)/(4*s)
    x=max(F(0),min(F(3),x))
    return x,z*x-s*f(x)
pairs=0
grid=list(product([F(i,4) for i in range(17)],[F(i,4) for i in range(1,5)]))
for (z,s),(Z,S) in product(grid,repeat=2):
    x,v=opt(z,s); X,V=opt(Z,S)
    dz,ds=Z-z,S-s
    B=abs(dz)+10*abs(ds) # max gradient on [0,3]
    assert 2*min(s,S)*abs(X-x)<=B
    err=V-v-dz*x+ds*f(x)
    assert 0<=err<=B*B/(2*min(s,S))
    pairs+=1
print("list inequalities",sizes,"tail bounds",tails,"conjugate pairs",pairs)

```

Observed:
```text
list inequalities 1440 tail bounds 60 conjugate pairs 4624
```

All assertions passed, no floating-point approximation.

## 6. Next obligation

Continue [AR] 4590 onward (restoration schedule, global routing-length potential, two-error correction communication, finite termination and height/volume accounting), then remaining assembly/controller proof. The abstract subdivision, compact separation (under spectral hypotheses), and convex regularity are reconstructed. Full compressor/acceleration, modular-flat dimension induction, field-extension descent, general [36] comparisons, packet law (4.108) and BSD remain unverified. No decisive global gap established. Historical baseline unchanged.
