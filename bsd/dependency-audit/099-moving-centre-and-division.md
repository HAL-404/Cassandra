# 099 — Moving-centre error, divisor modularity and constructive Hermite division

Date 2026-12-26 (Central). Continuation of 098; starting main 0d0c1405295458fa165fae934218587e1a9b8e8f, private visibility checked. **Independent algebra and improved conditional scalar budget, no model construction.**

## Provenance

Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, research-log/2026-12-26.md 18db9c20145f4fe673b9470e667120f0a0da9965 and audit 098 369730c8a8edba51f6a10c0334da671b3cfc3cd3. Uploaded BSD manuscript SHA-256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read text surrounding its §2 discussion of passing to fields of division points and §3 discussion of product-formula heights (line extract around 626 and 1619). This candidate's ordinary polynomial interpolation cannot by itself prove the manuscript's adelic elliptic height comparison.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/WittVanishing/FractionHeight/OneStep.lean 1ed4d9318d27cbb47dc8171bdf686831cbf462f9, full file, specifically sum_pair_add_defect_le, farTerms_le, lipschitzHeight_farFibre_le_add, htSubExcess_add_defect_le.
- FractionHeight/Jets.lean 4f61c9982821470056599949acfed36cc1df5f97, 371–421 (centre induction).
- DigitHeight/DivisorPairing.lean 2ee45568b9fbbbbd2e56f6e1a59e42486af64c25, 63–87, 104–124 (located modularity).
- DigitHeight/FarPencilLaw.lean 7d31415e8e9de01e5af500ccdbc95c6aedcdebe1, 61–75, 118–205.
- src/New/Model/Adelic/Pencil/FarPoint.lean bbc47563903938a1e8bfd794d4eaad6be8604851, 45–125.
- src/New/WittVanishing/Interpolant/Defs.lean 7ae72b4bfff97115294650a95715d89bac102c45, 62–85.
- Interpolant/Fractions.lean 00c1e5d912bafd6400cb6c30df5cca61b2b4734a, 36–159, 292–393, 434–505.

Historical independent reference: MIT 18.785 Number Theory I, Fall 2021 Lecture 3 [notes](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/lecturenotes3.pdf), Cor.3.13 p.4, unique nonzero fractional ideal prime factorization and the min/max valuation laws for ideal sum/intersection. Checked dated primary notes, not a theorem establishing the candidate pairing.

## 1. Divisor-excess modularity (proved scalar implication)

Assume a fixed pair (y,x) and local functions e_P(k)=local_excess(y,k x) with e_P(0)=0. The source divisor sum (DivisorPairing 69–87, 114–119) gives E(c)=Σ_P λ_P e_P(v_P(c)) where λ_P=log(NP)/[F:Q]. This requires the actual candidate's finite-sum/limit transport and local pairing laws. The following argument uses only the sum form, with no linearity of e_P(k) in k.

