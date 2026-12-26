# 097 — Gaussian rank tails, optimized non-degeneracy and quadratic truncation

Date 2026-12-26 (Central). Continuation of 096, starting main 9b31704cec74e68c19e055c9f80c1c14d1b1cdb0; private visibility confirmed. **Independent inequalities conditional on the candidate's rank and realized-filtration laws; not a construction of those laws.**

## Provenance

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (b1ce90d604d68855e117b0316f714535d549ac7b), audit 096 (9b0917f1cb578cd1335c21f78fb5b2df28d6491e). Uploaded BSD manuscript SHA-256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Its p.87 Def.3.63 explicitly requires a quantitative Wasserstein score-law test; §4.6.1 pp.169ff and Thm.4.45 claim Gaussian flag comparison. Merely bounding tails of the auxiliary rank model does not establish that score law or the manuscript's bridge.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Model/Gaussian/Rank/Defs.lean 4b60428a96dbaf56ad95830219f01c56e90319be, 63–70, 177–190 (rank axioms).
- Rank/DilationSlope.lean 11b1e1b58c6c6b7328bee70aeb2b16911e2b3f55, 47–55, 108–165.
- Rank/Tails.lean d30dc214dd6f7719315b335e2d10f08fac7a7f91, pairLogVolume_dilationSlope, pairLogVolume_sub_le_of_small_scale, pairLogVolume_le, laplace_add_le_rankAllOnes_add, le_pairLogVolume_sub (full file).
- ProductFormula/MeanSlope.lean d4d81f13cd8f153b0bbfe21477112a82df278aa1, tendsto_of_forall_rank, boundedAtFilter_dilationSlope, gaussianMeanSlope.
- LogVolume/Basic.lean b4f36ec1516778a63456fb5d715861821072fe62, ConvexLogVolume.raise, GaussianLogVolume.
- Model/Steps.lean 2d5c28acd43e4be4d0356815d0f36256b924ef21, 238–274 (opposite steps, upper dimension and difference).
- Model/OfLogVolume.lean 29738a1c9276df4f76e6efa64536b76b3783807f, 79–100, 119–188.
- src/Lib/ValuedLattice/RealFiltration/Metric.lean 34e52837104d0bfd6c0a93bb804e746f29e0b44b, 219–227; Inner.lean 1d56cb38939c85b8d1385486af7d8dedfe5dec6f, 105–120.

