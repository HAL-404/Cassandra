# 091 — Cheapest lifts: existence and sharper mean interpolation error

Date 2026-12-26 (America/Chicago). Continuation of checkpoint 090. Historical baseline unchanged.

## Provenance

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-26.md (4af8ac84e05d5db2e637086a6dde57ac439534df), and audit 090 (fa70201df60cf9e5254cd62fe48a28a6d59e29e3). Uploaded BSD manuscript rehashed: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Extracted printed pp.74–75, Definitions 3.55–3.59 (word losses and proximal minimization) and §3.6.2.5 (iteration, objective gap). These involve an internal score-box/state construction, not just an ordinary complete CAT(0) space; neither a formal identification nor its completeness follows from the general lemma below.

Candidate pinned [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16). Read:
- src/New/Lift/Pencil/CheapestLifts.lean c2154cc35459b645a700c57048298920ba9e7590, 60–117, 127–184, 198–226, 239ff.
- src/New/Lift/Pencil/Profiles.lean 9433d6c9b22f36fe5eacce16ffdc06257aee1567, 64–176, 190–230.
- src/New/Lift/Pencil/Pairs.lean 65a74ee104906d330bb08ae7adb34403f803c31c, 46–82.
- Located actual implementation via symbol search: src/Lib/CatZero/Gradient.lean db6d327b3ed94970cb5e47b697ecc348aeb4a2ed, 44–67, 80–158; src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean 5d928805f3ec2ac5f0e7046cea734053bb286289, 209–298, 535–626; src/New/Lift/Height/Lipschitz.lean b455b9e2571f567c76f22f15d6d3f8dc9ef04f4b, 398–437, 442ff.
Historical external reference independently checked: Miroslav Bačák, *Old and new challenges in Hadamard spaces*, [arXiv:1807.01355](https://arxiv.org/abs/1807.01355) (2018, published Japan J. Math. 18 (2023), 115–168, DOI 10.1007/s11537-023-1826-0). arXiv PDF §3.5 pp.10–11, (11), (13), Thm 3.10: for proper convex lsc functions on Hadamard spaces the proximal objective has a unique minimizer; the variational gap and nonexpansive mapping follow. Candidate also cites Alexander–Kapovitch–Petrunin, arXiv:1903.08539 (2019), §§11.4.1, 11.4.7; v1 PDF query inaccessible, so do not claim those precise historical section numbers verified. Author-hosted *Elements of Alexandrov geometry*, Lecture 13, Def.13.6, p.140 has the corresponding gradient characterization, but not the precise referenced version. The following existence proof is independent of those section numbers.

## 1. Independent abstract lemma: minimizer in a complete metric cone

Let C be a complete CAT(0) metric cone with apex 0 and norm ||x||=dist(0,x). Let K be a closed subcone, containing 0, closed under nonnegative scaling and cone addition x⊕y (twice the midpoint). Assume standard cone identities d(x,x⊕z)=||z|| and ||x⊕z||²=||x||²+||z||²+2<x,z>, where <x,z>=(||x||²+||z||²-d(x,z)²)/2. Let f:K→R continuous, positively homogeneous, superadditive for ⊕, with f(x)<=C0||x|| for finite C0>=0. It is concave along geodesics by homogeneity and superadditivity. Define Phi(x)=||x||²−2f(x). Phi>=−C0² by completing a square; on any geodesic it is strongly convex:
  Phi(x_t) <= (1-t)Phi(x)+t Phi(y)−t(1-t)d(x,y)².
Let I=inf_K Phi finite (0 in K). For a minimizing sequence with Phi(x_j)<=I+e_j, midpoint inequality gives d(x_i,x_j)²<=2(e_i+e_j). It is Cauchy, has limit b in K, and continuity gives Phi(b)=I. No compactness, finite dimension or attainment assumed. For any y in K apply strong convexity from b to y at fraction t>0 and minimality, divide by t and let t→0. Therefore Phi(y)−Phi(b)>=d(b,y)²; unique minimizer. Now comparison with 0 yields f(b)>=||b||²; comparison with b⊕z gives
  ||z||² <= Phi(b⊕z)−Phi(b) <= ||z||²+2<b,z>−2f(z).
Hence f(z)<=<b,z>, equality when z=b. Conversely this gradient characterization immediately implies the same gap using polarization. Norm bound ||b||<=C0 from f(b)=||b||². This reconstructs Gradient 137–158 in ordinary metric cones; it does not establish completeness or cone identities for the candidate foundational rank modules.

Application conditional on the source's centered subcone and isometric cone embedding j to a large-prime limit: f_chi(w)=<tau,jw>−chi H(w), H>=0, homogeneous, subadditive, Lambda-Lipschitz. Inner product with fixed tau is superadditive for cone addition; H is subadditive, so f_chi is superadditive and bounded by ||tau||||w||. The above theorem gives the cheapest lift y, minimizing J(w)=chi H(w)+d(tau,jw)²/2 = (Phi(w)+||tau||²)/2. The objective gap is >=d(w,y)²/2 and ||y||<=||tau||. All uses of the height/embedding and centered cone properties are hypotheses, not proved by the CAT(0) argument. CheapestLifts 109–117 identifies chi=0 with the digit point using its independently required gradient characterization.

Additional consequences:
- If y_chi and y_psi are gradients, add cross inequalities f_chi(y_psi)<=<y_chi,y_psi>, f_psi(y_chi)<=<y_chi,y_psi> and use their exact self-values. Then
  d(y_chi,y_psi)² <= (psi-chi)(H(y_chi)−H(y_psi)) <= |psi-chi| Lambda d(y_chi,y_psi).
  Thus d<=|psi-chi| Lambda including d=0. For psi>chi, H(y_psi)<=H(y_chi); also the minimized J is nondecreasing in chi since H>=0, and J(y_chi)=(||tau||²−||y_chi||²)/2, proving nonincreasing norm. This uses no inner-product linearity.
- With jx=tau (x need not be centered; height defined at x), the gradient equality gives d(x,y)²+2chi H(y)=||x||²−||y||². Lipschitz gives the sharpened source 94–105 bound
  2chi H(x) <= ||x||²−||y||²+(chi Lambda)²−(d(x,y)−chi Lambda)².
  Dropping the last nonnegative square gives the candidate bound. Sharp in the ordinary ray K=R_+, j=id, tau=x>=chi Lambda, H(w)=Lambda w: y=x−chi Lambda, d=chi Lambda and exact equality. Completeness essential: in the incomplete cone R with usual metric replaced by a dense rational ray (only rational scalars), an irrational preferred minimizer may be missing; more directly on an open convex subset of a Hilbert space, projection to its boundary need not attain. Neither example satisfies the full closed complete subcone assumptions.

## 2. Conditional HN interpolation: halve the quadratic error and retain defects

HNFiltration/Basic 264–280 uses variational inequalities and Lipschitz change of local contacts to bound the norm after adding weights. For source 585–626, set m>=1, t>0, M=mt, r>=0, norms a_i=||x_i||>=r, S=t sum a_i, P=t sum a_i². Let g be HN of node weights t x_i alone, h HN with extra weights z_w, G=||g||, H=||h||, D=deg g, gamma=sum local contacts of g with z_w, Z=sum||z_w||. Source hypotheses:
  P+b<=rH, H²<=G²+2gamma+Z², G²+2D<=S².
And mean eta=g/M has parabolic degree for extra weights >=(gamma−D)/M (homogeneity of contacts and upper bound for scaled degree). These assumptions are exactly the source used; no new geometric conclusion without them.

Define nonnegative defects V=MP−S² = t² sum_(i<j)(a_i−a_j)², A=G²+2gamma+Z²−H², B=S²−G²−2D, C=rH−P−b; S−Mr>=0. Direct expansion gives the EXACT scalar identity
  (gamma−D)/M
    = b−Z²/(2M) + [(H−S)²+2V+2(S−Mr)H + A+B+2MC]/(2M).
All terms nonnegative. In particular the stronger conditional bound is
  parabolicDegree(eta) >= b−Z²/(2mt),
rather than b−Z²/(mt) in source 618–626. This is an improvement, not evidence that the original weaker inequality is false. The stronger second-order precursor at 264–280 retains
  A >= (dist(g,h)−Z)²,
because new+Lipschitz gives H² <= G²+2gamma+2Z dist(g,h)−dist(g,h)². At 283–291, attained G²<=S G−D yields B>=(G−S)². Thus both A,B can be bounded further by explicit squares when the same HN laws hold. Algebraically the half-factor is sharp from the three scalar constraints alone (e.g. M=S=G=H=r=1, b=0, D=0, Z=1, gamma=−1/2, a_1=t=1). This tuple is not claimed realizable geometrically, and the stronger precursor distance constraints might rule it out; the full HN optimum remains open.

In CheapestLifts 198–226, let F be an off-node HN fibre. The contact lower bound is sum b_v+chi sum H_Lambda(x_v)−Delta <= <tau,jF>; the height upper bound is H_Lambda(F)<=sum height+E_h. Subtract chi times the upper bound, valid since chi>=0, and use the cheapest gradient for centered F, then ||F||<=||HN||. This cancels prices and gives the source lower bound with chi E_h. The bound on height from Lipschitz 398–437 comes from log sigma <=(k+1)² log(2M0) for house bound M0>=1, approximate definable total norm <=2L, sum of squared norms plus squared fibre norm <=2(2L)². Their resulting height error is 4(k+1)² log(2M0)L², not a uniform absolute error. Assumptions off-node, distinct points, centered flags, integral lifts, and finite witness approximation remain; classical proximal existence does not supply them.

CheapestLifts 239ff selects m+1 integers N+1..N+m+1, m<N, drops a shortest lift, and fixes eta BEFORE choosing the test family. All nodes are disjoint from any light condition of house <=N, and <=2N. Finite minimizing choice of index is legitimate, no compactness needed. The HN construction tests every finite distinct family using the same eta. With rho=profileNorm a, r>0 and price parameter chi, source degree budget can be reduced to
  Delta + m r ((t rho)²/2 + eps rho) + n e
    + (n R)²/(2 m r t)
    + chi*4(m+n+1)² log(4N) (m r t rho+nR)².
Only halving the interpolation term, not the remaining terms, is justified by section 2. Exact refinements depend on family and are not claimed uniform. This proves existence of a finite-degree witness under candidate prerequisites, not attainment of the global infimum of meeting-condition degrees. The latter would require a closedness/compactness or separate variational argument and is not asserted by this theorem.

When chi=0 and other parameters fixed, set Q=mr>0, Z0=nR>0, rho>0. The t-dependent two-term error Q rho² t²/2+Z0²/(2Qt) is minimized for t³=Z0²/(2 Q² rho²), derivative monotonicity or strict convexity, minimum 3·2^(-5/3)(Z0^4 rho²/Q)^(1/3). Original unhalved interpolation gives a larger minimum. If Z0=0 then inf as t→0; if rho=0, inf as t→infinity absent other restrictions. For Q→infinity with fixed rho,Z0, the minimum tends to0, but Q eps rho also must tend to0 and small-gap r, m<N, chi E_h constraints must be checked in each application. In particular fixed positive eps cannot be ignored by increasing m, and chi>0 can cause the height term to grow. No general degree-infimum attainment or unconditional convergence inferred.

## 3. Profile and pair forcing

Profiles 151–176: interlacing ensures c<=a and compact support bounded away from mu=0. For b<=min(e,mu) where a differs from c, take a bound T>=sup b. Let low=min(e,min(T,mu)), high=e−low. Because low<=mu at positive parameters, (low,0) has small gaps; reversed (0,high) is rising. The two profiles sum after swapping the second component. Integration gives <c,e>+<a−c,b> <= <a,low>+<c,high>. This reconstructs source forcing algebra conditional on geometric conversion by IsLocalDegreeCondition. Pairs 46–82 embeds (e,0) in chart; zero second profile makes its translation tests vacuous and preserves norm. Scaling by t multiplies norm and height/translation weight as specified; if e=1 on support of a, then also on support of c, so <c,e>=mass(c). Hence condition beta<=t mass(c)+gapWeight(t)−t eps||e||. No omission of the full-norm error.

Independent integral observation: put finite positive measure nu on mu>0 with density sum_{coordinate,digit}(a−c)/mu. Compact support, finite coordinate and digit count and bounded profiles justify finiteness and Tonelli. Then G(t)=gapWeight(t)=integral min(t,mu)dnu=integral_0^t nu((s,infinity)) ds. G is monotone, concave, Lipschitz with constant nu(all), and (if support in [l,u], l>0) linear G(t)=t nu(all) up to l, constant G(t)=integral mu dnu after u. One-sided derivatives are nu((t,infinity)) on right and nu([t,infinity)) on left for t>0. Here no atoms (ordinary density), hence they agree. The deficit to saturation is exactly integral_(mu>t)(mu−t)dnu. Cutting below s replaces nu by restriction mu>s; gap-weight loss is integral_(mu<=s) min(t,mu)dnu. If per-profile gap <=B and at most J coordinate/digit pairs nonzero, cutting from l to s>=l loses at most B J(s−l) in degree and at most B J log(s/l) in gap mass (also B J(s−l)/l). Its profile squared L² error is <=B² J log(s/l). These are exact/proved upper bounds on profile quantities, not a claim about the digit-point metric absent the source's transfer theorem. Profiles 214ff obtains pointwise cut convergence under full norm and transfer; this provides a separate quantitative bound on the input profile loss.

## 4. Reproducible exact checks

Python 3.12.16, standard library only. Ray minimizers: 2,925 objective competitor inequalities, 57 nontrivial sharp height cases, 1,125 price stability checks. Scalar interpolation: 25,400 exact rational identities, 100 equality cases of abstract half-factor including degenerate Z=0; not geometry or Lean kernel checks. All arithmetic exact. Code:

```python
from fractions import Fraction as Q
from itertools import product
n=sharp=stable=0
for x,L,c in product(range(9),range(5),range(5)):
    y=max(0,x-c*L)
    gap=x*x-y*y
    assert 2*c*L*x <= gap+(c*L)**2-(abs(x-y)-c*L)**2
    if c*L>0 and x>=c*L:
        assert 2*c*L*x==gap+(c*L)**2
        sharp+=1
    for w in range(13):
        J=lambda w: Q((x-w)**2,2)+c*L*w
        assert J(w)-J(y)>=Q((w-y)**2,2)
        n+=1
    for c2 in range(5):
        z=max(0,x-c2*L)
        assert abs(y-z)<=abs(c-c2)*L
        if c2>=c:
            assert L*z<=L*y and z<=y
        stable+=1
count=equal=0
for x1,x2,t,r,h,g,Z,k,j in product(range(4),range(4),[Q(1,2),Q(1),Q(2)],range(4),range(5),range(5),range(4),range(2),range(2)):
    if r>min(x1,x2):continue
    M=2*t;S=t*(x1+x2);V=M*t*(x1*x1+x2*x2)-S*S
    if g>S:continue
    D=Q(S*S-g*g,2)-k
    if D<0:continue
    gamma=Q(h*h-g*g-Z*Z,2)+j
    b=r*h-t*(x1*x1+x2*x2)
    A=g*g+2*gamma+Z*Z-h*h
    B=S*S-g*g-2*D
    C=r*h-t*(x1*x1+x2*x2)-b
    bound=b-Q(Z*Z,2)/M+((h-S)**2+2*V+2*(S-M*r)*h+A+B+2*M*C)/(2*M)
    assert (gamma-D)/M==bound
    assert bound>=b-Q(Z*Z,2)/M
    count+=1
    if bound==b-Q(Z*Z,2)/M:equal+=1
print("prox competitor checks, sharp height cases, price stability checks:",n,sharp,stable)
print("scalar mean identity checks, half-factor equality cases:",count,equal)
```

## Status and next

Proved abstract complete-cone proximal existence and error bounds, exact scalar identity improving the HN interpolation constant conditional on the HN hypotheses, and quantitative profile integrals. No claim of full rank-module existence, geometric realization of scalar extremizers, or transport to internal BSD manuscript states. Lean/lake unavailable. Next: New/Lift/FullNorm/Curve.lean (uses meanHN and chooses a limit; verify compactness/degree preservation and quantifier order), then Residue/OneDigit and FullNorm/Shear consumers of pencil conditions; check actual parameter schedules and use refined error where applicable. Non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap proved.
