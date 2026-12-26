# 095 — Positive-height one-digit price, exact recurrence, and band budget

Date 2026-12-26 (America/Chicago). Continued from audit 094, no changes to pre-cutoff baseline or public publication.

## Sources and provenance

Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log 494582ce4d5d18c0c57f7f97f35e377e5ea20ab3, audit 094 c30671776f4642ff3010dd9cde3e6439c8ae99e3. Rehashed uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, extracted PDF 49–51 (ultrapower, fine/ordinary scales and negligible quantities). Its scale conventions are not identified with the comparator below.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/WittVanishing/DigitHeight/OneMoreDigit.lean 039e221bc58bdefa42a4399487a4acd46979ce83, 49–60, 78–119, 127–177, 184–238.
- src/New/WittVanishing/DigitHeight/Scales.lean 9992c69fb65ef349b890b7f4c157ffb836851194, 43–111, 120–155, 168–173, 206–245.
- src/New/Lift/Residue/OneDigit.lean 6a9693fa489eadb946bbcd5022abd25f6e049d71, 472–550 (price arbitrary subject to HasScales).
- src/New/Lift/Pencil/CheapestLifts.lean c2154cc35459b645a700c57048298920ba9e7590, 60–103.
- src/New/Lift/Height/DigitPoints.lean 7ad0e3731024261e597883df3b9a4a8ccaec2321, 37–73, 75–120 (independent removal and cutting).
- src/New/WittVanishing/DigitHeight/SmallIntegers.lean 518788a713de2fc40aaf8c1275a6752d81a701b3, 52–69, 76–114, 139–175, 182–216 (consumer).
- src/New/WittVanishing/DigitHeight/ProjectionsAndTails.lean dac1dc3080393a44ab1db05ae7e53a71731938fb, 37–57, 84–111, 119–175 (identified next tail dependency).
- src/Lib/Analysis/Integral/StepApproximation.lean e71f81cd47870138c95cf28c26ff38f9c48e0bc6, 22–50 (found missing layer-cake bound, no continuity assumption required).