Historical baseline reference: Michel Goemans, MIT 18.310, *Chernoff bounds, and some applications*, dated Feb 21, 2015, [notes](https://math.mit.edu/~goemans/18310S15/chernoff-notes.pdf), §3.1 p.4, equation (2) (exponential Markov for arbitrary random variable with finite exponential moment). Read primary notes; this is background reasoning, not a theorem on rank modules or an identification of their filtrations with classical Gaussians.

## 1. Uniform dilation-slope inequalities (conditional on GaussianRank)

Let L(y)=exp(β+Q/2), y=(ξ,β), Q=siteVariance ξ. For a surjective labelled matrix with r rows let f(t)=rank with trivial row labels and t times column labels. The rank axioms imply f(0)=r: factor through the identity using a right inverse and rank monotonicity in both directions. The identity formula and column monotonicity also give f(±1)<=sum L(±a_i). Convexity gives
 r-sum L(-a_i) <= (f(δ)-r)/δ <= sum L(a_i)-r
for every 0<δ<=1: compare secants from -1 to 0, from 0 to δ, and 0 to 1. No derivative or uniform-in-rank limit needed. For the surjective row (1,1) with labels y and (0,h), write Mδ(h) for its dilation slope, then Mδ(h)<=L(y)+exp(h)-1. This verifies the Chernoff input under the rank axioms, not by presuming Gaussian distributed filtrations.

The small-scale difference lemma also has an entirely rank-theoretic proof. Let A(h) be the two columns (p,(0,h)), let R(a)=rank of (a,δA(h)) with trivial row, and let Bδ(h)=rank of δA(h). Submodularity under adjoining columns gives Bδ(h)+B1(0)<=R(p)+R(0). Convexity in simultaneous labels gives R(p)<=(1-δ)B1(0)+δB1(h) by interpolating the labels of its extra pair from 0 to A(h), and suppressing duplicated columns; monotonicity gives R(0)<=Bδ(0). Hence δ(B1(0)-B1(h))<=Bδ(0)-Bδ(h). Divide by δ>0: M1(0)-M1(h)<=Mδ(0)-Mδ(h) for h<=0. This is the exact scalar implication of Tails' displayed submodular, convex and raised inequalities. The uniform bound holds across ranks.

## 2. Optimize the change-of-measure inequality

At the same frame let y=(ξ,β), d=log c, c>0; label r=(ξ,d-β). The singleton rank with row sr and column ty is E(s,t)=exp(sd)L((t-s)y). Let R(θ) be the rank of the 2x2 all-ones matrix with rows (0,2θr) and columns (y,θy). Joint convexity gives 2R(1/2)<=R(0)+R(1). The source block lower bound gives E(0,1)+E(1,1/2)<=R(1/2)+E(1,1). At the endpoints, R(0)<=B1(0) (duplicate rows), R(1)<=E(0,1)+E(2,1) (equal columns, constant-label rank upper bound). Combine:
 B1(0)>=L(y)+2c(L(-y/2)-1)-c² L(-y).
This proves the algebraic change-of-measure step from exactly the rank axioms cited in Tails. No expectation of a joint Gaussian or actual tilted measure is required. If A=L(-y/2)>1, B=L(-y)>0, optimize c=(A-1)/B by completing the square:
 2c(A-1)-Bc²=(A-1)²/B-B(c-(A-1)/B)².
If A<=1 the lower excess tends to zero as c→0+, not to a positive bound.

For Q=12 and β=1: L(y)=e^7, A=e, B=e^5. Use h=-5. Since M1(0)=B1(0)-1 and M1(-5)<=e^7+e^-5-1,
 Dδ=Mδ(0)-Mδ(-5)>=(e-1)² e^-5-e^-5=(e-2)e^-4.
This replaces the source e^-5 by a larger exact constant; no change to source rank hypotheses. The small-scale bound above holds for all ranks and δ in (0,1].

## 3. Mean and homogeneity

For any generalized limit μ along the source smallScaleFilter, assume it is linear, normalized on constants and monotone for eventually bounded functions. Section 1 supplies rank-uniform boundedness for each fixed pair of labels. Thus the preceding inequalities transfer to J=μ(Mδ), including the improved D>= (e-2)e^-4. No ordinary sequence convergence of rank-dependent slopes asserted. For each fixed rank f is convex finite on R, hence its right derivative at 0 exists and is finite. The exact equality M_t(c p)=c M_(ct)(p) gives M_t(c p)-c M_t(p)→0 for fixed rank and c>0. The source tendsto_of_forall_rank invokes its specific smallScaleFilter built for rankwise convergence, not an assertion of uniform convergence over arbitrary ranks. Therefore homogeneity transfers conditional on that filter and generalized limit. The existence of the rank family and invariant mean, and realization as a rank module, remain dependencies; do not replace them by ordinary Gaussian probability.

## 4. Integrating the lower tail is substantially sharper than Chebyshev at one point

Write M(h)=J.pairLogVolume((x,1),h), x=g ofCoeffs ξ; F=J.filtration x. For any a<b, raising all labels by -b and positive homogeneity give
 M(b)-M(a) = (b-a)[J.pairLogVolume((x/(b-a),(1-b)/(b-a)),0)
                 - J.pairLogVolume((x/(b-a),(1-b)/(b-a)),-1)].
Apply Steps.pairLogVolume_sub_le with n=1. Homogeneity of the filtration identifies the scaled step with F(b-1). Hence M(b)-M(a)<=(b-a)(1-dim F(b-1)). This is a direct extension of the integer-depth theorem to every real increment; no differentiability of M assumed.

Let T(s)=1-dim F(-s) (s>=0), monotone nonincreasing, valued in [0,1]. Partition [-5,0] into N equal cells, telescope and bound each increment at the right endpoint. The resulting sum is the upper Riemann sum for T on [1,6]; upper minus lower <=5/N by monotonicity. Therefore D=M(0)-M(-5)<=∫_1^6 T(s)ds. No probability-space realization required for this passage. Metric.dist_zero_sq_eq_integral gives ||F||²>=∫_0^∞ 2s T(s)ds. To prove 4∫_1^∞ T<=∫_0^∞2sT, compare ∫_0^1(s/2)T>=T(1)/4 with ∫_1^2(1-s/2)T<=T(1)/4; on [2,∞), s/2>=1. This proves D<=||F||²/4 (sharp for a negative atom at -2 when testing abstract distributions). This improves the source D<=5||F||² and does not need symmetry or a Gaussian law. At Q=12, ||F||²>=4(e-2)e^-4. By positive homogeneity of Q and F (rescale coefficients by sqrt(12/Q); Q=0 immediate),
 Q <= [3e^4/(e-2)] ||F||² < 256||F||² for Q>0.
For rigorous rational constants: sum_{k=0}^4 1/k!=65/24>27/10; tail <=(1/120)/(1-1/6)=1/100 gives e<=1631/600<11/4. Then 3e^4/(e-2)<3(11/4)^4/(7/10)=219615/896<256. Even with the source unoptimized D>=e^-5 the integrated bound gives Q<=3e^5||F||². These are conditional improvements from the same rank/step/metric laws. The actual source constant 2^18 remains unchanged.

## 5. Optimized upper and truncation tails

Source OfLogVolume.tail_le gives tail_F(b)<=exp(Q/2+1-|b|). Apply this to λξ, λ>0, at λb, using Q(λξ)=λ²Q and F(λx)=λF(x), so the left side is unchanged. For Q>0 and b≠0 minimize over λ>0 at λ=|b|/Q. For b=0 use tail<=1. Thus
 tail_F(b)<=min(1,exp(1-b²/(2Q))).
If Q=0 and b≠0, send λ→∞ to obtain zero. This is not equality with a Gaussian distribution; it follows from scaling and the rank upper bound. It requires homogeneity of step dimensions, not exponentiation of a rank-module element.

Metric.dist_truncate_sq_eq_integral then gives for r>=0, Q>0:
 d(F,truncate_r F)^2 <=4e ∫_r^∞(s-r)exp(-s²/(2Q))ds
 <=4e Q exp(-r²/(2Q)).
Here s-r<=s and the remaining integral is explicit. For r>0, put s=r+u, discard exp(-u²/(2Q)) and integrate u exp(-ru/Q), obtaining the additional bound 4e Q²/r² exp(-r²/(2Q)). Take the smaller. Q=0 gives zero by the norm formula. Since Q<=256||F||², one may replace Q by that upper bound in the first expression (the entire function is increasing in Q>0). This strengthens the unnormalized filtration's candidate exponential truncation bound without using a Gaussian law. Transport to the model's normalized coefficients requires the normalization factor, not automatically Q for the original input.

## 6. Exact tests (executed; standard Python only)

```python
from fractions import Fraction as F
from itertools import product
from math import factorial
lo=sum((F(1,factorial(k)) for k in range(5)),F(0))
hi=lo+F(1,120)*F(6,5)
assert F(27,10)<lo<hi<F(11,4)
assert 3*F(11,4)**4/F(7,10)<256
checks=0
for xs in product(range(-10,11),repeat=3):
    moment=sum(F(x*x,3) for x in xs)
    d=sum(F(min(5,max(-x-1,0)),3) for x in xs)
    assert 4*d<=moment
    for n in (1,2,4,8):
        step=F(5,n)
        upper=sum(step*sum(F(1,3) for x in xs if x<-1-k*step) for k in range(n))
        assert d<=upper<=d+step
        checks+=1
opt=0
for a,b,c in product(range(2,12),range(1,12),range(0,21)):
    a,b,c=F(a,2)+1,F(b,3),F(c,10)
    assert (a-1)**2/b-(2*c*(a-1)-b*c*c)==b*(c-(a-1)/b)**2
    opt+=1
print('atomic distributions',21**3,'Riemann comparisons',checks,'quadratic identities',opt)
print('e bounds',lo,hi,'constant rational upper',3*F(11,4)**4/F(7,10))
```
Output:
```
atomic distributions 9261 Riemann comparisons 37044 quadratic identities 2310
e bounds 65/24 1631/600 constant rational upper 219615/896
```
All exact rational computations, no rounding error. Discrete scalar laws here test the integrated-tail inequality and Riemann error, not a full GaussianRank construction.

## Next

Rank existence and product-formula invariant mean still conditional; model construction cannot be inferred from the scalar results. Next audit DigitUniformTuple linear maps/heavier weights and FractionHeight consumer, with the improved tails only where scaling assumptions verified. Also trace Rank/Existence and ProductFormula/InvariantMean as separate obligations. No lean/lake available, no kernel check. Manuscript score-law identification, non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap claimed.
