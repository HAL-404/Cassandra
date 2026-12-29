# Audit 175 — simultaneous prime pruning and bridge-length transfer

Date 2026-12-29 (America/Chicago). Pure mathematics. Base main 85de2319de33668824b748dda0f2926ce36e269e. Read RESEARCH_CHARTER.md, research-log/2026-12-29.md and audit 174 before advancing. No security target.

## Source separation

Newer proof claims: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed), printed pp.369–372 §§6.2.2.5–6, with pp.34–35 §3.3.1 scales, §3.3.1.5 tiling, pp.120–125 Definitions 4.8, 4.13 and Theorem 4.14(L,R,G6,G7), p.128 §4.4.1. [34] candidate newer Sha manuscript, openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Checked lines 13130–13263 (legal families, weak curve assumptions), 13664–13707 (separation with rebate, supermodularity and strictification), 13777–13785 (intersection discrepancy bound), 13880–14020 (lattice modifications). These are explicit candidate axioms/transfer rules, not established historical results about the particular generalized category.

Historical comparator: Leonard J. Schulman, Caltech CS150 notes (Fall 2018), §1.6.1 Lemma 12, https://users.cms.caltech.edu/~schulman/Courses/18cs150/lecs.pdf (Markov inequality). Ordinary module length additivity also checked against Stacks Project Lemma 10.52.3, tag 00IV, https://stacks.math.columbia.edu/tag/00IV (live reference, no claim about snapshot date). The finite length and weighted inequalities below are independently proved. Neither comparator establishes the candidate rebate. Historical baseline file unchanged.

## 1. Explicit grid and bridge estimates (conditional on layout)

Use ell infinite, lambda=exp(-ell^2), G=g_+=exp(ell^1.15), g=exp(ell^1.14). For any fixed C,epsilon>0, G^C lambda^epsilon tends to zero and is G-negligible: log(G^(C+r)lambda^epsilon)=(C+r)ell^1.15-epsilon ell^2 -> -infinity for every fixed r. This is the power gap used below, not a conclusion of just having infinitesimal lambda.

For grid data within fixed bounds G^{-C}..G^C, log endpoints span O_C(log G). A mesh of order G^-1 gives O_C(G log G) endpoint positions, hence at most O_C(G^2(log G)^2) pairs. Thickness grid up to G^C has O(G^(C+1)) positions, so the total grid is O_C(G^(C+3)(log G)^2). In particular one can choose a G-scale box that contains all g-moderate parameters (since G dominates every fixed g^C); mesh rounding for a fixed g-moderate slot loses O(g^C/G) fractions of width or band, g-negligible. Reject anchor intersections and out-of-range/degenerate grid slots; rounding inward avoids creating an anchor intersection. Digit rounding changes thickness by O(1/n), smaller than this mesh, using the cited hierarchy.

The remote log range has length ell^2.4-8ell^2. With log tile length L_l~lambda^.1 uniformly, there are O(ell^2.4 lambda^(-.1)) <= lambda^(-.2) tiles eventually. Each has ordinary length mu_l=w L_l~lambda^2.1. For a fixed number D of real form coordinates in a g-moderate bounded box of radius H (the rank is fixed), a mesh g^-1 has at most (2gH+3)^D occupied boxes; the scalar angle adds at most 2gW+2 (source p.370). All factors are g-moderate provided H,W are g-moderate. Including two independent form choices, at most two score indices (grid size Q(1.131)+2) and three j choices, the product per low tile remains G^C for some fixed C. This counts internal templates; it does not itself prove joint legality or uniform bound on the inverse of a parameter.

For a crossing P=p^j and low band (u,u exp(L_l)), high subband P times it. Set D_br=(t-w)log p/(P u exp(L_l)). Since the denominator P u exp(L_l) is a high endpoint bounded G^C, t is bounded below by G^-C, w~lambda^2=o(t), and log p >= 10ell^2 for all preliminary primes eventually, D_br>=G^-C' and D_br/t and its inverse are G-moderate (upper log p<ell^2.3; also high endpoint inverse G-moderate). Thus B_p=mu_l D_br>=lambda^3 for all crossings eventually, since 2.1<3. F-negligible depth rounding is relatively negligible at f and G by the scale gaps, conditional on the stated uniform rounding. For each p>=lambda^-10, log p/p<=10ell^2 lambda^10<=lambda^9 using monotonicity of log x/x for x>e.

## 2. First exclusion: normalized discrepancy order statistic

