# Audit 167 — specialization budgets, sector Jensen and return accuracy
2026-12-29 Central. Continuation of audit 166. Read RESEARCH_CHARTER.md, current 2026-12-29 research log and audit 166. Same uploaded manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA256 verified 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; printed pp.317–318, 321–325, 328–329, Lemma 4.103 p.257. Historical baseline unchanged. All implications below specify assumed model rules; none proves BSD.

## A. Finish the numerical implication in 5.12 (§5.3.2–3)
Let S count all leaf/arity/gate occurrences (no free duplication), c bound matrix costs, low parameters u,w,r, mu=wr; high U,t,r', mu'=tr', N=U/u. The p.323 displayed bound is O(S) times the sum of r/r', w/t, t/(Nw), N^(-.4)/r, (w log(2/r)+c)/mu', (t log(2/r')+c)/(N mu). For arbitrary positive target eta in residue F choose effective tolerance delta=eta/(10 max(1,C)) where C is a uniform constant bounding all implicit constants (or work at eta/F as the manuscript does). For r'=1/2, subdivide initial log band r0 into K equal parts with K>2Sr0/delta. With r=r0/K, choose dyadic a exceeding trim and max(S(1+c)/delta, Sw/delta, S(w log(2/r)+c)/delta); take t=2a so mu'=a. Then choose N greater than max(St/(delta w), (S/(delta r))^(5/2), S(t log4+c)/(delta w r)). All choices F-moderate when every starting parameter and its needed reciprocal are F-moderate and constants uniform; use sufficiently large standard powers. The actual allowed frequency U must exist in range, including rounding and prime restrictions. When the claimed frequency/menu and d>>F^j for all standard j apply, these bounds are compatible. Each term and trimmed graph cost S(1+c)/a is ≤delta separately. Weighted average over pieces preserves the bound because weights are nonnegative and normalized. This is a constructive numerical implication, NOT a proof of the existence of simultaneous legal tile diagrams, uniform degree/mass errors or prime estimates.

For actual high transfer p.325 specifies w~lambda², mu~lambda^2.1, mu' ≳lambda^1.02, N>=lambda^-8, r/r'~lambda^.06. In particular (correcting 166's illustrative stronger denominator assumption) c/mu'=O(lambda^.38) and w log(2/r)/mu'=O(lambda^.98 log(1/lambda)). r~lambda^.1 from mu/w; N^(-.4)/r=O(lambda^3.1); w/t <=O(lambda^.98) if r'<=1 and t>=mu'. With t on anchor thickness 2Ak lambda^.98 and k~lambda^(-.005), remaining terms t/(Nw)=O(A lambda^6.975) and t/(Nmu)=O(A lambda^6.875); high log factor is harmless with moderate inverse bandwidth and the stated anchor estimates. These are s-negligible under stated register separation, even after s-moderate occurrence multiplier. High normalized height O_s((t log(2/r')+c)/U), low scaled height O_s((w log(2/r)+c)/lambda), then integrate over bounded score range. The latter has terms O_s(lambda log(1/lambda)+lambda^.4). This yields zero cost of the specified Low specializations (not of every pool point).

