# Audit 220 — matched digit rectangles, subdegree comparison, and Huber stability
Date: 2026-12-31. Continuation of audit 219; research charter applies. Candidate source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, printed/PDF pp.490–496, §7.6.8, Def.7.50, Prop.7.51, (7.13); cross-references Prop.6.17, Prop.7.7 and Thm.7.12. Local uploaded PDF SHA-256 recomputed: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is a candidate-proof audit, not a historical baseline revision.

## A. Matching mass (pp.490–491): proved conditional on the digit length formula
Write L=log P, beta>0 for the digit width, and nu_i=e w_i integral (1/s)d log s. Scaling s and w by P^(-2) leaves nu exactly invariant. On an arc j of log length Delta_j with endpoints a_ij,b_ij, let the common depth h_j be within relative deficit eta of the smaller legal upper bound (e w_i L-beta)/b_ij. Because w and s scale together, e w_i L/b_ij is the same on both sides. Set kappa=beta/(e min_i w_i L)<1 and maximum log mesh delta. Then for every point s on its arc,
(1-eta)(1-kappa)exp(-delta) e w_i L/s <= h_j <= e w_i L/s.
Multiplying by beta d log s/L and summing gives
(1-eta)(1-kappa)exp(-delta) <= m_i/(beta nu_i) <= 1.
Here m_i=sum beta h_j Delta_j/L. Zero-length arcs omitted; assume positive nu, finitely many fixed bands, and strict legal margin. Rounding k and depth must be absorbed into eta and kappa at fixed e before taking auxiliary limits. This establishes the mass limit, not the rectangle's realization as a quotient. Tag vanishing, compatibility of translated masks, and identity of the two Y images (Prop.6.17) remain prerequisites.

## B. Simultaneous inequality and projection fractions (pp.492–494): reconstructed conditional chain
Let lengths be additive, and suppose the candidate exact category has the degree monotonicity for integral underlying isomorphisms, section evaluation, twist gain and node modification rules it invokes. For local images A_i,B_i, modular length gives |A_i+B_i|-|B_i|=|A_i|-|A_i intersection B_i|=leak_i. Twist gain equals |B_i| and node agreement costs at most |A_i+B_i|. Width increase cannot reduce global subdegree. Consequently the modified subobject normalized degree is at least deg G0/T - sum leak_i. Evaluation modulo K is integral and an underlying isomorphism; since both whole normalized degrees vanish, quotient degrees are negatives of subdegrees. Therefore -deg K/T <= -deg G0/T+sum leak_i, precisely (7.13). If whole-degree difference is bounded by eta0 and the subdegree lower bound has error eta1, add eta0+eta1 to the right. This does not prove the underlying category rules. In particular the width twist must leave the strictified masks unchanged and its normalized gain must equal reduced length; invoking Prop.7.7 alone does not independently establish [34]'s separation/legal-family machinery.

For the radix filtration suppose the negative-degree rebate bounds the deficit between the grade reduction and the image from the suffix, and digit intertwining kills later components on projection. Then the suffix image is contained in the mask and grade leakage is bounded by the deficit. In an ordinary finite-dimensional exact model, for nested grades M<=U, any linear projection pi and mask B, the increment of dim((pi U+B)/B) over dim((pi M+B)/B) is <= dim(U/M). The same length estimate holds for additive lengths if the induced quotient is a quotient of U/M. The manuscript's depth-amplified error requires the corresponding bound at each depth: replace masked by unmasked grades at cost <= h_eff times lost length, with total lost length bounded by the sum of slot lengths. Both this cost/T and the rounding correction T_beta/T-1 must vanish at the indicated precision; the latter follows if W+beta=o(T) since T_beta is T+W rounded up. For the average normalized grade cost the exact conversion is sum cost/T=(T_beta/T)(average cost/beta); bounded/moderate cost at the correct residue scale is needed. Category transition and rebate assumptions remain conditional.

Set z=|G0|/T (nonnegative fraction). For depth h, interval [a,b] of log length Delta, capacity R=beta h Delta/L and mean projected length A. Assuming the subtower superadditivity and legality of enlarged depths Nh, the auxiliary zero-mask slot of thickness t=(Nhb+beta+1)/L gives from (7.13) and nonnegative other costs
 -deg G0/T + z t Delta/a >= N A/beta,