Extend E to nonzero integral ideals by the same finite sum. For any I,J let a_P=v_P(I), b_P=v_P(J). By the historical ideal factorization theorem, I+J has valuation min(a_P,b_P) and I∩J max(a_P,b_P). Since the two input values are merely reordered by min/max, one gets E(I)+E(J)=E(I+J)+E(I∩J). The proof applies to every local function, even nonlinear; ideals need not be principal. For principal (uv),(uv') with (v)+(v')=O_F, the min/max exponents are those of (u),(uvv'), so the source excess_add_excess follows. For rational positive integers t0,2^a,3^b, coprimality is unchanged in O_F (integer Bézout). This works even when t0 shares primes with both multipliers. Arbitrary additive valuations do NOT imply E(uv)=E(u)+E(v) for overlapping prime support: taking e(k)=min(k,2)^2 at one prime gives e(2)=4≠2e(1). Thus the coprime extra factors are essential for the special product identity, while arbitrary ideals have the min/max identity.

Since c(a)=H(y)-E(a), it inherits the same modular identity. If c(t0 2^a),c(t0 3^b)<=u,u' and c(t0 2^a3^b)>=-η, then c(t0)<=u+u'+η. No independent centre existence follows from this algebra.

## 2. Exact far-point norm and marked-moduli bounds

Let Q>0 integer, t∈O_F, coprime (t,Q), with 2 house(t)<=Q. For integer i∈[1,K], each complex embedding satisfies
 Q(i-1/2)<=|σ(t+iQ)|<=Q(i+1/2).
Taking logarithms and the average over all embeddings (complex embeddings counted separately) yields
 ν+log(i-1/2)<=ν_i<=ν+log(i+1/2), ν=log Q, ν_i=log|N(t+iQ)|/[F:Q].
All moduli nonzero. This strengthens FarPoint 80–95 upper error K to logarithmic in the index. By concavity of log,
 Σ_i(ν_i-ν)<= Σ_i log(i+1/2)<=K log((K+2)/2).
If a|Q^m then (aQ,t+iQ)=O_F since no prime dividing aQ divides t. Also (t+iQ,t+jQ)=(t+iQ,j-i) as ideals: their difference is (j-i)Q, and Q is invertible modulo (t+iQ) by Bézout; both inclusions follow. Thus every pairwise ideal contains (j-i), and in particular K!, but the exact difference bound is sharper. No pairwise coprimality of all t+iQ claimed.

## 3. Sharper one-step conditional cost

Use OneStep's K=U^38, θ=J/U^8, Λ=U^32 J; assume U>=2, J>=U^4096, log Q<=U J, its IsInterpolable hypotheses and actual pencil law. Put ξ=ξ(t), x=ξ∔ω/K, z_i=ξ(-iQ). By common weight norms, ||z_i||²=||ξ||². Set N=(||x||²+||ξ||²)/2, and define nonnegative defects δ_i=ν_i N-b_i(x,z_i). The identity
 Σ_i b_i(x,z_i)+δ_1 <= N Σ_i ν_i
 follows by discarding the other nonnegative defects. By the source distance identity d(x,ω/K)=||ξ||, polarization gives
 ||ξ||²=||x||²+||ω||²/K²-2<x,ω>/K.
Therefore
 Σ_i b_i(x,z_i)+δ_1 <= ν(K||x||²-<x,ω>)+E_1,
 E_1=ν||ω||²/(2K)+N K log((K+2)/2).
This is the exact cancellation in sum_pair_add_defect_le with logarithmic rather than quadratic marked-node error. The pairing and cone identity assumptions matter; not just Euclidean scalar estimates for an arbitrary non-flat cone.

The source farTerms expression, using fibre Kx and Σ_v<z_v,ω>=K<x,ω>, becomes exactly
 K(E_(aQ)(x) + Σ_i b_i(x,z_i) - ν(K||x||²-<x,ω>)) - Σ_v E_a(z_v).
Here E_a is excess with ω. This uses log(aQ)=log a+log Q and homogeneity in the first argument, not linearity in the divisor. Substituting the inequality above gives farTerms<=K(E_(aQ)(x)-δ_1+E_1)-Σ_v E_a(z_v).

Let the source pencil error after truncation be E_2<=θ (OneStep.lipschitzHeight_farFibre_le_add). For the finite nodes assume residual bounds b at inflated Lipschitz parameter c+U^11<=U^13. For the infinity node ω of negligible height, retain actual bound H_{c+U^11}(ω)-E_a(ω)<=U^13 J/U^24=J/U^11 rather than θ, since E_a>=0. Homogeneity of height and fibre, division by K>0 give the exact residual propagation:
 htSubExcess_c(aQ,ω,x)+δ_1 <= b+E_1+(E_2+J/U^11)/K.
No cancellation of an error with a possibly negative term. This verifies the algebra of the moving-centre source step conditional on E_2 and the height laws.

Explicit numerical slack: ||ω||,||ξ||<=U² and ||x||<=U²(1+1/K) imply N<=2U^4 for K>=2. Hence E_1<=J U^5/(2K)+76 U^43 using log((K+2)/2)<=log K=38 log U<=38U. Thus the extra cost divided by θ is at most
 (1/2)U^-25 +76 U^51/J +(1+U^-3)/U^38.
For U>=2,J>=U^4096 this is <=U^-24: multiply by U^24, obtaining <=1/4+76*2^-4021+2*2^-14<1. Therefore improved conditional cost <=J/U^32 per moved coordinate (compared with θ). Retaining the initial J/U^11 negligible-height bound, Jets 379–421's induction yields J/U^11+|I|J/U^32 (in place of (|I|+1)J/U^8), as long as the original conditions on the increasing flag weight |I|/K, moderation, far chain and inflated Lipschitz budget c+|I|U^11<=U^13 hold. No claim that E_2 itself is independently proved: it is the FarPencilLaw geometric estimate plus existing tail/scale laws, with the source bound used unchanged.

## 4. Constructing the two denominator centres (algebra verified)

Fix ℓ=2 or 3, positive integer t0, finite set of integers y∈O_F of house<=exp(W²J). Use first coordinate 1/(t0ℓ), base coordinates 1/ℓ^(2^b) for 0<=b<=h where h=floor(log_2(2W²J)) (assume 2W²J>=1), and member coordinates (1+ℓy)/ℓ^(a_y+1). Here choose unique a_y>=0 with ℓ^a_y<=2+6 house(y)<ℓ^(a_y+1). Numerator is 1 mod ℓ, so coprime to each ℓ power; 2 house(numerator)<=2+6 house(y)<denominator. Every coordinate except first has pure ℓ-power denominator, first is t0ℓ. Assume source scale bounds W>=6, W²J+23<=W³J, log(t0ℓ)<=J. Then base log denominator<=2W²J log ℓ<=6W²J<=W³J, member denominator<=3(2+6exp(W²J))<=24 exp(W²J)<=exp(W²J+23)<=exp(W³J). This directly checks the algebra/size constraints of Fractions 349–393. Product is exactly t0ℓ^M, M=2^(h+1)+Σ_y(a_y+1), since 1+Σ_(b=0)^h 2^b=2^(h+1). The two choices ℓ give the required coprime *additional* powers.

For any subset I of coordinates, order pure powers first, exceptional last if present. If accumulated product is ℓ^s then at next coordinate q divisible by ℓ, it divides q^s (s=0 allowed); no later coordinate after exceptional. Thus the precise induction condition in Defs 74–85 holds, even when exceptional denominator shares extra primes with t0. This constructs centres and verifies denominator geometry, not the existence of small polynomials interpolating every target fraction. That requires the SmallInterpolants hypothesis and the division argument below plus the earlier hasInterpolant_mul construction.

## 5. Alternative constructive Hermite division lemma (proved)

Let n,r>=1, q>=2 integer, over any characteristic-zero field F containing Q. Suppose τ has coordinate X=1/q; P∈Z[X,other variables] of total degree <=k and coefficients bounded by q^r B, interpolates q^r y at τ to order n (the difference lies in maximal evaluation ideal m_τ^n). Let N=q^r, x=1-qX. The truncated inverse
 b(X)=Σ_(h=0)^(r-1) binom(n+h-1,h)(qX)^h
 satisfies b x^n≡1 mod N coefficientwise. Indeed the formal power series inverse of (1-Z)^n is (Σ_(h>=0) Z^h)^n, whose coefficients count weak compositions of h into n terms. The truncated error is divisible by Z^r; substituting Z=qX gives coefficient divisibility by q^r. This supplies an explicit degree r-1 inverse, strengthening source exists_pow_dvd_one_sub_mul_pow's r bound.

Let R be the polynomial obtained from P b by taking centered representatives of coefficients mod N, |coeff R|<=floor(N/2), zero stays zero. Set f=(P-R x^n)/N. It is integral coefficientwise since R≡Pb mod N. Since x∈m_τ, N(f-y)=P-Ny-Rx^n∈m_τ^n; N is a unit in F, so f interpolates y to order n. Degree <=k+r+n-1 (support of R subset of Pb). For each coefficient, convolution gives |coeff(R x^n)|<=floor(N/2) Σ_i binom(n,i)q^i=floor(N/2)(1+q)^n. Thus
 max|coeff f| <= B + [floor(N/2)/N](1+q)^n <= B+(1+q)^n/2.
This is strictly better than B+q^(2n) in the source (q+1<q² for q>=2), and saves 1 in degree for each positive r. If r=0 leave P unchanged; no division lemma needed. The mixed-radix composition in Fractions 145–159 uses error at most next factor, which remains true with these smaller errors; source B+m+ℓ^(2n) may be sharpened to B+m+(1+ℓ)^n/2 and degree growth (m+1)(3n-1), with m denoting its last base index. For full fraction result use original larger estimates until hasInterpolant_mul and final degree/coefficient assumptions are independently audited. No claim of an unrestricted interpolation algorithm without the input P.

## 6. Exact tests (executed)

Standard Python, integer/rational. Tests are small ordinary arithmetic and polynomial examples; scale hierarchy is not imposed on toy t0 or toy centre count.

```python
from itertools import product
from math import gcd,comb
from fractions import Fraction as F
def val(a,p):
 n=0
 while a%p==0:a//=p;n+=1
 return n
P=(2,3,5,7)
def e(a):return sum(F(p+1,p)*min(val(a,p),2)**2 for p in P)
mod=0
for a,b in product(range(1,101),repeat=2):
 g=gcd(a,b);l=a*b//g
 assert e(a)+e(b)==e(g)+e(l)
 mod+=1
assert e(4)!=2*e(2)
chain=0
for ell,t0,y,z in product((2,3),range(1,16),range(-8,9),range(-8,9)):
 qs=[ell,ell**2,ell**4];ts=[1]*3
 for x in (y,z):
  a=0;Q=ell
  while Q<=2+6*abs(x):a+=1;Q*=ell
  assert ell**a<=2+6*abs(x)<Q
  qs.append(Q);ts.append(1+ell*x)
 qs.append(t0*ell);ts.append(1)
 last=1
 for t,q in zip(ts,qs):
  assert gcd(t,q)==1 and 2*abs(t)<=q
  assert q**(last.bit_length())%last==0
  last*=q
 assert last%t0==0
 h=last//t0
 while h%ell==0:h//=ell
 assert h==1
 chain+=1
def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def sub(a,b):return [(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def coeff(a,s,j):return sum(F(v*comb(i,j))*s**(i-j) for i,v in enumerate(a) if i>=j)
div=0
for q,n,r in product(range(2,6),range(1,5),range(1,5)):
 N=q**r;b=[comb(n+h-1,h)*q**h for h in range(r)]
 x=[comb(n,h)*(-q)**h for h in range(n+1)]
 assert all(v%N==0 for v in sub([1],mul(b,x)))
 for a in product(range(-2,3),repeat=3):
  R=[(v+N//2)%N-N//2 for v in mul(a,b)]
  D=sub(a,mul(R,x))
  assert all(v%N==0 for v in D)
  f=[v//N for v in D]
  assert len(f)-1<=2+r+n-1
  assert max(map(abs,f))<=F(max(map(abs,a)),N)+F(N//2,N)*(q+1)**n
  for j in range(n):assert N*coeff(f,F(1,q),j)==coeff(a,F(1,q),j)
  div+=1
print('modularity',mod,'far chains',chain,'division identities',div)
```
Output:
```
modularity 10000 far chains 8670 division identities 8000
```
Zero rounding. The polynomial tests check preservation of all low Taylor coefficients, not that arbitrary input P already has constant low-order jets. The lemma separately assumes this when used for Hermite interpolation.

## Next

Audit Fractions.hasInterpolant_mul, variable change and coefficient-bound budget in hasInterpolant_div; then FarPencilLaw's underlying adelic Pencil/Law and the independent-noise height consumer (if not already verified). Keep GaussianRank existence and invariant mean queued. No Lean/lake available. Manuscript-model bridge, non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap proved.