For PP transfer on affordable remote cuts: let X be product of independent occurrence predicates/free variables, G graph of identifying variable copies, I=X intersect G, Y=projection I. Assuming degree upper/lower bounds in the scaled units, each of X,G,I,Y and X+G has s-moderate signed scaled degree: X sums occurrence bounds; G has integral domain degree; supermodularity gives lower bound for I from X,G minus upper bound for X+G; separation gives lower bound for Y from I minus upper kernel degree. All other upper bounds follow from subdegree bounds. Define R_m=deg(I)+deg(X+G)-deg(X)-deg(G), R_p=deg(kernel)+deg(Y)-deg(I) in compatible unscaled units. Both nonnegative by assumed axioms. Weighted meet excess ≤R_m, projection deficit ≤R_p by rebates. Projection contracts Delta, lengths of reduction agree exactly, so normalized discrepancy ≤(R_m+R_p)/sum h* (or with kernel collar at final lens quotient as 165). Equivalently divide scaled degree budgets by (u/lambda)sum h*, which (L) claims exceeds every standard power of s. This proves s-negligibility conditional on that denominator, occurrence bounds, exact copying and legal representatives; no multiplication by an unbounded number of arbitrary wires. Apply twice for cone/grade/offset/probe constructions by using both presentations in one system. Integrating over score lists of s-moderate size yields agreement at P. Local unit displacements contract under low reduction by joint-tail increases and compare at F; a uniform bound on component displacements bounds their positively weighted mean. The larger grid action/selector/spectral laws are retained assumptions.

Source dependency re-read: candidate [34] pinned https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex lines 13255–13350 (bundle, pole, regular PP subbundle), 13645–13690 (separation with rebate explicitly AXIOM), 13769–13826 (direct-copy meet/project transfer and cofinal bar argument). The latter fixed-tower cofinality argument does not by itself establish the moving-scale finite bridge normalization. Classical exact length comparator Stacks Project Lemma 10.52.3 https://stacks.math.columbia.edu/tag/00IV confirms additivity in short exact sequences, not arithmetic degrees.

## B. Cheap automorphisms (5.14(4), p.328)
For an invertible f:A→B of finite pole p(f)=deg A-deg graph(f), the inverse pole difference is deg B-deg A by swapping graph factors. Equal-degree ambient bundles are essential for equal poles (not true for arbitrary source/target degrees). The cut inequality from [34] gives deg S ≤p(f)+deg fS, and applying it to f^-1 gives deg fS ≤deg S+p(f^-1). Thus |deg fS-deg S|≤max(p(f),p(f^-1)). Finite poles preserve finite-degree subbundles under f both ways. Even without proving the manuscript's sharper max-cost offset bound, subadditivity of poles supplies a sufficient sum-cost bound whenever separate numerator and denominator pole estimates hold (or use common offset collar from p.328). At separated lattice, scaled cost error for score range W is bounded by W times O((w/lambda)log rd(K)+(c_num+c_den)/lambda) with separation comparison in both directions absorbed into constant. This assumes the claimed normalization of horizontal length and the canonical separated-lattice depth. For P-moderate W and cheap costs, negligible at P; log rd(K) m-moderate with stated register gaps. Since local unit action preserves joint lengths, distances to transported points unchanged. Abstractly a bijection on affordable lifts, equivariant reduction and cost difference at most e in both directions yield |D(fx)-D(x)|≤e. The transported optimizer has excess ≤2e, so by 166 variance d(Pi(fx),fPi(x))≤2 sqrt(e). At e=0 uniqueness gives exact equivariance on residue P. D=0 for specialization by A (nonnegative cost and zero-cost lift). Unit-transport and pole estimates still conditional.

## C. Return accuracy (5.14(6), p.328–329)
The original grid may only give cut-height moderation at g, not P. Affordability of a whole return follows instead from the nonnegative scaled cost at P and the norm identity/objective bound 0≤C(Y)≤Phi(Y)≤||X||²/2 (plus any negligible collar), so P-moderate scores imply P-moderate flag cost. A clamped minimizing lift competes in (R); return competes in D. If objective excess ≤epsilon, reduction distance ≤sqrt(2epsilon), not generally ≤epsilon. To have any prescribed finite tolerance delta one must ensure epsilon≤delta²/2; at a register, negligibility is preserved by square roots when the definition controls all powers. Do not promote the original grid's stated accuracy to P without further argument.
For tile independence use auxiliary common grid of ceil(s) equal gaps on [-A,A], spacing 2A/ceil(s), P-negligible and inverse s-moderate for nondegenerate A; if A=0 constant suffices. Repeat (R) with s instead of g only under its uniform regular-time and legal selector hypotheses. P.328 gives ukA/mu=O(lambda^5.895); N~lambda^(-.015); N^-1/4~lambda^.00375; log(number remote slots) g-moderate = o(N^(1/3)) (the latter is order lambda^(-.005)). Thus the claimed concentration/union-bound regime is numerically consistent with earlier 164, provided its uniform sample/error premises hold. Same aux time fractions x(t) through f imply equal norms of Y' through P; via the norm identity the objective values coincide through P. This is separate from the actual prescribed return reduction agreement. No independence of every representative or error beyond those scales is proved.