so
 A <= z R b/a + (beta/N)[-deg G0/T + z(beta+1)Delta/(a L)].
Any rounding excess adds beta z Delta*excess/(Na). At fixed rectangle and G0 the last term vanishes only if legal N are cofinal relative to the numerator in the residue order. Merely letting standard integers increase would not remove an unbounded residue quantity. The source asserts availability of f-moderate N, enlarged auxiliary slots, remote primes and uniform node errors; this remains a dependency, not an independent theorem here. Subdivide into log mesh delta and use subadditivity to obtain A<=z R exp(delta); hence A<=z R in the refinement limit.

If whole-shell average joint image has length z times whole capacity (digit identification; kernel T_beta-T negligible), complete the partition and compare joint length with sum of isolated image lengths. Every isolated upper bound is attained, and sum minus joint has average zero. More generally if the total upper-bound excess is <=epsilon and whole joint length deficit <=eta then sum of marginal deficits relative to their upper bounds and product defect are nonnegative with sum <=epsilon+eta. For common-depth product images, a componentwise quotient to unequal depths sends the product defect to a quotient of itself, so cannot increase it. Taking differences of prefixes yields the bin fractions if transitions preserve those prefix lengths. Equal marginal fractions alone do not imply joint splitting: diagonal in F_2 x F_2 projects onto both factors but has codimension one. The whole-shell equality is essential, and the manuscript's conclusion is an averaged defect, not an exact pointwise splitting at working precision.

## C. From cuts to flags and averaging (pp.494–495)
Conditional on the legal simultaneous filtration, normalized masked-grade costs and transfer to the global objective, layer integration of positive-part leakage gives the corresponding directed score hinge. If projection preserves marginal cut fractions and joint intersections can only grow after compatible maps, the squared distance contracts (use the two-flag intersection formula). The baseline identification uses the literal inclusions and matching lengths. For nested cuts with score range width B and integrated missing-length fraction eta, squared distance is <=B eta, since |score difference|<=B and its integrated absolute difference is eta. Thus errors must be negligible at the working tangent scale, not just small at a coarser scale.

Only individual mask leakages occur in the simultaneous inequality. Choosing all plus masks with probability p, all minus masks with p, and none with 1-2p gives exactly the individual inclusion probability p (require 0<p<=1/2). For D>0, H_D(x)=(x^2-(|x|-D)_+^2)/2, exact integration gives
 g_D(x)= (1/(2D)) integral_{-D}^D (x-t)_+ dt
       = D/4 + x/2 + H_D(x)/(2D).
Proof: integral is 0 for x<=-D, (x+D)^2/2 for -D<=x<=D, and 2Dx for x>=D. Lipschitz constant <=1 permits discrete quadrature with error at most maximum cell width. Uniform boundedness of the scaled hinge expectations is needed for replacing m_i/beta by nu_i: for each fixed slot with relative mass error epsilon_i, normalized objective error <=pe sum nu_i epsilon_i sup|g_i|. Since sum nu_i=O(e) and sup|g_i| bounded, this is o(e^2).

The competitor need only improve on Y for the perturbed objective. The penalty is nonnegative and O(e^2) at Y. If P is lambda-strongly convex in the manuscript's convention and Y is a minimizer up to eta, midpoint comparison yields lambda rho^2/4 <= P(Z)-P(Y)+2eta in the convention giving the displayed coefficient (the manuscript's exact midpoint coefficient is lambda/4 after rearrangement). Hence rho/e=O(1) provided eta=o(e^2) in iterated limits and lambda fixed positive. Both target laws are quadratic for H_D at Y by literal proximity, and matched first/second moments give g_cmp(Y)-g_bin(Y)=o(1). Linear changes agree by preserved means. Subtract center values; using H_eD(ex)=e^2 H_D(x) and alpha=p/(2eD), obtain the change in the perturbed global objective bounded below by pe sum_pairs nu (Delta q_+^bin+Delta q_-^bin)-o(e^2), q_i=E H_D/(2D). This step assumes the preceding simultaneous objective inequality and normalization, not merely the elementary offset identity.

