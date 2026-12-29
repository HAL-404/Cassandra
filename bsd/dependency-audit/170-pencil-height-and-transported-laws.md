# Audit 170 — pencil height, projection and transported laws
2026-12-29 Central. Continued audit 169; read RESEARCH_CHARTER.md, current dated research log and audit 169 before edits. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Definition 5.19, Proposition 5.20, §5.4.1 pp.336–342; Theorem 4.16 pp.125–126; Lemma 3.19 pp.38–39 and Lemma 4.20 pp.129–130. Pre-Dec-19 baseline unchanged. This is an implication audit of Prop.5.20, NOT establishment of 5.19 input data (next §5.4.2).

## A. Inputs and lattice separation (pp.336–339)
5.19 stipulates legal anchor flags satisfying 4.14 with stability and spectator invariance, height <=0 through g, bounded scores [-A,A], sign symmetry at designated indexes, horizontal basic and pencil leakage bounds on full/standard boxes. On standard boxes it *assumes* remote laws, CAT midpoint approximation O(W^(-.98)), small tests/catalyst negligible, D=O(W^1.958) with parameter-independent value up to infinitesimal on one tile, and witness families satisfying 5.18. These are substantive assumptions, not obtained merely from height calculation.

Use width increment b=R/(2 eta_h), left frequency s (the slot variable, not a register), pencil a=a0,c=a2b_torsion. Height quadraticity and claimed diagonal h* give h(z)/n=R/eta_h for z=(M/c_h)y_i. Lemma 3.19 explicitly asserts both pencil multipliers nonzero test units with numerator cost <=b, denominator zero cost and two choices of Bezout coefficients with archimedean bound -b and allowance 2b at only 2 or only 3 in normalized units. Source revisited pp.38–39. These global theta and scalar identities remain dependencies; no independent construction from this audit. Split lattice and ratio mods at 2,3 permit the comparison collar at width zero
E_sep <= 3 A*(thickness/s)*(2 log rd(K)+log 6)
in flag height, conditional on stated depth sum and weights. Each cut absolute degree change normalized <= (thickness/s)(2log rd(K)+log6); score-range accounting incl whole endpoint gives 3A. Whole degree negligible and lower slope on quotient implies upper bound on any cut degree via degree additivity; hence flag height lower bound -e at g with e negligible. Sign choice below must use such uniform lower bound, not exact positivity before coarsening.

## B. Exact pencil algebra and conditional kernel lattice
Assume commuting automorphisms a,c on same underlying object. Row (a,c) and column (-c,a) give an exact sequence from one copy to two to one: a(-c)+ca=0; row surjective since a invertible; column injective; for (x,y) in kernel, t=a^-1 y gives (x,y)=(-ct,at). Thus for cut V, U=aV+cV, K=c^-1 V intersect a^-1 V and exact sequence 0→K→V⊕V→U→0. If epsilon=|V+a^-1 cV|-|V| then |U|=|V|+epsilon, |K|=|V|-epsilon. U contains aV; K contained in a^-1V. This relies on commutation, not just invertibility. Counterexample over F3²: a=[[0,1],[1,0]], c=[[0,1],[1,1]], V=span(e1), dim U=1 and dim K=0 while 2dim V=2; noncommuting row-column composition nonzero. Numerical first pass without commutation indeed failed, corrected test to the actual assumption and retained failure as necessity diagnostic. Not a counterexample to candidate commuting multipliers.