## D. Sector Jensen: independently reconstructed abstract implication (5.14(5), p.329)
Assume all 166 proximal hypotheses, cone addition nonexpansion, norm square expansion for sum, pairing superadditivity in either needed argument, and zero-cost specialized offsets/probes. Define Y as minimizer of F_t(y)=tD(y)+d(X,y)^2/2 for t>0. For fixed lift z, CAT(0) gives the two-point weighted distance inequality, or triangle inequality and completing the square:
t d(y,z)^2/2+d(X,y)^2/2 ≥ t d(X,z)^2/[2(1+t)];
equality on segment at fraction t/(1+t) from X toward z, unique there. Thus minimize t C(Z)+t d(X,z)^2/[2(1+t)] over lifts, a positive rescaling of the earlier attained problem with cost coefficient (1+t). This proves attainment of Y conditional on that selector for varying coefficient, without completeness. Strict variance gives uniqueness. Cheap isometries fixing X and preserving D therefore fix Y; membership in sector requires precisely the relevant fixed-locus symmetries.

Zero-cost translation property: if D(g)=0, nonnegative cost and attainment provide lift with cost 0 reducing to g. Convex homogeneous cost is subadditive; add the zero-cost lift to minimizing lift and use cone translation contraction to obtain D(x+zg)≤D(x) for z≥0. For each test J(x)=-<Ux,G>, Lemma 4.103 provides U,V with VU identity on sector and both nonexpanding; U preserves sector distances. Offsets and graph probe G zero-cost. The competitor W=V(UY+zG) has D(W)≤D(Y); minimality gives d(X,W)≥d(X,Y). Since V contracts and VUX=X, d(UX,UY+zG)≥d(X,Y)=d(UX,UY). Norm expansion in the common apartment of UY and G, and superadditive pairing <UX,UY+zG>≥<UX,UY>+z<UX,G>, give
0≤d²(UX,UY+zG)-d²(UX,UY)≤2z(<UY,G>-<UX,G>)+z²||G||².
Arbitrarily small z forces test decrease. IMPORTANT: W need not lie in sector; its admissibility uses minimization over entire pool. The comparison of UY and UX uses Y IN sector. If tests are nonnegative weighted sum and X minimizes mean half-squared distance plus those tests, then E d(X,A)^2≤E d(Y,A)^2. Strong variance for F_t at Y tested on A:
tD(Y)+d(X,Y)^2/2+E d(Y,A)^2/2 ≤t E D(A)+E d(X,A)^2/2.
Consequently D(Y)≤E D(A). Testing F_t with X gives d(X,Y)^2≤2tD(X). Since sqrt(2D) is 1-Lipschitz, for 0<t<1,
(1-sqrt(t))² D(X)≤D(Y)≤E D(A).
This gives D(X)≤E D(A) by arbitrarily small positive t, without taking a completion or assuming a limit point. If X objective only within e of optimum and tests increase by at most k in total, then E d(Y,A)^2/2≥ E d(X,A)^2/2-e-k; same proof gives (1-sqrt(t))²D(X)≤E D(A)+(e+k)/t. This is the finite quantitative collar: for errors negligible through P, choose t positive at P with inverse moderate; no uncontrolled limit exchange. Transformed objective requires independently checking same symmetries, probes and minimizer condition; arbitrary transformations are not covered.