## D. Quantitative paired stability lemma (pp.495–496): independent derivation
Use two-flag laws with directed hinge monotonicity under literal shifted-cut order, score translation invariance, and distances given by the mean squared difference; no common apartment for three flags assumed. Assume Y<=T+D and T<=Y+D literally (scaled scores). For v>=0 the positive-tail hinge E(Z-T-D-v)_+ <= E(Z-Y-v)_+ by order; the opposite tail follows from T<=Y+D. Integrating both against 2 dv gives E(|Z-T|-D)_+^2 <= d(Z,Y)^2, since 2 integral_0^infty (r-v)_+ dv=(r_+)^2. Tail at Y vanishes. Therefore
 Delta q_i >= u_i/4 [d(Z,T_i)^2-d(Y,T_i)^2-d(Z,Y)^2], u_i=1/D_i.
This proof works in a finite flag space by rank-intersection order, and passes to an aggregate if the stipulated length laws exist.

For shifts c_i on each bin, write R_i=T_i+c_i. The difference of squares changes by -2 c_i(EZ-EY), exactly. In aggregate let b_i=|mean(c_i)| and assume competitor mean increment is the same on every bin after block averaging; by Cauchy it has absolute value <=d_i(Z,Y). Thus shift substitution loses at most u_i b_i d_i(Z,Y)/2. More generally, if bin mean increments differ from a common value m by an L2 error sigma_i and shift RMS <=C_i, the loss is <=u_i (|m| b_i+C_i sigma_i)/2. Without preservation of bin means a zero-mean shift is insufficient: equal-weight bins with c=(1,-1) and mean increments=(1,-1) have mean product 1.

On the matched weighted product of bins take U=u_++u_-, t=u_+/U, and A the geodesic interpolant of R_+,R_-. Let
 E_Y=t d(Y,R_+)^2+(1-t)d(Y,R_-)^2-t(1-t)d(R_+,R_-)^2-d(Y,A)^2 >=0
be the CAT(0) defect (d here is the common aggregate metric). Applying the CAT(0) inequality at Z and subtracting the expression at Y gives weighted difference >=d(Z,A)^2-d(Y,A)^2-E_Y. Triangle inequality gives d(Z,A)^2-d(Y,A)^2-d(Z,Y)^2 >= -2 d(Z,Y)d(Y,A) (if d(Z,Y)>=d(Y,A) use reverse triangle, otherwise also use reverse triangle). Combining the two tail bounds and shifts yields
 Delta q_+ + Delta q_- >= -U d(Z,Y)d(Y,A)/2 - U E_Y/4 - sum_i u_i b_i d(Z,Y)/2.
Additional mean heterogeneity costs as above. This is a finite-error version of Prop.7.51's last step. It relies on the *same* matched competitor and Y metric on both sides; equality at Y cannot be inferred just from CAT(0). For example in a metric tripod with three unit branches, R_+,R_-,Y the three endpoints, Z=A the junction, t=1/2, E_Y=2. Thus the weighted distance difference bound without defect fails (weighted squared difference -3, versus d(Z,A)^2-d(Y,A)^2=-1). This is a counterexample to removing the metric-defect hypothesis, not to BSD or to the full proposition.

Under the stated hypotheses E_Y=o(1), b_i=o(1), d_bin(Y,A)<=xi/U+o(1), d_bin(Z,Y)<=rho(Z,Y)/e=O(1), we get Delta q_++Delta q_->=-xi*rho(Z,Y)/(2e)-o(1). Multiply by pe nu and sum fixed finitely many pairs with sum nu=O(e): additional shortfall <=sum p nu xi rho(Z,Y)/2+o(e^2). In particular xi=0 establishes the final conditional global-optimality estimate, not unconditional global optimality and not BSD.

## E. Dependencies and historical boundary
- K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Mathematics 338 (2003), 357–390, Def.2.1 and (2.1) (squared geodesic inequality), Lemma 3.9 (weighted metric products). Author paper mirrored at https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf ; checked that the CAT(0) squared inequality and finite weighted product use match D. The weighted product inequality also follows directly by summing the component inequalities; no barycenter theorem is needed.
- P. J. Huber, *Robust Estimation of a Location Parameter*, Ann. Math. Statist. 35 (1964), 73–101, https://doi.org/10.1214/aoms/1177703732 . Publisher bibliographic record checked; scalar identity here proved directly, not reliant on extracting the article.
- Candidate [34], OpenAI, *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, December 19, 2026 edition, https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026 ; author README supplies the general finiteness claim and errata, not independent certification. PDF listing located; full separation, length/degree transfer and legal cofinal family chain needed here remains unverified. Do not treat this post-cutoff claim as historical knowledge. Historical baseline through December 18 unchanged.