For the induced bundle, assume the width/twist/rounding rules and both Bezout rows supplied by 3.19. Given gamma_a a+gamma_c c=1, inverse to column on kernel is row (-gamma_c,gamma_a); two different rows coincide on this kernel by uniqueness. Enlarge minus lattice at 2 by negative power of cost magnitude 2b; twist by corresponding positive power identifies modified minus width with plus width, with negligible offset adjustment at F. Clearing row by this same power has archimedean bound -b+2b=b and finite denominator allowance cleared under 3.19. Thus inverse maps integrally into 2-enlargement; same at 3. Since two restrictions equal, pairing into two bundles factors through their diagonal meet. On each place a lattice is unchanged in one enlargement, so local intersection equals original. This proves conditional integral inverse into original minus bundle. Independent elementary analogue: 2^-m Z^d intersect 3^-n Z^d=Z^d by coprimality; two enlargements at SAME prime need not recover original (e.g. 2^-1 Z intersect 2^-2 Z =2^-1 Z). The actual arithmetic implication requires the candidate's local diagonal specialization and degree/rationality, not only this analogy.

Fresh pinned candidate [34] https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex lines 13350–13475 (bundle meet diagonal and rational identity, lower/upper slopes), 13880–14020 (modification comparison, local lattice intersection on diagonal, index/degree and graph formulas). These express formal rules conditional on model, not independent proof of realizability.

## C. Expected height and leakage (pp.339–340)
Assuming integral row and integral inverse just established, degree separation gives deg U+deg K>=2deg V. Shift plus width back to canonical by negative dyadic power and minus by positive power; using twist and change-of-lattice sign as stated, subdegree changes -b|U|/s and +b|K|/s, respectively (up to uniform negligible normalized collar). Then averaged negative degree increases by at most b epsilon/s. Divide by mu and integrate threshold gaps: expected height increment <=(b/s)j_ratio plus collar, where j_ratio is normalized integrated leakage. Include signed bottom endpoint: after return both flags have same entire underlying bundle so whole-degree contributions cancel; no omitted negative-score correction. At standard boxes bound per marker j_ratio<=2 eta_h(h C[e_i]+o(1)); s>=R ensures b/s times 2 eta_h <=1. Summed expectation <=h Tr C + o(1), using standard finite r_alg.

For a generic cut transform F_+(V)=aV+cV, F_-(V)=c^-1 V intersect a^-1 V (underlying), lengths sum 2|V|. Both monotone and equivariant under any commuting test T and scalar shifts provided the action rules hold. Thus F_±(V intersect TV) subset F_±(V) intersect TF_±(V); summing and subtracting from total transformed lengths proves (j_T(F_+(V))+j_T(F_-(V)))/2<=j_T(V). Integrate: conditional expected leakage never increases under each next pencil (tower property across sign patterns). No claim that each sign individually decreases leakage. By containment in B, d1(F_+(Z),aZ)=j_ratio and d1(F_-(Z),a^-1Z)=j_ratio, before width adjustment; because scalar stability gives shift invariance by invertibility/equal length, the same comparison holds after shift. Iterating comparison errors via triangle/isometries, use Lemma4.20 (balanced-product leakage, dependent on 3.24 and 3.19) for signed-to-prescribed marker changes. Ensure normalization factor 2 converts leakage to d1 for operator displacement, whereas this nested-cut comparison has no factor 2. For r_alg standard, each sign pattern probability 2^-r_alg; from nonnegative leakage and expected bound, each intermediate leakage <=2^r_alg times original bound. On full box g-moderation of height follows expectation and lower bound as below.

If final H_σ>=-e for all N=2^r_alg patterns and mean H<=M then any pattern H_σ<=N M+(N-1)e, by summing other N-1 lower bounds. At designated lookup indices choose pattern <=M by averaging and use prescribed single symmetry permutation to undo signs to accuracy; not a common pattern for every slot required but choices jointly legal. If all-positive pattern used elsewhere, height <=2^r_alg h Tr C+o(1). In printed PDF 2^r_alg is a power, not 2*r_alg (plain pdftotext loses super/subscripts). Compare with Theorem4.16 (1). Permutation intertwining defect rank r bounds discrepancy of images of any cut <=2r: on kernel of difference the images agree, each image changes by at most r. Uniform score range multiplier <=2A; requires actual legal rank formula and r sufficiently negligible. Branch permutation integral both ways preserves degrees. This reconstructs height/approximate unsigned insertion under supplied assumptions; 5.19 sign symmetry is essential to improved diagonal bound.