For a fixed legal template suppose b_p>0 (bridge lengths), x_p>=0 (normalized discrepancies), and for every allowed finite subset S the crossing estimate bounds sum_S b_p x_p <= B+eta sum_S b_p, with B G-moderate and eta G-negligible. Delete K=ceil(lambda^-4) largest x_p, or all if fewer, using internal deterministic ties. If survivors exist, sum over the deleted set >=K lambda^3 >=lambda^-1 in bridge length. Each surviving x_p is <= the weighted deleted mean, which is <= B lambda+eta, G-negligible. The theorem must apply to the selected subset independent of its rank-order definition; G6 gives internally finite crossings and G7 enlarges g to G. The selected count K is NOT G-moderate, so mere G-moderate length summation would not suffice: the underlying sum is made at F and read at coarser scale, with legal internal representatives. For fixed slots and j, the high subbands are unique per prime, satisfying the disjoint-per-prime restriction. The removed prime weight per template is <=ceil(lambda^-4)lambda^9 <= 2lambda^5. An unweighted average of discrepancies cannot replace the weighted hypothesis without a lower length bound; a single small bridge of length epsilon with discrepancy 1 has weighted cost epsilon.

The bound controls return cuts per G6. To transfer it to a moved cut additionally assume the common quotient gate is a compatible automorphism preserving discrepancy, i.e. the high/low operators really intertwine after specialization as required by Lemma 6.15 and §6.2.2.4. This is not implied by the order-statistic argument.

## 3. Second exclusion: exact rebate normalization

At the separated critical-width low bundle, if all bundle quotients have nonnegative degree, then each induced subbundle S has deg(S)<=deg(ambient) using additivity for bundle intervals. Write D=deg(ambient), H_i=-deg(cut_i). In [34] the supermodularity with rebate is the axiom
    sum_p weighted local excess <= deg(U meet V)+deg(U join V)-deg(U)-deg(V)
                               <= 2D+H_1+H_2.
Here the local excess is length of reduced-cuts intersection minus reduced global intersection, nonnegative by containment. For the low bridge B_p=mu_l D_br and normalized excess Delta_p, the unnormalized defect is B_p Delta_p, NOT Delta_p, so dividing the bound by mu_l gives
    sum_p D_br Delta_p <= (2D+H_1+H_2)/mu_l.
Weights of places over each rational prime sum to one, and each retained prime is counted once, as required by 4.14(L). Arbitrary repeated tests cannot be paid from this one degree budget.

Reconstruct the claimed scale conditional on (R) cut height and local width/pole formulas. Horizontal length nu_l=w(1-exp(-L_l))/u <=mu_l/u. Canonical degree <=nu_l(mu_l+O(w log(2/L_l))); full separation adds O(mu_l w(1+log rd)/u). Since mu_l~lambda^2.1, w~lambda^2 and log rd m-moderate, all these are O(mu_l lambda/u) times a g-moderate factor. Return cut heights from (R) have that same scaled upper bound. For a gate whose angle abs(k/(B sqrt(u)))<=W, §4.4.1 bounds numerator plus denominator cost by r_alg u W^2/eta_v (denominator cost zero in f-residue), O(u) times a g-moderate factor. Gate pole <=nu_l times cost is O(mu_l) times such a factor, dominated by mu_l lambda/u since u<=lambda^8. Width increase/lattice enlargement must not raise the relevant cut heights; this is a stated premise, and nonnegative quotient degree at critical width must be verified in the actual model. Consequently (2D+H_1+H_2)/mu_l <=lambda^.95/u, using g-moderateness and the gap with lambda^-.05.

For j=1, u D_br=(t-w) exp(-L_l) w_p, w_p=log p/p. Markov applied only to Delta_p>lambda^.1 gives
    sum_bad w_p <= exp(L_l)/(t-w) lambda^.85 <=lambda^.8
by G-moderateness of the prefactor and the power gap. All calculations made with legal representative slack; a strict threshold can be shifted by a negligible amount without changing the final exponent budget. This uses actual degree rebates, not a property of arbitrary quotient linear maps. Ordinary reduction counterexample: distinct primitive rational lines spanned by (1,0) and (1,p) meet in zero over Q, yet their reductions in F_p^2 coincide in a line. Controlling intersection excess really needs quantitative input.

Union bound across at most lambda^(-.2) low tiles and G^C templates per tile now yields
    total weight removed <= G^C lambda^(-.2)(2lambda^5+lambda^.8)
                         <= 3G^C lambda^.6 = o(1/ell).
This bound is smaller than the permitted slack of both packets (1/ell and ell^2.18). No independence of tests required. This proves conditional pruning across both packets, not the existence of their preliminary Sato–Tate subsets or actual legal diagrams.

## 4. Bridge comparison, explicit error propagation

For high lens thickness w+t/P before rounding, lens length L_h=t(w+t/P)log p(1-exp(-L_l))/(P u), bridge length B_p=D_br w L_l. Exact ratio:
    L_h/B_p = (1+t/(Pw))/(1-w/t) * (exp(L_l)-1)/L_l.