## F. Exact reproducibility
Run the following Python 3 standard-library script. F2^2 is an abstract finite vector space, not a cryptographic target. It enumerates all 12 three-score flags, admissible literal-proximity triples, checks the two-tail estimate, nonlinear increment and three shift identities; exact rational scalar pairs check the final no-defect bound. The offset integral is computed independently by exact piecewise trapezoids. Counts are cases, not individual assertions. No floating-point error and no Lean formalization.

```python
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache

# F_2^2 subspaces as sets of bit-coded vectors.
V=frozenset(range(4)); O=frozenset([0])
spaces=[O]+[frozenset([0,i]) for i in range(1,4)]+[V]
dim=lambda s: len(s).bit_length()-1
flags=[(V,a,b,O) for a in spaces for b in spaces if b<=a]
@lru_cache(None)
def law(f,g):
    return tuple((i-1,j-1,Q(dim(f[i]&g[j])-dim(f[i+1]&g[j])-dim(f[i]&g[j+1])+dim(f[i+1]&g[j+1]),2))
                 for i,j in product(range(3),repeat=2))
def mean(f,g,fn):
    return sum(m*fn(i-j) for i,j,m in law(f,g))
def H(x,D): return (x*x-max(abs(x)-D,0)**2)/2
def hq(f,g,D): return mean(f,g,lambda x:H(Q(x),D))/(2*D)
def d2(f,g): return mean(f,g,lambda x:x*x)
n=0
for z,y,t,D in product(flags,flags,flags,(1,2)):
    if any(m and abs(i-j)>D for i,j,m in law(y,t)): continue
    assert mean(z,t,lambda x:max(abs(x)-D,0)**2)<=d2(z,y)
    assert hq(z,t,D)-hq(y,t,D)>=(d2(z,t)-d2(y,t)-d2(z,y))/(4*Q(D))
    for c in (Q(-1,2),0,Q(1,2)):
        assert mean(z,t,lambda x:(x-c)**2)-mean(y,t,lambda x:(x-c)**2)-d2(z,t)+d2(y,t)==-2*c*mean(z,y,lambda x:x)
    n+=1
print('F2^2 flags:',len(flags),'admissible triple/radius cases:',n)
n=0
for z,y,a,b,D,E in product(range(-2,3),range(-2,3),range(-2,3),range(-2,3),(1,2,3),(1,2,3)):
    if abs(y-a)>D or abs(y-b)>E: continue
    u,v=Q(1,D),Q(1,E); U=u+v; A=(u*a+v*b)/U
    diff=u*(H(Q(z-a),D)-H(Q(y-a),D))/2+v*(H(Q(z-b),E)-H(Q(y-b),E))/2
    assert diff>=-U*abs(z-y)*abs(y-A)/2
    n+=1
print('scalar paired stability cases:',n)
n=0
for D,x in product((Q(1,2),Q(1),Q(2)),(Q(i,4) for i in range(-16,17))):
    cuts=sorted({-D,D,max(-D,min(D,x))})
    integral=sum((b-a)*(max(x-a,0)+max(x-b,0))/2 for a,b in zip(cuts,cuts[1:]))
    assert integral/(2*D)==D/4+x/2+H(x,D)/(2*D)
    n+=1
print('offset integration cases:',n)
```

Observed output:
```
F2^2 flags: 12 admissible triple/radius cases: 2640
scalar paired stability cases: 3095
offset integration cases: 99
```
Total 5,834 cases, all assertions passed.

## Disposition and next obligation
Proved mass error and elementary finite-error paired metric stability under explicit input hypotheses; reconstructed (7.13), rectangle fraction and averaging conditionally. No decisive contradiction to §7.6.8 found. In particular legal enlarged-depth cofinality, grade rebates, exact section-category realization and fine-scale transfer are not independently proved, nor is general BSD. Next §7.7 pp.496 onward: local contributions of translated flags, crossing length (7.15), short reduction bar supplying the missing epsilon factor, and gain/crossing transport from actual to ideal outputs; keep exact cap, order of limits and error powers. Continue to track all upstream modular seed, AR/AH/SA, ERH, and [34] obligations separately. No cryptographic implications beyond defensive high-level scope.
