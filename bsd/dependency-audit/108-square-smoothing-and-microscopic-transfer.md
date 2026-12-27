# 108 — Quantitative square smoothing and microscopic transfer

2026-12-26 Central. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log 7807c343de74ba561d9f52c109d93466d884409b and audit 107 (25684c0727c71b31f06ea0b927844f3042e5c709) at HEAD dae823ed68b4b742a6c7b5fc1f6d25e67a9bd751. Prior audit search for microscopic/smoothing and Aheight found no reconstruction of this specific square argument. Rechecked uploaded BSD PDF SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 and PDF pp.11–12 citation route [66,67].

Candidate [AH] *Adelic comparison for tensors and Hodge filtrations*, Dec 11 2026, openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex, blob c9f3e651efefe398c041b98ee0825b394d040f81. URL https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex . Lines 751–834 minimal modular plane (Aplane), 846–858 height lemma (Aheight), 971–986 square estimates (Asquare), 995–1064 microscopic transfer, 1066–1102 smoothing, 1104–1172 scaffold and Jensen. The source is a pre-Dec-19 candidate manuscript, not established baseline. Read A5–A6 (1174–1501) to identify subsequent compression and trace obligations; not certified here.

Historical source checked: Karl-Theodor Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Mathematics 338 (2003), pp. 15 and 24–25 of author text, Prop. 4.4 (variance inequality), Thms 6.2 (Jensen) and 6.3 (L1 barycenter contraction), https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf . It applies to complete global NPC (CAT(0)) spaces, measures of finite first moment, lower semicontinuous convex real functions with defined integral. We only use finite-image bounded measures, hence second moments finite. Product CAT(0) spaces with squared product metric apply to simultaneous tuples. These classical metric results do not construct modular spectral spaces. No historical-baseline change.

## 1. Direct uniform macroscopic barycenter estimate (new, removes a metric ultralimit step)

Let U be an open Euclidean region, a:U->X a finite-image measurable anchor map into a complete CAT(0) space X, satisfying for all u,v in U
 |d(a(u),a(v)) - |u-v|| <= e
for e>=0. In the manuscript nearest-anchor mesh error delta_a and pairwise additive distance error epsilon give e=2delta_a+epsilon. Let k be an even radial probability kernel supported in a ball of radius rho, e.g. the source smooth nonnegative radial nonincreasing kernel. Only use centers x whose closed kernel balls are inside U. Write b_x for barycenter of a(x+z) when z is sampled with density k. 

For every q in X, CAT(0) midpoint inequality on the pair a(x+z),a(x-z) implies
 (d(q,a(x+z))^2+d(q,a(x-z))^2)/2 >= d(a(x+z),a(x-z))^2/4.
Integrate with symmetric kernel. In particular the energy of b_x is >= integral (|z|-e/2)_+^2 k(z)dz. Energy of a(x) is <= integral (|z|+e)^2 k(z)dz. Sturm variance inequality subtracts the energies to bound d(b_x,a(x))^2. Pointwise for r>=0,
 (r+e)^2-(r-e/2)_+^2 <= 3re+e^2.
For r>=e/2 expand; for r<e/2 use r^2<=re. Hence
 **d(b_x,a(x)) <= sqrt(3rho e+e^2)**.
No ultralimit, varying-center subsequence or separate finite-atom approximation is necessary for this bound. It is uniform over centers and target spaces.

For a finite-image measurable f:U->X with I=integral_U d(f(u),a(u))du, let g_x be barycenter of f(x+z). At each center, couple the same z and apply L1 contraction. Then d(g_x,b_x)<=||k||_infty I. Therefore
 sup_x d(g_x,a(x)) <= sqrt(3rho e+e^2)+||k||_infty I.
For fixed rho and kernel, e,I->0 gives the needed macroscopic proximity in AH 1077–1093. Under the manuscript's tensor movement bound, uniform closeness of all points changes any fixed-format spectral value by at most sum_i log(dim leg_i) times this bound; dyadic fixed-point convergence still needed to identify H. This result proves a metric step, not existence of H.

## 2. Explicit reflection coupling and Lipschitz bound (reconstructed)