Historical independent reference: Elliott H. Lieb and Michael Loss, *Analysis*, 2nd ed. (AMS, 2001), Theorem 1.13 p.26, especially formula (4), [University of Toronto course copy](https://www.math.utoronto.ca/almut/MAT1000/LL-1.pdf#page=26). Verified scalar layer-cake identity; the sublinear functional estimate below is proved separately. This is standard pre-cutoff analysis, not a proof of the candidate geometry.

## 1. Joint scale check (independent arithmetic, conditional existence of model)

Use the actual source HeightScales assumptions n>=1, L>=1000 n, log[F:Q]<=L, W=L^(32n), U=W^16=L^(512n), U^4096<=J<=exp(L²), Λ=U^32 J. Thus U is a perfect square, much larger than 32; J, Λ positive. For fixed n and field, the numerical interval for J is nonempty for sufficiently large L: if L>=2^21 n, then (2^21 n)log L<=L², so U^4096=L^(2^21 n)<=exp(L²). This does not establish AdelicModel.nonempty or the field logic.

OneMoreDigit chooses p=3, r=j<n, rank=1, B=U³, q=3^(U³), i=U^189, η=0 and l in [1/2,3/2], with price κ0=1/(U^64 Λ)=1/(U^96 J).
- 10+3+j+1=14+j<=14+n<=U³.
- q>=exp(U³)>=exp(L²)>=J>=U^4096. In particular 2i^8=2U^1512<=q.
- η=0<=i^-8 and κ0 l<= (3/2)U^(-4192)<=U^(-3402)=i^-18.
- 3^j divides q for j<=n. The shear coefficient 3 is bounded by q and hence all near/short requirements hold with integer input ring Z.

The positive-height proof is not a cofinal limit from merely almost-full norm. Its exact premise is full norm of V for j+1 windows. Take two box noises T,Y independent jointly of V, Y uniform modulo q^4. Then Y's residue modulo 3^j is uniform, so the already audited rational-integer residue theorem supplies full norm for Y. For every s∈O_F, the pair (T+sY,Y) is a function of (T,Y), independent of V. The source full-norm sumElim chain rule thus yields exactly full norm for (V+T+sY,Y) for every s. One may select s after invoking the estimate. This uses the full-norm rule as a named dependency; not an independent proof of it. A prime over 3 in F need not have e=f=1 because the ring R in this step is Z, as in audit 094.

## 2. Exact positive-price error, and a better admissible choice

Let x_s be the digit point for the pair; y_s its cheapest lift at price κ>0, ρ²=profileNorm(a,c)², h=height of j-window Y, E=B^20/i=U^-129. The source OneDigit 480–481 guarantees some s with
  ρ²-||y_s||² <= 6(κ h+E)
by nonnegativity of squared distance. This same s is eligible for CheapestLifts 94–103, since uniform full norm gives A.reduce(x_s)=τ_s and ||x_s||²=ρ². Thus
  2κ H(x_s) <= ρ²-||y_s||²+(κΛ)²
and combining,
  H(x_s) <= 3h+C(κ),   C(κ)=3E/κ+κΛ²/2.
This is direct scalar algebra under the two cited geometry bounds. Crucially h and Λ are independent of the choice of κ. For κ0, compute the exact error
  C(κ0)=(1/2+3/U) J/U^32.
It is <=J/U^32 for U>=6. This verifies line 169 without automation, with considerable slack. Dividing by κ>0 is essential; at κ=0 no height bound follows.

The loss has a unique positive minimizer κ*=sqrt(6E)/Λ, by the identity
  C(κ)^2-6EΛ²=(3E/κ-κΛ²/2)^2.
At κ*, C*=sqrt(6) J/U^(65/2), and κ*/κ0=sqrt(6/U)<=1. Thus the minimized price still satisfies the upper bound κ*l<=i^-18. For a square-root-free rational coefficient relative to the integer sqrt U=W^8, take
  κ1=2κ0/sqrt U.
It is also <=κ0, and C1=(5/2) J/U^(65/2). For U>=9, C1<=C(κ0), by putting v=sqrt U and using (v-2)(v-3)>=0. This alternative needs no revision of OneDigit's original B^20/i bound (unlike the sharper budget in 093); its only change is the price, allowed by arbitrary χ in HasScales. All other scale/full-norm premises remain unchanged. These are conditional strengthened bounds, not kernel-checked changes to upstream code.

Caveat: all height estimates are relative to J. Since J>=U^4096, a bound J/U^30 need not tend to zero as an absolute real number. Also the cone and height may vary with S. No assertion of literal zero height or a limit theorem follows from normalized error alone.

## 3. Exact digit induction and the small-integer consumer

Independent noise removal in DigitPoints 48–73 is the source dependency for transferring H(x_s) to H of the original V. Namely add the zero-height information point of independent noise, then project out independent terms; height cannot increase on these operations under the stated laws. With this transfer, step OneMoreDigit 184–216 gives for every eligible V at j+1 a Y at j with |Y|<=q^4, full norm for j and H(V)<=3H(Y)+C, where C is any uniform above price cost. The same S,l,Λ and size bound persist; V and Y need not be one common sequence of variables. The zero-digit height is zero. Induction on j gives
  H(V_j) <= [(3^j-1)/2] C.
Proof: 3(3^j-1)/2+1=(3^(j+1)-1)/2. This is optimal from the recurrence alone (equality allowed at each step), and smaller than the source's 4^j J/U^32 bound. At κ1, the bound for every j<=n and l is at most
  H_win=(5/4) W J/U^(65/2),
because 3^n<=L^(32n)=W. This retains precise dependence on W rather than replacing immediately by U. A uniform bound also covers |V|<=exp(4U³) since exp(U³)<=q.

For a digit-uniform small X, the source SmallIntegers 76–114 recovers the tail window (l,3/2] by cutting the sum of two ratio-three windows and projecting away independent noise. Check pointwise for l∈[1/2,3/2]:
  1_(1/2,3/2]+1_(l,3l] = 1_(1/2,3l]+1_(l,3/2].
The cut at value 1 is precisely first term on RHS; endpoints use the same half-open convention. The cut and projection height laws, full norms and smallness of the independent added T are required. Conditional on these, each tail-window height <=2 H_win, and the base window height <=H_win. No assumption that cutting an arbitrary filtration is height-nonincreasing outside these premises.

## 4. Independent sublinear layer approximation, sharper band factor

Let p be a nonnegative, subadditive, nonnegative-homogeneous functional on bounded nonnegative measurable weights supported on I=(1/2,3/2], bounded above by K on weights <=1 (this is supplied by source SmallIntegers 152–159 from Λ times profile norm). Suppose p(1_I)<=H_win and p(1_(l,3/2])<=2 H_win for l∈[1/2,3/2]. The band b(μ)=μ 1_I(μ) satisfies
  b= (1/2)1_I+∫_(1/2)^(3/2) 1_(l,3/2] dl.
No vector-valued integral need exist: for integer N>=1 define s_N=(1/2)1_I+(1/N)sum_{k=1}^N 1_(1/2+k/N,3/2]. For every μ, 0<=b-s_N<=1/N, including endpoints, by counting strict thresholds. Hence by sublinearity and boundedness,
  p(b) <= (1/2)H_win + 2 H_win + K/N.
For fixed S and X, K is finite and independent of N; let N tend to infinity to get p(b)<= (5/2)H_win. This reconstructs and tightens the general layer-cake argument in StepApproximation, which used C=2 and common bound 2H_win for factor 4. No continuity, interchange of limit with height, or monotonicity of p is needed. The scalar pointwise bound and residual estimate suffice. If X or S vary with N, K/N must be controlled separately; no such variation is needed here.

Consumer SmallIntegers 182–216 decomposes nonincreasing digit weights into nonnegative combinations of low-digit windows (telescoping consecutive digit weights) and sums across entries. The total coefficient per entry is the lowest digit weight, <=U, and number of entries <=U. Assuming the source point additivity/homogeneity and independent-removal laws, the resulting height bound at rational price κ1 is
  (5/2) H_win U² <= (25/8) W J/U^(61/2)
                     = (25/8) J/U^(487/16)
                     <= J/U^30.
Here W=U^(1/16); final inequality follows from U>=32, U^(7/16)>=32^(7/16)>4>25/8. The original consumer allows J/U^24. Norm bound <=U² is unchanged and not needed in the scalar improvement. This conditional strength is not required for the original theorem, but supplies explicit six-power normalized slack. No downstream conclusion about BSD follows.

## 5. Exact reproducible arithmetic checks

Executed Python 3 (standard library); tests are finite algebra, not construction of height objects at astronomical scales. Set v=sqrt U and normalize C by J/U^32. For κ=t κ0 the normalized error is 3/(U t)+t/2. Verify square identity and rational optimum comparison; recurrence and strict layer endpoints tested exactly.

```python
from fractions import Fraction as F
pc=rc=lc=0
for v in range(3,101):
    u=v*v; c0=F(1,2)+F(3,u); t=F(2,v)
    cr=F(3,u)/t+t/2
    assert cr==F(5,2*v) and cr<=c0<=1
    for k in range(1,32):
        z=F(k,8*v); f=F(3,u)/z+z/2
        assert f*f-F(6,u)==(F(3,u)/z-z/2)**2
        pc+=1
    h=F(0)
    for j in range(1,41):
        h=3*h+cr
        assert h==F(3**j-1,2)*cr and h<=4**j
        rc+=1
for N in range(1,81):
    for k in range(0,201):
        mu=F(1,2)+F(k,200)
        if mu==F(1,2):continue
        s=F(1,2)+F(sum(F(1,2)+F(i,N)<mu for i in range(1,N+1)),N)
        assert 0<=mu-s<=F(1,N)
        lc+=1
print(pc,rc,lc)
```
Output: 3038 3920 16000. All exact, no floating point; smaller scale examples are corroboration of scalar identities, not full HeightScales instances.

## Status / next

Verified numerical feasibility and quantifier skeleton of positive-height step; independently derived improved price, exact recurrence, and sharper band estimate conditional on named geometric laws. No Lean/lake available for kernel validation. Next: FullNorm/Criterion vector test, PadicIntPoint kernel dependency, then DigitUniformTuple and ProjectionsAndTails (check hypotheses and quantitative truncation bounds, independent-noise construction). Existing arithmetic-model identification, non-tree seed, ERH and BSD remain unresolved; no decisive global disproof.
