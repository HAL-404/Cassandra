# 066 — Spreading contraction, uniform gain, and a direct compact-family average

2026-12-23 (Central). Continued 065, read charter and current research log, then 036 and 035. The uploaded BSD PDF SHA-256 remains 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; text checked at its restriction-family discussion (references [66,67]) and rank/Riemann hypothesis formulation. This is the indirect dependency track, not a direct proof of BSD. Historical baseline unchanged.

## Sources and exact status

Pinned [lsernau/abc-lean revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), under src/New/Model:
- Geodesic/Main.lean aa062e99337535bca98fbf61dfd436cc6723c86c: 91–136, minimality/Liouville. Geodesic/NormedPlane/Minimal.lean 8b77c2ec60eb939d1ed12acf5463509d79cc85b1: 40–86.
- Gaussian/Layout/RateAdditivity.lean 224522afb7fc6f90ce851f0afeb2cc3160aa3624: 37–90; Gaussian/Spreading/Basic.lean fdb4dd139e875f84199ca456b64d9d08d3ae12d7: 59–160.
- Gaussian/Spreading/TightSets.lean 8cd3fb25557579a066f19948bb0762ee12d6297c: 134–228; CutTightSet.lean dcd123fb39de2bb5b298ca5d63ada87244527cea: 98–128 (table), 149–174 (baseline), 184–217 (own row), 229–258 (other row), 273–344 (descent).
- Gaussian/Spreading/Contraction.lean b3f6f28d01ac161be1e2eac2f8823643a4f141f3: 46–108; Main.lean 61e98c755e2c8a773f28a3ad9cde197a70123b48: 52–158.
- Gaussian/Spreading/Triangle.lean 8367b93f56c04c88f4d039506baa43172cd8f4f4: 48–77, 90–114, 136–168, 184–266; Gaussian/Rank/Edge.lean (source read at pin): 85–140, 175–179, 222–256, 288–359. src/Lib/Topology/MinkowskiSum.lean 284d707c13ad80104f7fe94be70771648664498b: 162,186,231.