For a=t/(Pw), b=w/t, L=L_l with all <=1/4 and L>0, factor (exp(L)-1)/L = integral_0^1 exp(Lv)dv satisfies 1<=factor<=1+L (integrate exp(Lv)-1<=2Lv). Thus 0<=L_h/B_p-1<=2(a+b)+L. Also thicker/thinner lens length ratio is exactly 1+a. Since P>=lambda^-10, a<=G^C lambda^8, b<=G^C lambda^2, L~lambda^.1, all errors g-negligible. For fixed g-moderate high band of log length L_H, missing at most two boundary tiles loses ordinary log fraction O(lambda^.1/L_H); horizontal probability distinct from ordinary is bounded by exp(L_H)<=exp(.54) times this fraction. Multiply by 4A^2 for squared-score loss and still get g-negligibility. The frequency weight ds/s^2 follows directly from nu.

Finite length lemma: for quotient V->V/K, length l, k=length K<l; images of cuts U,W denoted U',W'. Exactness and modularity yield
    length(U' meet W') = length(U meet W)-length(U meet K)-length(W meet K)+length((U+W) meet K).
The last three terms sum to a signed number in [-k,k]: both individual kernel lengths <= joined kernel length <=k. Thus normalized tail error <=2k/(l-k) by triangle and denominator change. For replacing a cut U by V in any fixed ambient, the change of its intersection length with W is <=length(U+V)-length(U meet V): compare the two intersections to U meet V meet W via injections of quotients. If both quotient kernels are small and each projected cut agrees with its target up to small discrepancy, upper-tail errors are bounded by the sum of these explicit terms. Actual length preservation in the manuscript's category is still a premise.

Moment propagation without multiplying by the number of score-grid cells: if every joint upper-tail and marginal probability differs by <=epsilon for two pair laws on [-A,A]^2, put X'=X+A, Y'=Y+A. Layer-cake gives |E(X'^2)-E(other X'^2)|<=4A^2 epsilon, similarly Y', and |E(X'Y')-E(other X'Y')|<=4A^2 epsilon. Consequently difference of squared distances <=16 A^2 epsilon. For the oriented hinge E(X-Y-a)_+, integrate P(Y<t<=X-a) in t. Only t in the union of [-A,A] and [-A-a,A-a] can have nonconstant terms, length <=4A. At each t the difference is <=2epsilon by the marginal and joint upper-tail expression (strict vs weak thresholds handled by one-sided limits). Hence hinge error <=8A epsilon uniformly in real a. This avoids implicitly assuming finite score count alone controls range. Both bounds vanish through g for G-negligible projection error and lambda-powered reduction excess, A=m^12. All actual cut identifications, legal families and premise 4.16 metric comparisons remain open.

## 5. Reproducible finite controls (Python 3)

No floating arithmetic; exact rational normalized length. 3,840 finite vector-space quotient comparisons, 62,208 weighted order-statistic/Markov examples, four ordinary reduction-increases-intersection examples. All tests pass. These test only abstract finite statements, not the manuscript's generalized objects.

```python
from itertools import product
from fractions import Fraction as F
n=3
subs=[]
for mask in range(1,1<<(1<<n),2):
    s=frozenset(i for i in range(1<<n) if mask>>i&1)
    if all(x^y in s for x in s for y in s): subs.append(s)
d=lambda S: len(S).bit_length()-1
join=lambda A,B:frozenset(a^b for a in A for b in B)
checks=0
for K,U,V in product(subs,repeat=3):
    k=d(K)
    if k==n: continue
    A,B=join(K,U),join(K,V)
    i=d(U&V); j=d(A&B)-k
    assert abs(i-j)<=k
    assert abs(F(i,n)-F(j,n-k))<=F(2*k,n-k)
    assert d(A)-k+d(B)-k-j==d(join(A,B))-k
    checks+=1
print("quotient cases",checks) # 3840
nchecks=0
for X in product(range(4),repeat=4):
    for W in product(range(1,4),repeat=4):
        total=sum(w*x for w,x in zip(W,X))
        for K in (1,2,3):
            order=sorted(range(4),key=lambda i:(-X[i],i))
            chosen=order[:K]
            mean=F(sum(W[i]*X[i] for i in chosen),sum(W[i] for i in chosen))
            assert all(X[i]<=mean for i in order[K:])
            assert mean<=F(total,K*min(W))
            for t in (1,2,3):
                assert t*sum(w for w,x in zip(W,X) if x>t)<=total
            nchecks+=1
print("pruning cases",nchecks) # 62208
for p in (2,3,5,7):
    A={(a,0) for a in range(p)}
    B={(a,(a*p)%p) for a in range(p)}
    assert len(A&B)==p
print("reduction increases intersection for 4 primes")
```

## 6. Status and next

Conditional quantitative reconstruction of §§6.2.2.5–6 pp.370–372 successful. Not a proof of the actual supermodularity rebate, global generalized weak curve realization, joint legal nets, uniform height estimates or gate intertwining. No global decisive gap established. Thin digit-layer grading still requires actual compatible layers; its probability consequence is the already audited hinge domination (audit 170). Next bounded step: §§6.3.1–3 pp.372–375, Definition 6.18 integer interpolation with explicit unimodularity, norm/cost bound, translation law and arithmetic of two prime packets; check later local rational denominators and legal interpolation before any motion conclusion. Actual all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No Lean run, no public release.