## D. Return comparison and distance (pp.340–341)
Use 4.14 on actual inputs, PP length/weight comparison from (L) on stable intersections, monotonic projection of intersection into intersection of projected cuts; normalized discrepancy after projection ≤ normalized discrepancy before + uniform collar, weighted averages computed before coarsening. Integrating gives projected flags d1-close to intended X with accuracy cacc; d2²≤2A d1. Uniformity over score gaps follows only with internal maximum selector. 5.14(6) identifies Pi of actual high projection with low reduction of actual affordable return and D independent of tile to that accuracy. Replacing actual high projection by X uses nonexpansion and sqrt(2D) Lipschitz; finite bound |D(x)-D(y)|≤sqrt(2D(x)) d2(x,y)+d2(x,y)^2/2. Even if D itself large, A moderate and accuracy sufficient. Cheap shears commute with Pi and preserve D. All comparisons require reciprocal scales moderate where taking quantitative errors; no promotion of arbitrary error through registers.

Metric lemma: if D(x),D(y) within e of common c and midpoint m within r of some motion point z with |D(z)-c|≤e and sqrt(2D(z))≤B, then |D(m)-c|≤e+B r+r²/2. Midpoint convexity gap <=2e+B r+r²/2. With 5.14(3) implies |d2(x,y)-d2(Pi x,Pi y)|≤sqrt(8(2e+B r+r²/2)); possible additional midpoint defect also bounded by this gap. For candidate B=O(W^.979) and r=O(W^(-.98)), product O(W^(-.001)); distance loss O(sqrt(e)+W^(-.0005)). This quantitative conclusion uses e negligible/infinitesimal as appropriate; it does not claim distance equals at accuracy cacc from that power alone. Without control on magnitude D, near-midpoint motion approximation does not force near-cost equality. D constancy across tiles (at accuracy cacc) and on distinguished motion (infinitesimal) propagate through the stated bounds; no circular use of 4.16 to establish its own input data.

## E. Unsheared laws — independent stop-loss rigidity and uniform integrability
For a finite law or real random variable T, define H_±(t)=E(±T-t)_+, t≥0. They are nonnegative, decreasing, 1-Lipschitz, and Tonelli/pointwise integration gives 2∫_K^∞(H_++H_-)dt=E(|T|-K)_+². If intended law T and returned law T' satisfy H'_±≤H_±+eps uniformly on [0,2A] (all scores differences bounded by 2A before coarsening) then excess-square tail bound for T' ≤ excess-square tail for T+8A eps (assuming eps>=0). For |T'|>2K, T'^2≤4(|T'|-K)_+², so uniform integrability of squares transfers when A eps→0. Uniform absolute errors for all internal thresholds and growth of A therefore material; pointwise standard hinge comparisons alone would not control escaping second-moment mass. E.g. T_n=n with prob 1/n² else 0 converges weakly to 0, second moment 1; not uniformly integrable. Standard tightness follows from bounded second moments; on real subsequential weak limits uniform integrability gives convergence of squares and hinges. Historical comparator: Billingsley, *Probability and Measure*, 3rd ed. 1995, Theorem 16.14 (UI plus convergence implies expectation convergence; for weak convergence use distributional convergence/truncated functions), https://www.colorado.edu/amath/sites/default/files/attached-files/billingsley.pdf, pp.216ff and 352 (public text checked). Candidate requires analogous standard law extraction at residue, not automatic from real-sequence theorem.

