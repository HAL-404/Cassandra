# Audit 187 — comparator uniformity and one-slot law
Date: 2026-12-30 (Central). Continuation of audit 186. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, PDF/printed pp.352–358 (Def.6.3, Thm.6.8), 399 (6.12), 400–401 (6.10 application), 404–405. Baseline unchanged; this is a new conditional proof reconstruction, not independent establishment of the manuscript's generalized-category axioms.

## 1. Exact shear increment (independent real-matrix lemma)
Write C=C0, S=s*, delta=epsilon/(N sqrt(S)), h=exp(r_alg/lambda)>=1, v=1, c=exp(2/lambda). Def.6.3 gives the relative row form against the identity, after removing the common shear by congruence:
Q(theta)=[[h+theta^2,theta],[theta,1]], theta=delta sqrt(S/s).
Its determinant is h, trace h+1+theta^2. Put t=(h+1+theta^2)/(2 sqrt(h))>=1. The positive eigenvalues have logs (log h)/2 +/- arcosh(t), so the squared row log-distance is (log h)^2/2+2 arcosh(t)^2. For t>1 the derivative of arcosh(t)^2 is 2 arcosh(t)/sqrt(t^2-1)<=2 since sinh(z)>=z for z>=0; the derivative extends at 1. Thus
0 <= D(I,Q(theta))^2-D(I,Q(0))^2 <= 2 theta^2/sqrt(h) <= 2 theta^2.
This holds at h=1 including the repeated-eigenvalue case; no differentiability of individually ordered eigenvalues is needed. The column contribution (half the sum of squared column log-eigenvalues, Def.6.3) cancels exactly. On the band |log(s/S)|<=l/2<=0.05, the normalized increment is at most 2 exp(0.05). For movement of the comparator itself with h fixed, diagonal normalization gives a determinant-one shear with theta/sqrt(h); its squared distance is 8 asinh(theta/(2 sqrt(h)))^2<=2 theta^2/h. The ideal reference obeys the same bound with h=1. Consequently each one-round switch has limiting rescaled movement <=sqrt(2 exp(0.05)), and the 4-step alignment movement is <=4 times this. These bounds transfer only assuming Def.6.3 and common marker isometries/packed law already hold. Fixed-epsilon limits precede tangent rescaling; finite reference comparisons allow positive slack.

## 2. Path-to-reference estimate
Use p.358: b=min(1,C/|V|) (b=1 at V=0), q=j-1+t, 0<=t<=1, 0<=xi<=1, |u|<=1, K'=K>=N^2, layer L=2Cq(xi-1/2)/K. Main path minus reference (j+2+eta u)V is -tbV + [(eta-tb)_+-eta]uV+L. Since |bV|<=C and |(eta-tb)_+-eta|<=tb, its absolute value is <=2C+CN/K. Storage path minus (j+eta u)V equals j(bV-V)+(q-j)bV+[(eta-qb)_+-eta]uV+L. The last jitter term is bounded by q|bV| in general, but more sharply by eta|V|<=eta(C+|V-clip_C V|). This gives RMS <= (N+eta)tau+(1+eta+N/K)C. Since N>=1 and eta<.1, it is O(C_+ + N tau). For actual flags, contraction on aggregate distance to the ideal trajectory adds at most beta_in. Initialization, bounded round displacement and temporary sector shifts add O(C); fixed finite path approximation adds a bounded error on a suitable filter set. If B=C_+ + N tau + beta_in, each participating reference distance is <=k B with k independent of the actual input, conditional on the earlier legal-operation assumptions.

## 3. Pairing and switch bookkeeping
For suffix probes the centered comparator-reference difference in standard part vanishes by prefix law and suffix preservation. For paired probes align both registers to phase (j+2)epsilon/N, with <=4 step changes before marker insertion. On the aligned reference/comparator pairs the change of the uncentered pairing in (6.10) is rank fraction times trace change; subtract p0 times trace change (p0 the standard rank fraction). At fixed epsilon the rank discrepancy is infinitesimal, so the centered difference vanishes in standard part. Transport back by the centered pairing Lipschitz bound (audit 184, <=1/2 in normalized RMS when centering at p0). Thus the bounded number of alignments gives a bound O_lambda(1) in delta units. Identical temporary shifts on both flags do not amplify the mutual distance; comparisons through shifted references are justified by the same isometry. No new uniform arithmetic realization of (6.10) is claimed.

For metric d in delta units define H(x)=d(x,g_new)^2-d(x,g_old)^2. The four-point inequality gives |H(x)-H(r)|<=2 d(x,r)d(g_new,g_old). Take r=old reference, g_old/new corresponding comparators: Section 1 bounds H(r), comparator movement, and Section 2 bounds d(x,r). Thus each switch costs at most O_lambda(B), not O(beta_in^2). By (6.12), adding centered probe of duration a costs <=2a|D_P(F)-D_P(G)|+a^2||1_P-p0||_2^2. The pairing difference through the reference is <= k B + O_lambda(1); norm squared <=1/4 if p0 is the exact rank fraction, or <=1 with finite approximation, enough here. Since each a<=8C, sum a^2<=8C sum a, and sum a<=8CN, total cost including N switches is <=O_lambda(N C_+ B); at most factor two converts pair-average to sum. Interpolation of alternatives preserves squared distance upper estimates by CAT(0) convexity. Assumptions: normalized CAT(0) four-point inequality, contraction and integral grading, (6.10)/(6.12), and finite prescribed path construction in preceding audits.