Historical source check: Karl-Theodor Sturm, *Probability measures on metric spaces of nonpositive curvature* (2003), Contemporary Mathematics 338, Prop.4.3–4.4 (PDF lines 959–1027) and Thm.6.2 (1794–1800), https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf . Verified from public text: global NPC, q in P1, unique barycenter for centered square functional, variance, l.s.c. convex Jensen whenever integral defined. This is an ordinary barycenter theorem, not proof of Jensen for a minimizer with arbitrary extra tests; the zero-cost probe argument above is essential. Counterexample to omitting it: real line C(z)=max(-z,0), D its unit envelope, sole input 0, objective x²/2+2x. Minimizer x=-2 has D(-2)=3/2>0=D(0). The probe G=-2 has D>0, so this is not a counterexample to manuscript under its hypotheses. It demonstrates why classical Jensen alone is insufficient.

## E. Exact finite control
Python 3 Fraction only, no arithmetic-geometry or cryptographic target. C=max(-x,0); its unit proximal minimizer P follows from piecewise quadratic minimization; Y piecewise formula follows by minimizing tD(y)+(x-y)^2/2. Inputs and nonnegative probe g in scalar sector; objective mean squared distance/2 minus gx minimized at mean+g. Independent exact checks of weighted-distance elimination, variance and sector inequalities; negative probe counterexample above.
```python
from fractions import Fraction as Q
from itertools import product
def C(x): return max(-x,0)
def P(x): return min(x+1,0) if x<0 else x
def D(x): return C(P(x))+(x-P(x))**2/2
def Y(x,t):
    return x if x>=0 else (x+t if x<-(1+t) else x/(1+t))
grid=[Q(i,2) for i in range(-12,13)]
ts=[Q(1,4),Q(1,2),Q(1),Q(2),Q(4)]
n=m=0
for x,t in product(grid,ts):
    y=Y(x,t)
    assert (x-y)**2<=2*t*D(x)
    z=P(y)
    assert y==(x+t*z)/(1+t)
    opt=t*D(y)+(x-y)**2/2
    assert opt==t*C(z)+t*(x-z)**2/(2*(1+t))
    for a in grid:
        assert t*D(a)+(x-a)**2/2>=opt+(a-y)**2/2
        assert t*C(a)+t*(x-a)**2/(2*(1+t))>=opt
        n+=1
for a,b,g,t in product(grid,grid,[Q(0),Q(1,2),Q(2)],ts):
    x=(a+b)/2+g
    y=Y(x,t)
    assert -g*y<=-g*x
    E=lambda v: ((v-a)**2+(v-b)**2)/2
    assert E(y)>=E(x)
    assert D(y)+(x-y)**2/(2*t)+((y-a)**2+(y-b)**2)/(4*t)<= (D(a)+D(b))/2+E(x)/(2*t)
    assert D(x)<=(D(a)+D(b))/2
    m+=1
# failure if the probe is not zero-cost: one input 0, negative probe -2
assert D(Q(-2))==Q(3,2)>D(Q(0))==0
print("two-stage/variance comparisons",n,"sector laws",m,"necessity counterexample",D(Q(-2)))
```
Executed output:
```
two-stage/variance comparisons 3125 sector laws 9375 necessity counterexample 3/2
```
Zero numerical rounding error, no failures, no Lean run.

## F. Status
This completes a conditional reconstruction of the remaining quantitative specialization passage and 5.14(4)–(6), with an alternative sum-pole bound and explicit finite-error Jensen/return estimates. Not a verification of the pool model, legality of simultaneous PP selectors, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH, or BSD. No decisive global counterexample. Next: Proposition 5.16, §5.3.5 pp.329–332, binary-gap rounding, doubled-carrier symmetrization (odd prime assumption), polynomial evaluation/approximate maximization; then Theorem 5.18. No external publication, no additional spend, no other repo writes.