Assume now k radial nonincreasing and globally Lipschitz with constant M_k (extend by zero); U has finite area. For centers x,x+h with h!=0, couple the common density min(k(u-x),k(u-x-h)) on the diagonal. The positive residual of the first law lies strictly on the side of the perpendicular bisector closer to x (ties have zero difference). Reflection R in the bisector interchanges the densities, maps this residual exactly to the other, and R(u)-u is a nonnegative multiple of h. Therefore total expected Euclidean displacement length is |h|: the mean vector of the reflected coupling is the difference of the two centers by the marginal distributions, and all displacements parallel h have the same sign. Evenness and bounded support ensure means exist.

Let beta be residual mass, exactly half the L1 difference of densities and <= (M_k/2)|U||h|, as all involved supports lie in U. On the common coupling diagonal the f-distance is zero. On the residual use
 d(f(u),f(v)) <= |u-v|+e+d(f(u),a(u))+d(f(v),a(v)).
The two residual marginals are positive and negative parts of the density difference, disjoint and sum to its absolute value, pointwise <= M_k|h|. Thus by the barycenter contraction
 **d(g_x,g_(x+h)) <= |h|[1+M_k I+(e M_k |U|)/2]**.
This supplies the source's 1+o(1) Lipschitz constant with all constants specified at fixed kernel. Shrinking the radius changes M_k and ||k||_infty, so a simultaneous radius->0 without rate control is not justified. The manuscript's order (fixed sufficiently small radius first, then mesh errors and I->0) is valid for this step.

## 3. Quantitative microscopic transfer (new error accounting)

Assume g=g_J is L-Lipschitz, L>=1, with Euclidean distance error uniformly <=eps_J on the relevant compact sets; eps_J->0, L->1. On a fixed square Q_s centered b with side s and circumradius r=s/sqrt(2), let w!=0, u=|w|, delta>0 and t=1/(J delta)<=1. Assume all points used lie in the domain. Set y=g(b+delta w), f(x)=d(g(x),y), f_0(x)=|x-b-delta w|, D(x)=J(f(x)-f(x+w/J)), F(x)=f(x)/delta. Then |D|<=Lu and |f-f_0|<=eps_J.

Average D over Q_s. Translating the integral cancels on the overlap; the symmetric difference of a square and its translate h=w/J has area <=2s(|h_1|+|h_2|), even if that bound exceeds twice the area. Thus the mean discrepancy when replacing f by f_0 is <=2eps_J(|w_1|+|w_2|)/s. If r+u/J<=delta u/2, the derivative of -f_0 along w at points in the translated strip or interior is at least u-2(r+u/J)^2/(delta^2 u): write the vector to b+delta w in components parallel/perpendicular to w, use cos(angle)>=1- (1/2)(perpendicular/positive parallel)^2 and parallel>=delta u/2. Integrate the derivative along every step. Hence the nonnegative mean deficit is bounded by
 E_Q(Lu-D) <= B_J := (L-1)u + 2(r+u/J)^2/(delta^2 u) + 2eps_J(|w_1|+|w_2|)/s.
This makes explicit why no eps_J*J rate is needed. Triangle inequality gives D<=Jd(g(x),g(x+w/J))<=Lu. Taking positive/negative deviations from u shows mean absolute deviation <=B_J+(L-1)u.

Let z be fraction t along the geodesic from g(x) to y. CAT(0) inequality gives the exact upper bound after multiplying by J^2,
 J^2 d(g(x+w/J),z)^2 <= (1-t)(L^2u^2-D^2)+(F-D)^2.
Indeed expand d(g(x+w/J),y)=f(x)-D/J; cancellation of the f^2 terms yields this expression. Also |F-Lu|<=q_J:=(r+eps_J)/delta+(L-1)u. Since 0<=Lu-D<=2Lu,
 E_Q J^2 d(g(x+w/J),z)^2 <= 6Lu B_J + 2q_J^2.
The first term is bounded using (L^2u^2-D^2)<=(2Lu)(Lu-D); the second by (F-D)^2<=2q_J^2+2(Lu-D)^2. For w=0 (with y=g(b)), scaled distance is at most Lr/delta. These estimates quantitatively justify AH 1027–1048.