Uniform quantifier: fix standard layout, sector resolution, and finite choices. Put all bounds for reference comparisons (including finite errors), trajectories and durations on one common filter set; they do not depend on x. Enlarge the constants in O_lambda to cover bounded errors, e.g. bound a reference movement by its limiting bound plus 1. Because B>=1 and C_+>=1, these errors are absorbed in O_lambda(N C_+ B). Then the pointwise literal inequalities apply simultaneously to every allowed x, even if beta_in is unbounded, provided arithmetic is ordered and these inequalities hold there. This establishes the stated big-O + fixed slack form conditionally; it would NOT establish that a vanishing coefficient times arbitrary unbounded beta_in is an additive o(1) with a predetermined sharp coefficient. No such sharp coefficient is stated. An arbitrary-input limit exchange would not suffice.

## 4. One-slot law
At t=1, main output minus input in delta units is exactly -clip_C(V)-eta u clip_(C/eta)(V)+2Cj(xi-1/2)/K, using bV=clip_C(V) and min(eta,b)V=eta clip_(C/eta)(V). Multiply by delta/epsilon=1/(N sqrt(S)) to get (6.3). Conditional on s,V and the chart's assumed independent uniforms u on [-1,1], xi on [0,1], the mean is -clip_C(V)/(N sqrt(S)), and conditional variance is [(eta clip_(C/eta)(V))^2/3+C^2 j^2/(3K^2)]/(N^2 S). Thus the conditional second moment is the squared mean plus this expression; since all terms are clipped it is finite, including on any positive-length subband. Independence and log-uniform s are inherited from §6.4.1, not proved by algebra; uniqueness of the rescaled line and radial splitting are earlier dependencies. RMS errors vanishing in delta units also vanish in epsilon units for fixed N,S; triangle inequality controls distances, and Cauchy–Schwarz controls second moments when the limiting norms are finite. Common-quotient and matched-band joint laws are NOT discharged here.

## 5. Historical source checks, separate from new claim
- Berg and Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geometriae Dedicata 133 (2008), 195–218, institutional abstract https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ confirms CAT(0) characterization by quadrilateral cosine <=1; paired orientations yield absolute Cauchy–Schwarz for metric quasilinearization. Direct open was inaccessible this run; earlier audit 184 checked the same dependency. This theorem concerns genuine geodesic CAT(0) spaces, not a proof that the manuscript category satisfies those hypotheses.
- University of Adelaide repository thesis, §3.3.2 Defs.3.37,3.41–3.42 pp.73–75, https://digital.library.adelaide.edu.au/server/api/core/bitstreams/19dc60cb-6c1b-48f5-97ca-4940834a7089/content#page=85 (indexed approximately 2023, exact date not newly checked). Generalized eigenvalue formula verified in the public PDF. Classical SPD distance, not an identification with the manuscript's flags. Pre-cutoff corroboration; no post-cutoff proof authenticated by these facts.

## 6. Reproducible checks
Python 3 standard library, exact rational arithmetic; matrix determinant/trace, clipping endpoint and path, four-point identity on the real line. The path test uses the sufficient storage bound established above. No external cryptographic targets, no floating-point or Lean verification. Code:
```python
from fractions import Fraction as F
from itertools import product
def clip(x,c): return max(-c,min(c,x))
mat=path=sw=0
for h,t in product([F(i,4) for i in range(4,17)], [F(i,8) for i in range(-16,17)]):
    A,B,D=h+t*t,t,F(1)
    assert A*D-B*B==h and A+D==h+1+t*t
    assert A>0 and A*D-B*B>0
    mat+=1
for C,V,u,xi,j,t in product([F(1,2),F(1),F(2)],range(-5,6),[F(-1),F(0),F(1)],[F(0),F(1,2),F(1)],range(1,5),[F(0),F(1,2),F(1)]):
    eta=F(1,16); K=16; N=4; b=min(F(1),C/abs(V)) if V else F(1)
    q=j-1+t; layer=2*C*q*(xi-F(1,2))/K
    main=V*(j+2-t*b+max(0,eta-t*b)*u)+layer
    storage=V*(q*b+max(0,eta-q*b)*u)+layer
    tau=abs(V-clip(V,C))
    assert abs(main-(j+2+eta*u)*V)<=2*C+C*N/K
    assert abs(storage-(j+eta*u)*V)<=(N+eta)*tau+(1+eta+F(N,K))*C
    if t==1:
        assert main-(j+2+eta*u)*V==-clip(V,C)-eta*u*clip(V,C/eta)+layer
    path+=1
for x,r,g0,g1 in product(range(-7,8),repeat=4):
    delta=lambda z:(z-g1)**2-(z-g0)**2
    assert delta(x)-delta(r)==2*(x-r)*(g0-g1)
    assert abs(delta(x)-delta(r))<=2*abs(x-r)*abs(g1-g0)
    sw+=1
print(mat,path,sw)

```
Expected counts 429, 3564, 50625. Checks are finite illustrations, not proof of the CAT(0) inequality or flag realization.

## Disposition
Bounded increment: independent explicit SPD shear inequality; conditional arbitrary-input comparator and filter-set proof, one-slot conditional moments. No new decisive global gap; actual generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. Next §6.5.1 Prop.6.17: common initial images and shell/bar/digit rectangles, check [34] §§16.1,16.3 and Lemma 3.87 before joint laws.