If two finite-second-moment real laws have H'_±≤H_± and equal second moment, integrated sum of both nonnegative differences zero, hence each continuous gap identically zero. The right derivative of H_+(t) is -Pr(T>t), from dominated convergence of difference quotient; H_- similarly determines negative tail. Together with total mass 1, both determine atom at zero and entire law. Thus equality of d2 plus hinge contraction recovers Gaussian law for each asserted unsheared pair, without assuming joint independence/one common probability space. Quantitative finite variant: if exact hinge dominance and moment gap Delta>=0, gap functions 1-Lipschitz (each hinge has slope in [-1,0]), so a gap of height M contributes ≥M²/2 on interval to right of that threshold. Since total integral Delta/2, sup gap≤sqrt(Delta). With approximate dominance eps on [0,L] and support ≤L, negative area over both signs ≤2L eps, giving sup positive gap≤sqrt(max(0,Delta+4L eps)), with Delta signed second-moment gap. This follows from same right triangle until L because gap vanishes at L. This is a supplementary error bound, not needed for exact standard-law implication.

To derive dominance as in P.341: shifting one affordable flag by t preserves affordability for all required moderate thresholds since whole scaled height O(lambda log(1/lambda)) and t moderate at P. Reduction preserves shifted d1 and trace under 5.14 and normalized cut laws. Positive part expectation = (E absolute difference + E signed difference)/2; trace difference determines signed term. Then 5.14 hinge contraction plus return comparison yields uniform error collar, which must be negligible even after multiplying by A. Candidate [34] lines 12691–12815 freshly read for pooling, normalization, pair distances, lifting nested cuts and coarsening. They explicitly assume jointly legal representatives/coarsening; retain that.

## F. Tests and scalar variational energy (pp.341–342)
Equivariance/nonexpansion passes smaller tests and catalyst from X to Pi X. Basic tests need d1 error o(eta) after comparison, not mere standard equality; it is a separate quantitative premise. Transfer to main slots via (G) on normalized PP systems and inexpensive numerator/inverse denominator graphs. 5.19 witness at actual lookup must satisfy all 5.18(1)–(3) including o(eta) return resolution; no construction provided by 5.20. Applying 5.18 yields scalar lower bound h_tau(a), a=st(v C[l]). For metric on D,C in 4.16, standard log drop x in v and y in C[l] has row squared metric >=x² and column >=y²/2 by Rayleigh bounds: any quadratic ratio between endpoints lies between min/max generalized eigenvalues, so squared log ratio bounded by sum squared log eigenvalues. Then x²+y²/2=(x+y)²/3+3/2(x-(x+y)/3)². Equality achieved for z=x+y by keeping h fixed and changing v by exp(-z/3), changing C only in C-whitened direction corresponding to l by exp(-2z/3). This attains row+column cost z²/3 and penalty z²/(6tau); no independent existence of flags required for matrix identity. h_tau continuous (169 1-Lipschitz in a); for tau in compact positive range, both H_tau and h_tau with uniform upper bound B have |value(tau)-value(sigma)|≤B |tau-sigma|/tau_min by scaling only the nonnegative distance term. Finite standard net upgrades pointwise time lower bounds to compact uniformity if bounds on a/centers uniform. Coarsening to smaller scale requires lift nested competitors with matching lengths and moderate score/range as 4.16 explicitly states. No arbitrary filtration beyond legal domain. This is conditional conclusion 5.20, not an independent proof of 4.16 without 5.21.