For finitely many offsets w_i use the same t and starting point. Joint convexity of p along the simultaneous geodesic and zero value at the coincident placement give Jp(z_i)<=p(y_i)/delta. Movement Lipschitz bound for a tensor with leg dimensions q_i gives error from replacing z_i by g(x+w_i/J) at most sum_i log(q_i)*sqrt(6L|w_i| B_{i,J}+2q_{i,J}²) on average (use Lr/delta for zero offset; the q_{i,J} symbol here is the preceding metric error, not the leg dimension). Macroscopic convergence of p at fixed y_i to H there yields p(y_i)/delta->H(T;w_i) by homogeneity and translation invariance. First fix small s and delta (all target points in region), send J->infinity, then shrink s; finite subdivision of a compact subsquare into small fixed boxes gives arbitrarily small integrated positive excess. Pairwise distances use shifts of the base x by w_i/J (allow a slightly larger compact square). Values remain uniformly bounded on each fixed-format test by movement from coincident placement and Lipschitz bound. This is a proof of the first two microscopic assertions **under the stated geometric/spectral hypotheses**.

The third assertion in AH requires the modular minimality from Aplane: if a fixed test has deficit on sets of positive measure, take sequence of points from those sets satisfying the pairwise-distance and positive-excess bounds on increasing finite lists by Markov/diagonal selection. Over countable number field and rational offsets, a diagonal limit obeys all closed modular conditions, is Euclidean and dominated by H, and has a strict deficit. Movement extends to real offsets. The contradiction therefore uses the source's modular-closedness, coherence, completion and minimality premises, not metric convergence alone. No independent verification of these foundational premises in this run.

## 4. Grid scaffold closeness without metric ultralimits (new)

Let a be the anchor map with distortion e<=1 as in §1 on the full unit square. For each row/column take endpoints at corresponding anchors, and geodesic gamma(t), t in [0,1], between them. By CAT(0) convexity and distance distortion,
 d(gamma(t),a(point at t))² <= (1-t)(t+e)²+t(1-t+e)²-t(1-t)(1-e)² <= (3/2)e+e².
Write kappa=sqrt(3e/2+e²). Now a grid hidden point q at nominal (x,y) has distances d_r,d_c from its row/column geodesics. Let nearest points be row position t and column position s. Comparing to the respective anchors, their Euclidean separation is <= d_r+d_c+2kappa+e, in particular |t-x| is no larger. Then
 d(q,a(x,y)) <= 2d_r+d_c+3kappa+2e.
(The analogous bound exchanges r and c.) This uses finite geometry, not an ultralimit intersection.

To bound d_r from line scaffold excess, for any point q let A=d(endpoint_1,q), B=d(q,endpoint_2), s=A+B, D=d(endpoint_1,endpoint_2). If s>0, evaluate the CAT(0) bound at parameter A/s:
 dist(q,[endpoint_1,endpoint_2])² <= AB(1-D²/s²) <= (s²-D²)/4.
If s=0 both sides zero. For a scaffold line partition into pieces sharing endpoints, let E_line=sum piece diameters-D>=0. A path through q costs at most the sum of piece diameters plus the diameter of the piece containing q (because that piece is traversed in two parts). Thus s-D<=E_line+diam_piece:=E_q. It follows that
 d_r <= sqrt(D E_q/2)+E_q/2.
Same column estimate. Since each piece contains O(sqrt J) grid points, the mean over grid points of the piece diameter is <=O(1/sqrt J) times the mean over lines of the total piece diameters. For line endpoints at approximate unit distance and mean line excess->0 these mean sums stay bounded. Jensen for square root gives mean d_r,d_c->0. The preceding anchor estimate then gives mean I->0 for the lower-left step map, exactly the smoothing input of §1. This quantitative route replaces the ultralimit and convergence-in-measure/uniform-integrability substep in AH 1144–1157. It assumes the scaffold has the stipulated small excess, which comes from width>=diameter, nonnegative tile values and the source's overall lower-bound counterexample hypothesis; it does not prove the whole square lemma without those hypotheses.

