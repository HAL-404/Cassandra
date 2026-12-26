# 100 — Affine Hermite substitution and final fraction budget

Date 2026-12-26 (Central). Continuation of 099; starting main 831428f501aecc31957ae20885396c719d8dc210. **Independent conditional algebra; explicit small-interpolant family over Gaussian integers.** No proof of BSD or of model existence is implied.

## Provenance

Charter, current 2026-12-26 research log (blob ee614b9a5fafa284da6470827c1b6916cbbd3fcc), and audit 099 read before edits. Public candidate lsernau/abc-lean pinned commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [Interpolant/Fractions.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Interpolant/Fractions.lean), blob 00c1e5d912bafd6400cb6c30df5cca61b2b4734a, lines 167–216 substitution; 228–250 SmallInterpolants; 292–310 IsCentre and log bound; 349–393 construction; 403–431 multiplication; 438–463 large E; 471–514 division.
- [Interpolant/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Interpolant/Defs.lean), blob 7ae72b4bfff97115294650a95715d89bac102c45, HasInterpolant and IsFarChain.
- [CriticalValue/Defs.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/CriticalValue/Defs.lean), blob 77f7395f9392a6d3a37f8d3652974f71696cee5c, weighted house norm and critical value definitions.
- Historical mathematical dependency: NIST DLMF §4.6(ii), [equation 4.6.7](https://dlmf.nist.gov/4.6.E7), version 1.2.9 released 2026-12-15; binomial expansion for arbitrary complex exponent and |z|<1. The formula predates cutoff (DLMF notes Hardy 1952 pp. 476–477, not separately consulted). Use only its formal Taylor coefficients in §4. Historical baseline files not modified.
- Uploaded BSD manuscript was rehashed: SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, unchanged. Text extraction: no "Witt vanishing" or "small interpolant" hits; generic interpolation occurrences are not an identification of this dependency with that manuscript. Candidate source is treated separately, not as a premise of BSD.

## 1. Weighted substitution (exact)

Let F be a number field, y=(y_i) finite, y_i integral, with house H(y_i)=max over embeddings of |σ(y_i)|. Write L_y(P)=Σ_e |c_e| Π_i H(y_i)^{e_i} for P over Z (0^0=1), and L_1 for ordinary coefficient length. Evaluation ideal m_y=(T_i-y_i) in F[T]. Order n interpolation of a value v means P-v∈m_y^n. For a point τ and affine integral polynomials φ_i with φ_i(τ)=y_i, substitution sends each T_i-y_i to m_τ, hence m_y^n into m_τ^n (also for n=0, where the condition is vacuous). Thus the substituted polynomial Q=P(φ) still interpolates v to order n. Its total degree is at most deg P. Since coefficient convolution and the triangle inequality imply L_1(AB)≤L_1(A)L_1(B), we have

L_1(Q) ≤ Σ_e |c_e| Π_i L_1(φ_i)^{e_i} ≤ K^k L_y(P)

provided deg P≤k, K≥1 and L_1(φ_i)≤K H(y_i). In fact the first sum is the coordinatewise sharper budget; K may be chosen separately for each coordinate rather than globally, and the actual degree can replace k. No term-count error is incurred because the **weighted sum**, not merely maximum coefficient, is bounded at input. The zero coordinate requires φ_i=0 in this estimate; then monomials with positive corresponding exponent vanish. The bound is also valid if all y_i=0. Necessity of the evaluation hypothesis: with P=T-y, P(y)=0 but φ(τ)≠y, constant jet of P(φ) is nonzero. A bound only on each input coefficient does not alone imply the stated length bound (e.g. P=T_1+...+T_m, φ_i=1, y_i=1; output coefficient m). Each individual output coefficient is bounded by L_1(Q).

This reconstructs Fractions 167–216 and supplies the stronger length estimate used below. No formal kernel verification.

## 2. Centre cost (exact)

Source IsCentre gives τ_o=1/ℓ and τ_i=(1+ℓ y)/ℓ^(a+1), ℓ=2 or 3, ℓ^a≤2+6H(y). Take φ_y=ℓ^a X_i-X_o, except φ_0=0. Then φ_y(τ)=y, total degree≤1 and L_1(φ_y)≤ℓ^a+1≤3+6H(y)≤9H(y), since nonzero integral y has H(y)≥1 by its nonzero integer field norm. Hence on input SmallInterpolants the output length for m x is at most C(e^J H(x)+e^(W²J)), with C=9^(L⁴)≤e^J under source scale condition J≥9L⁴. This is stronger than the source output max-coefficient bound and establishes its numerical estimate.

Alternative permitted construction, not a claim about arbitrary given IsCentre: select a by ℓ^a≤2+2ℓ H(y)<ℓ^(a+1). Since 2H(1+ℓy)≤2+2ℓH(y), the far condition is retained, coprimality remains 1 modulo ℓ, the denominator is no larger than before, and the original member bound remains satisfied. It gives L_1(φ_y)≤(2ℓ+3)H(y) (K=7 for ℓ=2, K=9 for ℓ=3). Uniform C=9^(L⁴) across the two centres still works. No change to variable count; denominator products retain form t₀ℓ^M, with possibly changed M.

## 3. Fraction bound (conditional on audited division and scales)

Assume n≥1, t₀ integer, J>0, J≤W⁴ log t₀≤2J, q=ℓt₀, log q≤J, W²≥2n, L⁴+n+W≤W⁴, 3+2W≤U and C≤e^J. These scale inequalities are used explicitly in Fractions 305–310, 427–429, 503–514. For x∈R with H(x)≤e^J t₀^r (r nonnegative integer), take k=r+s, s=3W⁴, y=m x/t₀^k. The scale W is a positive integer in the source. For the top inverse coordinate let h=floor(log₂(2W²J)) (source squarings), E=(ℓ^(2^h))^(2n). Under source hierarchy h≥0 and 2^h>W²J. Thus log E=2n·2^h log ℓ>W²J, using 2log 2>1. In particular E≥e^(W²J)≥q^(2n). Audit 099's mixed-radix division argument applies to this E; use original source bounds degree increase W and additive coefficient error 2W (requiring (h+1)3n≤W and h+ℓ^(2n)≤2W). For q^k use the source division bound degree k+n and error q^(2n); existence of inverse coordinates is required. When k=0 division is the identity.

Set N=q^k E, so Ny=m(ℓ^k E x); closure under integer multiplication of subring R supplies the input for §2. Divide its length bound by N:

C e^J H(x)/t₀^k + C e^(W²J)/(q^k E)
≤ C e^(2J) / t₀^s + C/q^k ≤ 1+1=2.

Last inequality follows from C≤e^J≤t₀^(W⁴) and t₀^s≥e^(3J). First divide by q^k: normalized coefficient bound 2E plus error q^(2n)≤E, hence ≤3E; then divide by E: ≤3+2W≤U. Final degree at most L⁴+k+n+W≤r+4W⁴. This proves the advertised fraction interpolation bound under its premises; there is no independent verification here of the source HeightScales API, although the numerical premises are explicit.

Alternative smaller **uniform** correction s*=ceil((2J+L⁴log 9)/log t₀) works because log t₀>0, s*≤3W⁴ and t₀^(s*)≥C e^(2J); q^(r+s*)≥C. It is independent of x,r and ℓ, so both centres interpolate the SAME rescaled value m x/t₀^(r+s*) and satisfy the same degree envelope. It is not a drop-in replacement for downstream identities written specifically for m/t₀^(3W⁴); those would need rechecking. This is a proven conditional inequality, not a guess. No crypto implications follow.

## 4. Explicit SmallInterpolants for Z[i], all positive depths

This extends the source's n=2 example to every integer n≥1 with an explicit, not optimized common scalar. Let m_n=4^(n-1), c_h=binom(2h,h)/4^h and

F_n(T)=m_n T Σ_(h=0)^(n-1) c_h(1+T²)^h.

All coefficients integral since m_n c_h is integral for h<n. Degree ≤2n−1. Let Z=1+T². The binomial expansion at zero gives (1-Z)^(-1/2)=Σ_(h≥0)c_h Z^h. Thus (1-Z)(Σ_(h<n)c_h Z^h)^2≡1 mod Z^n as a formal series, also a polynomial congruence because the left expression is polynomial. Substituting Z=1+T² and T²=Z-1 yields F_n(T)^2+m_n² divisible by (T²+1)^n. Since F_n(i)=m_n i and F_n(-i)=-m_n i and m_n≠0, the other linear factor of F_n²+m_n² is a unit at each corresponding root; hence F_n-m_n i divisible by (T-i)^n and F_n+m_n i by (T+i)^n in Q(i)[T]. 

For x=a+bi, P_x=m_n a+b F_n(T) is an integral polynomial that interpolates m_n x at i to order n. The house H(i)=1, H(x)=sqrt(a²+b²). Since c_h≤1 by the integer binomial sum, L_i(F_n)≤m_n Σ_(h<n)2^h=m_n(2^n-1). Thus L_i(P_x)≤m_n (|a|+(2^n-1)|b|)≤m_n 2^n H(x). The one-variable family supplies SmallInterpolants in R=Z[i] whenever 1≤L³, 1≤e^(W²J), 2n−1≤L⁴, and m_n 2^n=2^(3n−2)≤e^J. All parameters independent of x. n=2 source m=2 is better than our m=4; no assertion of minimal scalar. This is an ordinary quadratic number field example, not an arithmetical model for BSD or a cryptographic test. It does not extend by itself to arbitrary F or verify the entire Witt vanishing theorem.

## 5. Exact reproducibility

Python standard library only, run locally. Taylor coefficients calculated by binomial expansion at Gaussian integer or Gaussian rational centres, using exact rational-pair arithmetic. Test covers all n=1..8 and a,b=-4..4, both conjugates; also evaluates all mixed Taylor coefficients of total degree<n at both moved centres using the alternative construction.

```python
from math import comb
from fractions import Fraction as Q
from itertools import product
def add(x,y): return x[0]+y[0],x[1]+y[1]
def mul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def power(x,n):
    z=(1,0)
    for _ in range(n): z=mul(z,x)
    return z
def jet(P,pt,j):
    z=(0,0)
    for e,c in P.items():
        if any(a<b for a,b in zip(e,j)):continue
        t=(c,0)
        for a,b,x in zip(e,j,pt):
            t=mul(t,mul((comb(a,b),0),power(x,a-b)))
        z=add(z,t)
    return z
def length(P):return sum(map(abs,P.values()))
cases=moves=0
for n in range(1,9):
    m=4**(n-1)
    F={}
    for h in range(n):
        for v in range(h+1):
            e=(2*v+1,)
            F[e]=F.get(e,0)+comb(2*h,h)*4**(n-1-h)*comb(h,v)
    assert max(map(sum,F))<=2*n-1 and length(F)<=m*(2**n-1)
    for a,b,sgn in product(range(-4,5),range(-4,5),(-1,1)):
        P={e:b*c for e,c in F.items()};P[(0,)]=m*a
        assert length(P)**2<=(m*2**n)**2*(a*a+b*b)
        for j in range(n):
            assert jet(P,[(0,sgn)],(j,))==((m*a,m*b*sgn) if j==0 else (0,0))
        cases+=1
    for ell in (2,3):
        D=ell
        while D<=2+2*ell:D*=ell
        A=D//ell; R={}
        for (d,),c in F.items():
            for j in range(d+1):
                e=(j,d-j)
                R[e]=R.get(e,0)+c*comb(d,j)*A**j*(-1)**(d-j)
        assert max(map(sum,R))<=2*n-1
        assert length(R)<=length(F)*(A+1)**(2*n-1)
        assert A+1<=2*ell+3
        for sgn in (-1,1):
            pt=[(Q(1,D),Q(ell*sgn,D)),(Q(1,ell),0)]
            for j in product(range(n),repeat=2):
                if sum(j)<n:
                    assert jet(R,pt,j)==((0,m*sgn) if sum(j)==0 else (0,0))
            moves+=1
print('Gaussian jets',cases,'moved jets',moves)
```
Output:
```
Gaussian jets 1296 moved jets 32
```
Zero rounding. Finite tests corroborate §4 and substitution; proof is separate above. No Lean/lake available; not a kernel certificate.

## Next

With the arithmetic fraction interpolation obligation discharged conditionally in ordinary mathematics, continue the underlying adelic Pencil/Law and independent-noise height dependency used by FarPencilLaw. GaussianRank existence and invariant mean remain queued. Audit uniformity and consumers before using any sharper alternative. Manuscript-model bridge, non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap proved.