## G. Exact controls
Python3 standard library. F3² all 6 subspaces and GL2(F3); test pencil cut identities for commuting a,c, expected leakage with a=1 and commuting c,T; noncommuting diagnostic separately calculated. No cryptographic target. Exact rational energy identity.
```python
from fractions import Fraction as Q
from itertools import product
p=3
O=frozenset({(0,0)})
whole=frozenset(product(range(p),repeat=2))
spaces=[O]+[frozenset((k*x%p,k*y%p) for k in range(p)) for x,y in [(1,j) for j in range(p)]+[(0,1)]]+[whole]
def dim(V):return {1:0,3:1,9:2}[len(V)]
def join(V,W):return frozenset(((a+c)%p,(b+d)%p) for (a,b),(c,d) in product(V,W))
def img(A,V):a,b,c,d=A;return frozenset(((a*x+b*y)%p,(c*x+d*y)%p) for x,y in V)
def mul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def inv(A):
    a,b,c,d=A;u=pow((a*d-b*c)%p,-1,p)
    return tuple(u*x%p for x in (d,-b,-c,a))
GL=[A for A in product(range(p),repeat=4) if (A[0]*A[3]-A[1]*A[2])%p]
n=m=0
for a,c,V in product(GL,GL,spaces):
    if mul(a,c)!=mul(c,a):continue
    U=join(img(a,V),img(c,V))
    K=img(inv(c),V)&img(inv(a),V)
    eps=dim(U)-dim(V)
    assert dim(K)==dim(V)-eps
    assert img(a,V)<=U and K<=img(inv(a),V)
    assert dim(U)-dim(img(a,V))==dim(img(inv(a),V))-dim(K)==eps
    n+=1
for c,T,V in product(GL,GL,spaces):
    if mul(c,T)!=mul(T,c):continue
    def transforms(V):return join(V,img(c,V)),V&img(inv(c),V)
    def leak(V):return dim(V)-dim(V&img(T,V))
    U,K=transforms(V);A,B=transforms(V&img(T,V))
    assert A<=U&img(T,U) and B<=K&img(T,K)
    assert leak(U)+leak(K)<=2*leak(V)
    m+=1
print("pencil cut pairs",n,"commuting leakage cases",m)
# exact scalar metric energy decomposition
n=0
for x,y in product([Q(i,10) for i in range(-15,16)],repeat=2):
    z=x+y
    assert x*x+y*y/2==z*z/3+Q(3,2)*(x-z/3)**2
    n+=1
print("metric energy cases",n)
```
Executed output:
```
pencil cut pairs 2304 commuting leakage cases 2304
metric energy cases 961
```
Additional exact hinge/area models: v four equally likely integer values, u conditional mean on two pairs; all 7^4 cases and five thresholds. Finite ordinary laws, not candidate arithmetic law.
```python
from itertools import product
from fractions import Fraction as Q
n=m=0
def hinge(V,t,sign):return sum(max(sign*x-t,0) for x in V)/len(V)
def m2(V):return sum(x*x for x in V)/len(V)
def area(V,K):
    pts=sorted({K}|{abs(x) for x in V if abs(x)>K})
    return sum((b-a)*(hinge(V,a,1)+hinge(V,a,-1)+hinge(V,b,1)+hinge(V,b,-1))/2 for a,b in zip(pts,pts[1:]))
for v in product(map(Q,range(-3,4)),repeat=4):
    u=((v[0]+v[1])/2,)*2+((v[2]+v[3])/2,)*2
    for K in map(Q,[0,Q(1,2),1,2,3]):
        assert 2*area(v,K)==sum(max(abs(x)-K,0)**2 for x in v)/len(v)
        assert 2*area(u,K)<=2*area(v,K)
        for sg in [-1,1]:
            assert hinge(u,K,sg)<=hinge(v,K,sg)
        n+=1
    assert m2(u)<=m2(v)
    if m2(u)==m2(v):
        assert sorted(u)==sorted(v);m+=1
print("hinge and tail levels",n,"equal second moment cases",m)
```
Executed output:
```
hinge and tail levels 12005 equal second moment cases 49
```
No failures under stated commuting hypotheses; initial intentionally unrestricted computation failed and explicit counterexample documented in B. Zero numerical rounding error, no Lean run. 

## H. Status
Conditional reconstruction of 5.20 pp.336–342 complete, including integral-kernel two-place implication, expectation/height and law transfer bounds, metric scalar minimization. Unresolved: Proposition5.21 construction of 5.19 data, actual legal model, spectral CAT(0), all-dimensional modular seed, AR/AH/SA, ERH and BSD. No decisive global counterexample. Next §5.4.2 pp.342 onward, 5.21 stage lookup and insertion, Frobenius shear and resolution where D nearly constant. No expenditure, other repository writes, publication or cryptographic testing.