For the closing Jensen step, apply classical Jensen on the product CAT(0) to a common random shift of every leg, using joint convexity and continuity of the spectral functional. For the lower-left step map with offsets integral in grid units, unsmoothed tile value is constant on each grid cell. Integration over a compact interior square of the convolved cell indicator is <=cell area 1/J² (probability kernel, Tonelli nonnegative). Thus multiplying by J gives |Q|H(T)+o(1)<=J^-1 sum of unsmoothed tile values, conditional on the modular microscopic equality and nonnegative values. At fixed T choose |Q| close enough to 1 to make the missing H(T) below any fixed positive threshold, by first selecting the support radius. No new claim about constructing the common modular square.

## 5. Exact finite checks (standard Python 3)

The reflection test is a discrete radial-kernel analogue for shifts whose reflections preserve the integer lattice (axes and one diagonal). The anchor test is in a real line with finite symmetric weights and bounded rational perturbations; the interpolation identity is Euclidean one-dimensional. These are checks of algebraic substeps, not computational validation of CAT(0) existence or of BSD.

```python
from fractions import Fraction as Q
from itertools import product

# Exact reflection coupling of translated radial finite kernels on Z^2.
couplings=0
for R in range(1,7):
    weights={(x,y):R*R-x*x-y*y for x,y in product(range(-R,R+1),repeat=2)
             if x*x+y*y<R*R}
    total=sum(weights.values())
    for h in [(k,0) for k in range(-5,6) if k]+[(k,k) for k in range(-5,6) if k]:
        dx,dy=h
        shifted={(x+dx,y+dy):w for (x,y),w in weights.items()}
        U=weights.keys()|shifted.keys()
        a={z:max(0,weights.get(z,0)-shifted.get(z,0)) for z in U}
        b={z:max(0,shifted.get(z,0)-weights.get(z,0)) for z in U}
        mx=my=Q(0);cost=Q(0)
        for (x,y),mass in a.items():
            if not mass: continue
            if dy==0: xp,yp=dx-x,y
            else: xp,yp=dx-y,dy-x
            assert b[xp,yp]==mass
            ux,uy=xp-x,yp-y
            c=Q(ux,dx)
            assert c>=0 and uy==c*dy
            mx+=Q(mass,total)*ux;my+=Q(mass,total)*uy
            cost+=Q(mass,total)*c
        assert (mx,my,cost)==(dx,dy,1)
        couplings+=1

# Finite symmetric measures in R, with perturbed anchor maps.
# Exhaustive errors in [-e/2,e/2]; pair distortion <= e.
macro=0
for r in range(1,6):
    for e in (Q(1,4),Q(1,2),Q(1),Q(2)):
        for offsets in product((-e/2,Q(0),e/2),repeat=5):
            z=[-r,-Q(r,2),0,Q(r,2),r]
            a=[x+u for x,u in zip(z,offsets)]
            for weights in [(1,2,3,2,1),(3,1,0,1,3),(0,0,1,0,0)]:
                b=sum(x*w for x,w in zip(a,weights))/sum(weights)
                assert (b-a[2])**2<=3*r*e+e*e
                macro+=1

# CAT(0) interpolation algebra in a Euclidean line, exact.
micro=0
for f,step in product(range(1,9),range(-6,7)):
    for J,delta in product(range(2,7),(Q(1),Q(2),Q(3,2))):
        t=1/(J*delta)
        u=abs(step)
        D=J*(f-abs(f-Q(step,J)))
        F=f/delta
        lhs=(step-J*t*f)**2
        rhs=(1-t)*(u*u-D*D)+(F-D)**2
        assert lhs==rhs and rhs>=0
        micro+=1
print(couplings,macro,micro)
```

Output: 120 14580 1560. All 16,260 exact cases passed, zero rounding. No cryptographic target, no Lean kernel run.

## Next obligation / status

Next: A5 boundary spectral separation and nonnegative chunk-weight monoid (lines 1174–1299), then A6 randomized algebraic-integer lifts and trace assembly (1302–1501); verify exact coefficient sizes, place weights, seed quantifiers and height-lemma constants. In parallel conceptually (not assuming proof), Aplane's modular-extension minimality remains an indispensable unresolved premise for microscopic lower bound. This checkpoint independently establishes quantitative metric lemmas and conditional implications, not AH Aheight as a whole. AR/SA/ERH and BSD remain independently unestablished; no decisive global gap proved.
