# 098 — Weighted linear symmetries, scaled Taylor jets and sharper fraction-height budgets

Date 2026-12-26 (Central); continuation of 097, start main dbb9e74659635ec8d4cd941c0cb5ea69b1e15be8. Private visibility verified. Independent finite algebra; conditional transfer to the candidate's spectral/height geometry.

## Source ledger

Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log f5dde36ef88d75ec551e9509f82c49166eae911d, audit 097 d54431bc0224936294525e25c8f9bcf890ba08d9. Uploaded BSD manuscript rehashed SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; read its §14 discussion following (14.9) concerning simultaneous jet conditions on grids. The ordinary polynomial jets below are not an identification of those elliptic section jets or their rank estimates.

Candidate pinned [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/WittVanishing/DigitHeight/DigitUniformTuple.lean b467e60858f1ccc6e1e19d4200c60b7d6879f99a, map, mapLeft, point_map, point_congr, norm_point_sq.
- src/New/Lift/DigitPoint/Basic.lean 3339aa88cb7aa4d8ab3950589ae515ca10b2e69f, 112–148; DigitFiltration.lean 0d5a6773cb237ba3df5373936551a6faa8835de9, 145–192, 294–317.
- src/New/Lift/FiltrationCone/GenericReduction.lean 0a9b8a7aa37621e7dd8df24d6f742f06db0d702d, 51–80 (missing stage-unit dependency).
- src/New/Lift/FullNorm/Rules.lean 47ec1f047f973731b082c1d0a9e4c2b660d65199, 76–88, 164–168.
- src/New/ModP/SpectralMeasure/Vector.lean 0e83a834f85bd7c29968602b7964270ec1857f6b, 36–38, 130–138, 154–189; src/New/ModP/Family/Lattice.lean 7cca8c1172a37ae6fdc1004ffc303cebcaff3a31, 97–100 (missing comap dependency).
- src/Lib/Polynomial/Multivariate/TaylorMatrix.lean 58ecf393c3edb2002dd5bc1ad07ab82bc7ba0051, taylorMatrix, det_submatrix_taylorMatrix, coeff_taylor_boxExponent.
- src/New/WittVanishing/FractionHeight/TaylorCoefficients.lean a2aeb4ffb48d8ff4a865d4916b89eb3056288ae9, full file; Jets.lean 4f61c9982821470056599949acfed36cc1df5f97, 55–147, 158–214, 265–310, 425–459, 466ff; Main.lean 46fbc853d528abe73c5fb46eba89d933bfb80767, 49–99, 121–230, 285–336.

Historical background: Dvir, Kopparty, Saraf, Sudan, *Extensions to the method of multiplicities, with applications to Kakeya sets and mergers* (2009 preprint, 2013 journal), [authors' manuscript](https://people.csail.mit.edu/madhu/papers/2009/merger-eccc.pdf), Def.2.1 and Prop.2.3 p.6. Verified the coefficient-of-Z definition of multivariate Hasse derivative and multiplicity criterion over a field; no factorial inversion in positive characteristic. Below the coefficient identities follow directly over any commutative ring, not from a BSD result.

## 1. Weighted incidence algebra and finite exceptional primes (proved)

For a finite index set I and profiles w_i in any preordered set, let H be matrices T over a commutative ring R such that T_ij=0 unless w_i<=w_j. This includes incomparable profiles, not just a total ordering. H is a unital subalgebra: a nonzero term in (ST)_ij needs an intermediate k with w_i<=w_k<=w_j. If T has invertible determinant then T^-1 lies in H. Indeed the Cayley–Hamilton identity T^m+c_(m-1)T^(m-1)+...+c_0 I=0, c_0=(-1)^m det T a unit, expresses T^-1 as a polynomial in T, for m=|I|>0. For empty I the identity is immediate. In particular no assumption of simultaneous sorting of incomparable weights is needed. The block change (a,G)↦(B a+C G,G) has determinant det B, inverse upper row (B^-1,-B^-1 C), and obeys the same rule if each nonzero coefficient reads only heavier entries.

Over O_F, for fixed T with det Δ≠0, every prime ideal not dividing (Δ) makes T invertible modulo every power of that prime (adjugate and unit criterion). More quantitatively, every underlying bad rational prime divides |N_(F/Q)(Δ)|, a positive integer. There are at most floor(log_2 |N Δ|) such rational primes (zero if norm 1), each at most |N Δ|. Thus depth does not enlarge the excluded set for fixed T. At split-degree-one unramified p-adic maps the reductions used by the candidate are O_F→Z/p^k. GenericReduction 68–71 invokes that finite support of (Δ), and its iterated stage filter (first cofinite primes at each depth then the depth ultrafilter) permits elimination. This is not an assertion uniform over an arbitrary unbounded family T(p); e.g. T(p)=(p) is singular modulo p at every stage. Nor does Δ≠0 imply bijection at every fixed prime (e.g. T=(3) at p=3).

Independent finite analogue: on (Z/p^k)^I let recording depth r_i∈[0,k] be a monotone function of w_i. The kernel K=∏ p^{r_i}(Z/p^k) of coordinate residue observations is T-invariant: if T_ij≠0 then r_j>=r_i, so each summand belongs to p^{r_i}. Invertibility and the inverse support rule imply T K=K, hence induced bijection of the quotient, and observation partitions before and after are equal (relabelled), with exactly p^(Σ r_i) classes. For several monotone depth functions this holds simultaneously. Mere invertibility does not imply equality for arbitrary unequal weights: with mod 4 depths (2,1), (0,2) is in K but the swap sends it to (2,0), outside K. This tests the direction of the heavier rule, not a proof of candidate spectral filtration invariance.

## 2. Candidate digit-point invariance (conditional reconstruction)

Vector 178–189 proves LeAlong by decomposing each row T_i into scalar multiples of coordinate reads. A scalar nonzero entry uses the one-coordinate spectral monotonicity and scalar multiplication law, zero uses the trivial translation; summation and joining the coordinates preserve LeAlong. The definition is an equality of cone sums on independent uniform residues, not ordinary coordinatewise addition of real digits.

For a fixed map, reduction preserves the support implication (a nonzero reduced coefficient was nonzero before reduction). At good primes its action is bijective by section 1. Hence x=piFiltration(a) both self-absorbs and satisfies LeAlong T x x. The located Family/Lattice 97–100 combines the balanced pullback norm equality and its pairing lower bound <x,x∘T>>=||x||². Polarization gives distance squared <=0. This argument requires the source inner/comap law and does not replace it with the finite observation model. For the fixed finite-site V, represent V=u(W) for a uniform pattern W; reduction commutes with T. The two representatives agree eventually, therefore yield identical ultralimit and identical nearest centered lift (DigitFiltration 294–307; Basic 136–140). Full norm for constant profiles transfers through equality of the lift and the finite-site condition (FullNorm/Rules 164–168). For varying profiles use only the graded rule; no assumption that arbitrary invertible maps preserve unequal weights. A fixed scalar multiple may have lost literal residue uniformity at a particular prime while keeping the generic digit point. Thus the source claims are conditional on its previously audited spectral, ultralimit and lift constructions.

## 3. Scaled Taylor matrix and exact determinant (proved)

Use k variables, coordinate exponent box 0<=e_i<=d, low index set E={e: |e|<j}. Taylor coefficient of X^f at centre g is
 H(g)_(e,f)=∏ binom(f_i,e_i) g_i^(f_i-e_i),
with zero if any f_i<e_i. No division by factorials, valid in any commutative ring. Order indices by total degree (ties arbitrary): an entry is zero unless e<=f coordinatewise, equal degree implies e=f, diagonal is 1. Every principal minor is 1. Translation by g has inverse translation by -g, and the product rule H(g)H(h)=H(g+h) follows by substituting twice. These facts verify the missing TaylorMatrix dependency.

For positive integer q_i define D_e=∏ q_i^(d-e_i); then if g_i=q_i s_i (in any coefficient extension),
 H(g)_(e,f) D_f = D_e H(s)_(e,f).
Proof: for each nonzero binomial term the powers q combine as f_i-e_i+d-f_i=d-e_i; zero terms vanish on both sides. Thus scaled low jets of a polynomial with coefficients in O_F at rational centre g/q have integral representatives. On low coefficients alone the block is H(g) restricted to E times diag(D_f), with determinant exactly ∏_(e∈E) D_e. The full map (a,G)→(scaled low jets of a+ΣGβΨβ,G) has the same determinant. It is nonsingular in characteristic zero under positive q_i, independent of centre and Ψ. In char p it is invertible when every q_i is a unit; when characteristic divides a nontrivial denominator the nonzero-determinant claim can fail (e.g. k=1,d=1,j=1,q=p).

In the actual regime d>=j-1 (source d=U>=n>=j), k>=1, j>=1, there is no truncation by the box. Exact N=|E|=binom(k+j-1,k); slack variable homogenizes to degree j-1 in k+1 variables. By symmetry among k+1 variables, Σ_(e∈E)e_i=(j-1)N/(k+1)=binom(k+j-1,k+1), with binomial zero if j=1. Hence determinant = (∏ q_i)^(d N - binom(k+j-1,k+1)). This sharpens the source determinant nonvanishing and count <=(k+1)^j. If d<j-1, retain the product formula but not this closed binomial count. For k=0 the sole monomial (when j>0) has denominator 1; determinant 1. Empty E also gives determinant 1.

If Ψβ interpolates yβ/D at s to order j (D≠0 in F, and the polynomial fits the box, in source total degree<=d), its coefficients of positive total degree <j vanish after translation and its constant is yβ/D. This follows from the definition of ideal (X-s)^j and the coefficient basis; no char-zero derivatives required. Multiplying by the integral denominator D gives the exact equality of scaled low jet columns D J_β=yβ J_0. Thus the full scaled low jets of D a+Σyβ Gβ equal D times those of a+ΣGβΨβ. The G coordinates are kept unchanged, not scaled. This proves the linear step of point_jetsAt_eq. The flag of weights B rising with total degree is fixed by the Taylor block on a (the new interpolant entries are zero in that block); diagonal rescalings per coordinate are also allowed. The candidate point equality follows conditionally by section 2. This does not assert that the uncombined low-jet weights (decreasing with degree) are invariant under translations.

## 4. Quantitative fraction-height consumer (conditional)

Band squared norm equals 1. Let m=|γ|, l=|E|, 1<=j<=n. The coefficient on digit i=0,...,n-1 of A+Cκ for left index degree r<j is r+1_{i<j-r}; it is nondecreasing in r because increasing r by one loses at most one and adds one. Its squared norm per coordinate is exactly n r²+(2r+1)(j-r); all coefficients <=j. The right coordinates have constant κβ; this proves both monotonicity and the size premise in Jets 80–101. For arbitrary point weights with m coordinates bounded by c, the dot-product norm gives ||point||<=c sqrt(n m), rather than c m sqrt(n).

For Main pair_point_add_le, source pairing is Lipschitz in the second argument with constant log(t₀)||Y.point A||, t₀>0 natural. Addition and distance-to-self-plus imply the difference is bounded by log(t₀)||Y.point A|| ||E.point B'||. Therefore for m1 and m2 entries and weights bounded by a,c, cost <= log(t₀) n a c sqrt(m1 m2), instead of m1 m2. More precisely, final removal of the added flag weight B'=4W⁴ on m entries in Main 329–336 costs <= log(t₀) 4W⁴ sqrt(j n m), because Y has a single coordinate with exactly j unit digits. If W⁴ log(t₀)<=2J this is <=8J sqrt(j n m). Keeping all other source estimates unchanged gives the conditional final bound
 H ξ - b(ξ,η) <= (1+8 sqrt(j n m))J
instead of (1+8 n m)J. This is an improvement for large m or j<n, not an absolute height-zero assertion.

Another independent slack: in Main 204–213 the approximation s lives on T'=addConstant T with weights A+C0 and ω−η is represented by adding C0 to the weights of T. Both weight increments have support only on l left entries; there the weights <=j and <=j-1 respectively. Norm product <=n l j(j-1), so the noise-flag removal cost is at most log(t₀) n l j(j-1)<=2J n j(j-1)/W³, since l<=W separately follows from Jets 198–202. For j=1 this term is exactly zero. This refines the source J/2 bound (retain min of both). Acute pairing <s,ω>>=0 through the common T' identity still required, as is the independent-noise height inequality Main 121–175.

The two-centre modular identity (Main 69–75) directly implies c(t₀)<=2J/U²+θ from its two uppers and common-multiple lower -θ. It needs coprime 2^a,3^b (not coprime entire denominators if t₀>1). Putting these three sharpenings together, under every standing assumption of SmallInterpolants.ht_sub_pair_le and the same height, scale, and modular laws:
 H ξ - b(ξ,η) <= min(J/2,2J/U²+θ) + min(J/2,2J n j(j-1)/W³) + 8J sqrt(j n m).
This does not construct the two centres, prove the independent-noise height law, or certify the full fraction-height theorem independently of those premises. If log(t₀)=0, its lower scale bound J>0 fails in the final theorem; no division by zero used.

## 5. Executed exact finite experiments

Standard Python, no floating point. The matrix cases exhaust all 2x2 matrices mod p² for p=2,3 with unit determinant and all pairs of depths 0,1,2 satisfying support. Check inverse support and all kernel elements. Jet experiments are ordinary polynomials in 1–3 variables, small denominators and centres.

```python
from itertools import product
from math import comb,gcd,prod
from fractions import Fraction as F
cases=0
for p in (2,3):
 m=p*p
 for a,b,c,d in product(range(m),repeat=4):
  delta=(a*d-b*c)%m
  if gcd(delta,m)!=1:continue
  inv=pow(delta,-1,m)
  for u,v in product(range(3),repeat=2):
   if (b and u>v) or (c and v>u):continue
   assert not ((-b*inv%m and u>v) or (-c*inv%m and v>u))
   for x,y in product(range(0,m,p**u),range(0,m,p**v)):
    assert (a*x+b*y)%p**u==0 and (c*x+d*y)%p**v==0
   cases+=1
print('weighted matrix cases',cases)
assert (0%4,2%2)==(0,0) and 2%4!=0
def exps(k,d,j):return [e for e in product(range(d+1),repeat=k) if sum(e)<j]
def det(A):
 A=[list(map(F,x)) for x in A];out=F(1)
 for i in range(len(A)):
  assert A[i][i]
  t=A[i][i];out*=t
  for j in range(i+1,len(A)):
   q=A[j][i]/t
   for k in range(i,len(A)): A[j][k]-=q*A[i][k]
 return out
def taylor(e,f,g):
 return prod(comb(b,a)*x**(b-a) if a<=b else 0 for a,b,x in zip(e,f,g))
count=0
for k in (1,2,3):
 for j in range(1,4):
  for d in range(j-1,j+2):
   E=sorted(exps(k,d,j),key=lambda e:(sum(e),e))
   N=comb(k+j-1,k);S=comb(k+j-1,k+1)
   assert len(E)==N and all(sum(e[i] for e in E)==S for i in range(k))
   for g in product((-1,0,2),repeat=k):
    for q in product((1,2,3),repeat=k):
     D=lambda e:prod(x**(d-a) for x,a in zip(q,e))
     A=[[taylor(e,f,g)*D(f) for f in E] for e in E]
     assert det(A)==prod(x**(d*N-S) for x in q)
     for e,f in product(E,repeat=2):
      assert taylor(e,f,g)*D(f)==D(e)*taylor(e,f,tuple(F(x,y) for x,y in zip(g,q)))
     count+=1
print('scaled jet matrices',count)
```
Output:
```
weighted matrix cases 13992
scaled jet matrices 7371
```
Zero rounding error, no security targets. Experiments corroborate finite kernel and coefficient algebra only.

## Next

Trace FractionHeight/OneStep moving-centre inequality, height excess modular identity and construction of two independent denominator centres from Interpolant/Fractions. Then audit Rank/Existence and InvariantMean model dependencies as queued in 097. No Lean/lake kernel execution possible here; no verification of manuscript-model bridge, non-tree seed, ERH or BSD. No decisive global gap claimed.