Historical dependency confirmed in C. Bishop and Y. Peres, *Fractals in Probability and Analysis*, Cambridge (2017), Appendix A.2, p.345, Theorem A.2.2 [university-hosted manuscript](https://www.math.stonybrook.edu/~bishop/fractalbook.pdf#page=353): the hyperspace of **all nonempty compact subsets** of a compact metric space is compact for Hausdorff distance. This matters because spread sets need not be convex. The completeness and total-boundedness implications are also stated in A.2.3–4. No reliance on a theorem restricted to convex bodies.

Assume candidate functional premises from 039–040, 062–065 and the exact-metric/adelic interfaces of 036–037 and 063. Also assume named layout tensor product, partition refinement, sum inequality, twisted-product lower bound and fibre-growth estimate used by source Sums/TwistedProduct (not independently reconstructed in full this run). This limitation is essential. No Lean executable available; no upstream changes.

## 1. Minimality to Liouville, and rate additivity

Let F be minimal homogeneous, and let H obey the adelic log bounds made from F with the same metric as F (the conclusion of the exact-metric construction, conditional). For fixed tensor a and real h with mass(a)≤exp h, each local ring admits the global bound x strictly larger than log F(a) (use all x if F(a)=0), so H(a)≤F(a) exp(λ h) by letting x descend, including zero. Moving all legs by n≥1 keeps the mass and by log-convexity from coincident legs yields H(a)^n≤H(n·a). Homogeneity of F gives H(n·a)≤F(a)^n exp(λ h). Roots force H(a)≤F(a); if F(a)=0 already H(a)=0. Taking a fixed h is sufficient even for mass zero. Minimality now yields F=H; hence F obeys the adelic bounds. This is the exact passage in Geodesic/Main:100–136; no circular invocation of Liouville as an established theorem.

For GHZ rate V assume monotonicity, submodularity on intersecting nonempty compact sets, convex-hull invariance, homogeneity, translation invariance, continuity and Minkowski subadditivity (the layout rate premises). Reconstruct the reverse Minkowski inequality: say T adds its rate to all S. Singletons do. If T,T' do, set Q=T∪T'. The sets S+Q+T and S+Q+T' have union S+Q+Q and share S+T+T'. Submodularity and cancellation give
    V(S+2_fold Q)+V(S)≤2V(S+Q).
Apply to successive n-fold Minkowski sums, with S_0=S, S_j=S+j_fold Q. Differences are nonincreasing, so V(S_n)≤V(S)+n[V(S+Q)−V(S)]. But S_n contains a translate of n·Q (dilation), giving V(S_n)≥nV(Q). Divide and send n→∞. Thus equality holds for S+Q, and induction over finite sets followed by Hausdorff continuity extends to arbitrary nonempty compact Q. Note the inclusion n·Q⊆n_fold Q, not equality for nonconvex Q. This checks the exact algebra in RateAdditivity:49–90.

## 2. Quantitative contraction geometry and closure

If R and B are nonempty compact and S=R∪B convex, their intersection C is nonempty and R+B⊆S+C. For each r,b the segment is covered by the closed sets R,B, hence there is c on the segment in their intersection. Then r+b−c is still on the segment, in S. Monotonicity and additivity yield V(R)+V(B)≤V(S)+V(C), and submodularity reverses this, so equality holds for C=R∩B. This alternative elementary proof is sufficient for CutTightSet:104–106.

More explicit cap construction (independent). If S compact convex contains compact nonempty D but S is not contained in conv D, choose a unit vector u with max_S u·x > max_D u·x (nearest-point separation from the compact convex hull of D). Put L=max_{x∈S}||x||₂ and choose T>0 with 2T times this strict gap >L². Choose v maximizing ||x+Tu||₂² on S; comparison with a projection maximizer shows v∉D. For all x∈S,
    (v+Tu)·(v−x) ≥ ||v−x||₂²/2.
In particular v is the unique maximizer of this linear functional. Its gap over D is positive by compactness. For 0<h<gap, take R_h={x∈S : (v+Tu)·(v−x)≥h}, B_h={x∈S : (v+Tu)·(v−x)≤h}. They are compact convex, R_h contains D and is proper, B_h contains v, and every x in B_h has ||x−v||≤√(2h). Hence B_h→{v} with this explicit Hausdorff bound. Moreover by containment in a coordinate square and rate additivity of its two segments,
    V(B_h)≤2√(2h)[ν(1,0)+ν(0,1)].
No unknown regularity of boundary, exposed points or rate beyond the listed premises.

Continuity needed for spreading sizes can be checked quantitatively instead of just cited. Let f(k)≥0 depend on finitely many compact-set coordinates; f monotone under inclusion and convex for coordinatewise Minkowski combinations (Basic:74–89). If k_j,l_j are inside radius R balls and their max Hausdorff distance ≤d≤1, then l_j⊆k_j+d U ⊆(1−d)k_j+d (R+1)U, U the closed Euclidean unit ball. Consequently f(l)≤(1−d)f(k)+d f(all big balls) and symmetrically, giving |f(l)−f(k)|≤d f(all big balls). This works for nonconvex sets. Rate continuity also follows directly from V(l)≤V(k)+dV(U) and its reverse once additivity is known. These prove the limit interfaces in Basic:152–160 and TightSets:224–228 on the corresponding finite-layout coordinates.

## 3. Tight-set cut and contraction: conditional reconstruction

A message with m≥1 possible values has original log bound P. A price r means its told size ≤exp(P+r log m) for all messages. A fixed additive loss independent of the message can be removed by taking powers, multiplying P and log m by n. A constant message on one sample with a two-element codomain has size 1 and P=0, hence every price ≥0. A tight set has price V(S)−λ, so rate at least λ.

For a region E covering every copied leg with V=V(E)≥λ>0, split message weight into fibres i of masses a_i and sizes Z_i; each retains local bounds as the original q can select the fibre. On a fibre telling the message is redundant. With P=c+λh, sum a_i≤exp h, the spreading premise gives Z_i≤exp c a_i^λ (zero by limiting mass bound). Thus ∑Z_i^(1/λ)≤exp(P/λ). The layout sum estimate and Jensen for power V/λ≥1 give
    size(told E) ≤ (∑ Z_i^(1/V))^V
                 ≤ m^(V−λ)(∑ Z_i^(1/λ))^λ
                 ≤ exp(P)m^(V−λ).
This completes TightSets:172–220 numerically, including V=λ, without a strictly positive lower bound on fibre masses.

For S=R∪B convex tight, D⊆R, set a=V(S)−λ≥0, b=V(B), d=V(S)−V(R)≥0. Fix an alphabet of m≥1 symbols. A table of j≥1 entries known on R, with the index and off-index entries on B, has reference baseline for arbitrary message σ:
    Lσ=Pσ+a j log m+b log j−d log m.
For a bare random table, start with table on R and index on B, then tell B the off-index entries via the layout refinement bound. The intersection C knows table and index, and V(B)−V(C)=d by §2. The bound becomes V(R)j log m+b log j+d(j−1)log m = V(S)j log m+b log j−d log m, exactly the claimed reference. This uses a fixed bijection from the j−1 off-index slots to all slots except the withheld one (swap a fixed default with the index). Full telling on S bounds excess over Lσ by d log m for every j.

Now assume a costly message A with r≥1 possible values has told-on-B size ≥exp(P_A+b log r+V(E)log 2+1), E the union of spread support and S. Form hidden table of r rows, put σ in row A and independently randomize the other rows. Its P is P_A+Pσ+λ(r−1)j log m. Let w=V(S)(r−1)j log m; the new baseline is exactly
    L_hidden=Lσ+P_A+b log r+w.
Own-row sample identification: index is (A,i), the other rows w_table are independent; on S their entries are known and on B the row A is known from the index. With the source twisted-product lower bound and injective relabeling,
    own size ≥ told(A,B) × withheld(σ) × exp w.
For other-row samples, remove the marked row A from the random index; after telling A and σ on S the remaining off-index samples are dominated by the bare random table. Its index count (r−1)j≤rj, and tightness gives the upper log size ≤L_hidden + a log r. For r=1 the other-row tensor is zero, so the exponential bound is automatic. These sample descriptions match the explicit injection formulas at 197–217 and 234–256. The required tensor size inequalities (twisted product and refinement) remain premises, not consequences of ordinary partition counting.

Put y=a log r. If every hidden table has excess ≤x+1 for x≥y, the own row is the entire tensor minus other rows, so the sum estimate bounds its size by exp(L_hidden+x+1+V(E)log 2). Divide by the costly lower bound and exp w to get withheld(σ)≤exp(Lσ+x). The universal initial bound d log m is finite; choose integer J≥max(0,d log m−y), descend from y+J to y on the class of **all** table sizes (not just fixed j), one unit per step. Thus all one-entry tables, i.e. ordinary told-on-R messages, have price V(R)−λ plus fixed additive y. Power removal makes R tight. Contrapositive: if R is not tight there is no costly A; the remaining constant V(E)log 2+1 is again removed by powers, giving B price V(B). This checks the complete scalar descent with precise quantifier order; it does not independently prove the twisted-product lemma.

Take a minimal compact convex tight S⊇D inside a sufficiently large ball (nonempty by §3, closed and compact by §2 and hyperspace compactness). Any descending chain of such sets has a lower member by compactness and closed order; use dual Zorn. When V(D)<λ, V(S)>V(D), so S is not contained in conv D. For R_h,B_h above, minimality makes R_h not tight. Cut lemma gives price V(B_h) to B_h. Closedness with the cap bound gives price 0 at the new point v. Let the message be the actual partition class at q; use an extra dummy symbol to allow empty sample set. Adding v−q to k(q) preserves all spreading bounds. This proves the contraction conditional on the identified layout dependencies.

## 4. Alternative to the abstract fixed-point theorem

For any compact translation-invariant class C of compact-set-valued families on the plane, closed under pointwise Minkowski convex combinations and with every coordinate in a common Euclidean radius R ball, the class contains a constant family. No cancellation law for Minkowski addition or convexity of individual sets is required.

Fix finitely many translations b_1,...,b_m and N≥1. Average any k∈C by the indexed grid
    k_N(q)=N^(−m) ∑_{j∈{0,...,N−1}^m} k(q+∑ j_i b_i)
where sum is Minkowski. Iterated convex combinations put k_N∈C. Comparing k_N(q) and k_N(q+b_i), pair the identical N^m−N^(m−1) grid terms and pair the remaining terms arbitrarily; the remaining summands have Hausdorff distance ≤2R. Minkowski addition is Hausdorff 1-Lipschitz in each argument (pair nearest points in each summand). Thus uniformly in q
    d_H(k_N(q),k_N(q+b_i))≤2R/N.
Repeated/zero/dependent translations cause no issue because grid terms are indexed, not deduplicated. In compact C the closed conditions d_H(k(q),k(q+b))≤1/j for every q,b and integer j≥1 have the finite intersection property by the grid estimate. Their common point is translation invariant, hence constant. This is a direct alternative to the source's generalized Markov–Kakutani theorem (Main:155), with explicit finite tolerance.

For application, V controls diameter since V({x,y})=ν(x−y); equivalence of norms from 065 gives Euclidean radius bound when 0 is in each set and V≤λ. First choose maximal feasible families for each finite Q by compactness and closed inclusion; contraction forces V(k(q))=λ for q∈Q. On the product compact class constrained by 0 and V≤λ, all finite sets of equal-rate and spread constraints are simultaneously feasible using their union Q (dropping copied legs cannot increase size). FIP yields global feasibility. The full-rate class is Minkowski convex by rate additivity and convexity of f, translation invariant by sliding and translation of the original local log bounds, and compact. Apply the grid alternative. λ=0 gives singleton zero immediately. Thus one universal compact Λ works for every finite Q, conditional on the preceding layout/adelic premises.

## 5. Explicit width threshold and spreading gain error

Choose e the lowest among rightmost points of a fixed compact k; translate k'=k−e. Every x∈k' has x_1≤0, and x_1=0 implies x_2≥0. Fix δ∈(0,1). On the compact bad set 2x_2+δ≤0, there is a positive minimum a0 of −x_1 if the set is nonempty, and let B0=max(1,max over k' of |2x_2+δ|). For φ≤a0/B0 (or any φ>0 if bad set empty), x_1≤φ(2x_2+δ). The nonnegative barycentric weights
    (φ(1−δ), −x_1(1−δ), φ(2x_2+δ)−(1+δ)x_1)
have positive sum for φ>0 and their weighted mean of 0, x−(φ,1/2), x+(0,1/2) equals x+(0,δ/2), by expansion. Thus the desired triangle inclusion follows uniformly in k'. This replaces pointwise compactness with a numerical geometric threshold (depending on the actual compact set). It does not require a convex k'.

For A=−(φ,1/2), B=(0,1/2), D=δB, and P=[0,A]∪[0,B], the inclusion implies conv(P∪(A+k')∪(B+k')) contains {D,A,B}+k'. Rate additivity and convex-hull monotonicity give its rate at least V({D,A,B})+V(k'). The insertion bound from Edge:85 gives V(P)≤V({D,A,B})+(A|D)_0. Subtract, so growth ≥V(k')−η with η=(A|D)_0.

Let ω(t)=sup_{0<|h|≤t}|ν(h,1)−1−h²|/h² for sufficiently small t, thus ω(t)→0 by 065. For h>0,
    |ν(x,h)−h−x²/h|≤(x²/h)ω(|x|/h).
For A,D as above,
    η=[ν(φ,1/2)+δ/2−ν(φ,(1+δ)/2)]/2,
    |η−φ²δ/(1+δ)|≤2φ²ω(2φ).
Using φ=2/(u²√M), u>0 and M≥1, gives
    |Mη−4δ/((1+δ)u⁴)|≤8ω(2φ)/u⁴.
This is stronger than merely showing convergence for fixed δ,u. Given tolerance τ>0 and finite nonempty row alphabet and pattern alphabet, let ℓ=log(card(rows) card(Pattern I))≥0. If ℓ=0 the error product is zero. Otherwise choose δ=min(1/2, τu⁴/(16ℓ)); then first term times ℓ≤τ/4. Choose M so φ below the geometric threshold and ω(2φ)≤τu⁴/(16ℓ), giving Mηℓ≤3τ/4. Such M exists for fixed I,u,δ. No effective uniform threshold in I or u without an explicit curvature modulus. With D_M=card(rows) card(Pattern I)^M, log D_M≤Mℓ for M≥1. Therefore η log D_M≤τ. For any Kronecker power n, log min(row orbit,column orbit)≤n log D_M, so η log min≤nτ, **uniform over n and block** after choosing the stage.

The source's two fibre refinements have gains (V(P∪C)−V(P)) log column orbit and (V(P∪C∪R)−V(P∪C)) log row orbit, conditional on the fibre-growth theorem and permutation symmetry (Triangle:136–168). Both increments are nonnegative; adding gives at least total rate growth times log min. Translation by e and keeping finite legs plus A,B realizes this refined layout within the spread bound (249–266). Hence the quantitative stage estimate is
    unspread block size × exp(V(k) log min(row orbit,column orbit)−nτ) ≤ spread upper bound.
This verifies the curvature/error interface needed by 035 without assuming an independent analytic rank limit. I,u can vary at late stages in their prescribed iterated order; no simultaneous diagonal M bound claimed.

## 6. Exact finite checks

Python 3, standard-library only; toy nonconvex integer compact sets for the averaging estimate, finite rational planar sets for barycentric identity, and integer symbolic proxies for the log-baseline algebra. These do not test or instantiate unknown functional values, and involve no security targets.

```python
from fractions import Fraction as Q
from itertools import product
from math import prod

# Finite nonconvex sets, periodic on Z; grid averaging with repeated/zero directions.
def K(x):
    return {0, (x%7)-3, ((2*x+1)%7)-3}
def sumsets(sets):
    s={0}
    for t in sets: s={a+b for a in s for b in t}
    return s
def hd(s,t):
    return max(max(min(abs(a-b) for b in t) for a in s),
               max(min(abs(a-b) for a in s) for b in t))
avg=0
for b in product(range(-2,3),repeat=2):
    for N in range(1,5):
        for q in range(-3,4):
            G=[sum(k*d for k,d in zip(j,b)) for j in product(range(N),repeat=2)]
            s=sumsets(K(q+g) for g in G)
            for shift in b:
                t=sumsets(K(q+shift+g) for g in G)
                assert hd(s,t)<=6*N
                avg+=1

# Exact barycentric containment at a quantitative threshold for finite compact sets.
caps=0
pts=list(product(range(-2,3),range(-2,3)))
for i,p in enumerate(pts):
    for q in pts[i:]:
        for r in ((0,0),(2,-2),(-2,2)):
            k=(p,q,r)
            e=max(k,key=lambda x:(x[0],-x[1]))
            k1=[(x-e[0],y-e[1]) for x,y in k]
            for d in (Q(1,4),Q(1,2),Q(3,4)):
                bad=[Q(-x)/(-2*y-d) for x,y in k1 if 2*y+d<0]
                bound=min([Q(1)]+bad)
                ph=bound/2
                for x,y in k1:
                    w=(ph*(1-d),-x*(1-d),ph*(2*y+d)-(1+d)*x)
                    assert min(w)>=0 and sum(w)>0
                    A=(x-ph,y-Q(1,2)); B=(x,y+Q(1,2)); C=(x,y+d/2)
                    assert all(w[1]*A[j]+w[2]*B[j]==sum(w)*C[j] for j in range(2))
                    caps+=1
# Exact difference of baseline algebra in the withheld-table induction.
base=0
for V,VR,VB,lam,Lm,Li,Ln,Pa,Ps in product(range(1,4),repeat=9):
    if not (VR<=V and VB<=V and lam<=V):continue
    # Lm=log alphabet proxy, Li=log table index proxy, Ln=log row count proxy.
    # table with j entries: take j=2 and row count 3, use Ln only as proxy for log 3
    j=2; rows=3
    y=(V-lam)*Ln
    old=Ps+(V-lam)*j*Lm+VB*Li-(V-VR)*Lm
    w=V*(rows-1)*j*Lm
    new=Pa+Ps+lam*(rows-1)*j*Lm+(V-lam)*rows*j*Lm+VB*(Ln+Li)-(V-VR)*Lm
    assert new==old+Pa+VB*Ln+w
    other=Pa+Ps+(V-lam)*(Ln+j*Lm)+w+VB*(Ln+Li)-(V-VR)*Lm
    assert other==new+y
    base+=1
print(avg,caps,base)

```

Output (exit 0): `1400 8775 8748`. Respectively 1,400 Hausdorff averaging bounds, 8,775 barycentric triples, 8,748 baseline algebra cases. Exact arithmetic.

## 7. Next obligation

New independent geometrical and quantitative averaging lemmas, uniform curvature loss, and conditional scalar contraction/cut reconstruction. Outstanding: actual layout twisted-product and fibre-growth/symmetric refinement estimates, verify their precise tensor hypotheses and common-pin interface, then rank/analytic comparison. Non-tree seed, ERH and BSD remain unverified independent of the candidate proof chain. No decisive global gap established; no paid computation or baseline change.
