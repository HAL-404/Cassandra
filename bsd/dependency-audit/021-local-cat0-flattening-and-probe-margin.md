# Audit 021 — local CAT(0) flattening and probe margin

Date 2026-12-21 (Central). Continued from audit 020. Scope: abstract metric geometry, finite graph counting and convexity. No deployed targets.

## Sources and chronology

Read RESEARCH_CHARTER.md, latest Dec 21 log and audit 020 before work. Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline unchanged.

Candidate [AR], *Arithmetic tensor geometry*, Dec 11 2026, pinned public revision 25d68c071b4859f800ddbe07a3d51f37830104d2, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6: 1219–1275 (cube filling and geometry extension), 4089–4198 (routing columns), 4199–4252 (discrepancy), 4253–4364 (distance changes forced by probes), 4365 onward next reduction. [ET], *Euclidean geometry in the asymptotic spectrum of tensors*, Nov 24 2026, same revision, [protocol.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/protocol.tex), blob b43f29840dd3f5d34a75da4fdfaf49e3a1b63d2d, lines 237–292 (layout and sampler), 342–476 (Lemma local flattening), 478–666 (motion counting). Recovered missing label lem:subdivision from standalone [two.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/two.tex), blob 38cda4ec6e76bc5d1da8ca0feb6f9fb0930b446f, statement 17–30 and proof thereafter; the current main.tex does not input two.tex. Its stated layout bounds are used as hypotheses here, not independently verified in this increment. Do not infer original section numbers from this assembled version.

Historical source independently retrieved, 2026-12-21: M. Bridson and A. Haefliger, *Metric Spaces of Non-Positive Curvature* (Springer, 1999), [university-hosted book](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf), II.2.9–2.11 pp. 180–181 (equality/flat triangle and quadrilateral), II.2.13–2.14 pp. 182–183 (flat strips and parallel-set product decomposition). In a complete CAT(0) space the parallel set of a line is convex and is a product of the line and the CAT(0) transverse factor. These ordinary geometric theorems are not themselves the modular spectral extension or the cube-exclusion theorem; the latter remain conditional premises from audits 013–015.

## 1. Two explicit distance estimates

**Euclidean directional estimate.** For a unit vector alpha, |u|<=D and M>D, write a=<u,alpha>, b^2=|u|^2-a^2>=0. Exact rationalization gives

    |M alpha+u|-M-a
       = b^2/(|M alpha+u|+M+a).

The denominator is >=2(M-D)>0 by the reverse triangle inequality. Thus the error lies in [0,D^2/(2(M-D))]. In particular D<=1 and M>1 give upper bound 1/(2(M-1)). Positive-part truncation is 1-Lipschitz, so the same absolute error controls the positive component.

**CAT(0) finite-segment tail.** Let p_s, 0<=s<=M, be a unit-speed segment and q another point, D=d(q,p_0), E_s=d(q,p_s)-s. Then |E_s|<=D by triangle inequalities and E_r>=E_M for 0<r<M. Squared CAT(0) convexity at r/M yields

    (r+E_r)^2 <= (1-r/M)D^2+(r/M)(M+E_M)^2-r(M-r)
               <= r^2+2r E_M+D^2,

using E_M^2<=D^2. Subtraction gives 2r(E_r-E_M)+E_r^2<=D^2; hence 0<=E_r-E_M<=D^2/(2r). This is uniform in M>=r>0. It justifies passing the distance-to-remote-end reading through a pointed ultralimit by fixing r first, then sending r to infinity; convergence of varying distant endpoints is not assumed.

## 2. Conditional local flattening

Hypotheses: finite column patterns of uniformly bounded degree, hop radius and role count; each finite modular spectral configuration has a compatible complete geodesic CAT(0) extension, and there is a uniform positive obstruction to the unit (k+1)-cube corner matrix throughout these spaces, persisting under pointed limits; normalized spectral configurations on fixed finite labels are compact. These are the candidate premises stated in [AR] Proposition modular:prop:geometry and preceding audits, not results of this note.

First suppose exact distance constraints and take a hypothetical sequence with M tending to infinity violating the desired coordinate tolerance. Select one finite pattern (finitely many patterns by bounded degree and radius). The chain/path centers are within fixed distance of its first center because tile lengths are <=1 and joins have length 0. Opposite endpoints have distance exactly 2M and distances to center <=M; equality in the triangle inequality and geodesic uniqueness force both distances M and the center the midpoint. At every fixed finite radius, the columns therefore yield oriented complete unit-speed lines in the pointed ultralimit. Same signed endpoints across any tile differ by <=1 and across a join by 0; convexity on their segments bounds distance at every common finite parameter by the same constant. It follows through the finite path that all lines of each coordinate direction are parallel, with the same orientation.

For two distinct axes in one column and any signs, at radius r their limiting separation is <=sqrt(2)r from the bound (r/M)ceil(sqrt(2)M). Apply the CAT(0) midpoint inequality with v on one axis and u+,u- opposite on the other, all at radius r, center o:

    r^2 <= (d(v,u+)^2+d(v,u-)^2)/2-r^2 <= r^2.

Equality forces both cross-distance squares to equal 2r^2. More precisely, each of the triangles with one axis endpoint as vertex and the opposite pair on the other as base has equality at the interior midpoint in CAT(0) comparison. BH II.2.10(1) gives a flat triangle, so all four angles of the diamond are pi/2; then II.2.11 fills its square. Uniqueness of geodesics makes the squares for increasing r nested, giving an isometric plane through the axes. This supplies the precise angle hypothesis rather than assuming that arbitrary four distances imply a flat.

Now use BH II.2.14 to split the parallel set of the first line into R x Y_1. Every first-direction line lies in it. Every other direction lies there as well, since it spans a plane with the first line at its own column; each point of that plane belongs to a line parallel to this first line. In the product, if the signed-distance-r point of another axis has coordinate a and center has a_0, its squared distance to the first-axis point of parameter s is s^2+r^2 for all s. Expanding (a-a_0-s)^2 plus the transverse squared distance forces a=a_0 and transverse distance |r|. Thus the remaining axes project isometrically to Y_1, retaining all synchronized parallelism and within-column planes. Repeat in the transverse factor to obtain R^k x Y. The convex parallel sets used in these splittings are complete when the ambient space is complete (parallel-line limits follow from synchronized geodesics); alternatively work inside their metric completions. If Y has two distinct points joined by a segment, scaling the k-dimensional cube to its segment length yields a (k+1)-cube in the product. Uniform cube exclusion and scale stability imply Y is a point. This is a conditional conclusion from the no-(k+1)-flat premise, not a proof that such a premise holds.

The centers thus have one Euclidean coordinate system along this single path or chain, with equality at joins and true data/probe distances in the limit. By section 1, for a signed tile reading involving remote endpoint M alpha, distance minus M converges to <z_c-z_b,alpha>: with D<=1 the difference between finite-r and complete reading is <=1/(2r), and the finite-r Euclidean directional error also vanishes as r grows. Positive-part truncation preserves convergence. Thus the limit coordinates satisfy the original constraints with any fixed positive tolerance on an ultrafilter-large set, a contradiction. This proves existence of M_0 for exact configurations under the hypotheses.

Fix M>=M_0 and use half the target tolerance in the preceding argument. If no positive discrepancy threshold works, pass to fixed finite pattern and prices in their compact box, with discrepancies tending to zero. A spanning-tree distance sum bounds the scale of each normalized spectral configuration, because normalized common bit has value one and is dominated by the product of tree wires (as in preceding spectral audits). Compactness supplies a limiting exact configuration, including a possible collapsed limit. Its Euclidean coordinates satisfy all approximate price tests eventually with full tolerance by convergence, and preserve equality at all joins. This establishes uniformity of the positive threshold for that fixed M; it is not a uniform rate in M. For full graph arrays the mean discrepancy tending to zero implies only o(n) bad roots for any fixed positive threshold, by Markov's bound on the count. No common frame across unrelated balls has been used.

Mean discrepancy Lipschitz: changing x to y changes every ball's maximum residual by at most max of |x_i-y_i| in that ball, hence the same bound for the infimum. If each coordinate appears in at most B balls and m<=C n coordinates, sum/n is <=(B/n)sum |x_i-y_i|<=B sqrt(C)||x-y|| in the normalized Euclidean norm. Constants fixed in g. Finite advice approximation is thus meaningful under compactness, but not a decision procedure for the modular spectrum.

## 3. Sampler existence and disjoint-chain count

For a group of length l, fix subsets A,B on opposing lists of size at least delta*l. In a uniform matching probability of no crossing from A to B is binom(l-|B|,|A|)/binom(l,|A|), zero when numerator infeasible. By sampling without replacement this is <=(1-|B|/l)^|A|<=exp(-delta^2 l). For d_0 independent matchings union bound over <=4^l pairs gives probability <=exp((log 4-d_0 delta^2)l). Take d_0>(log4+1)/delta^2: a fixed good graph exists of uniformly bounded incidence degree, and repeated edges may be merged. This is advice existence, not a bound on uniform construction.

Let t=2^-W, T_0=t^2, N=18(1/t-1)+1, H_0=ceil(32k/T_0), eta=T_0/(100k). Assume the [AR]/[ET] layout yields nN tiles with distinct input/output positions in each stage, groups of lengths l_G, sum_G l_G<=C_W n per stage, min l_G tending to infinity, and every tile occurs once on one data path. Core lengths imply v_i=(x_i-M)_+ <=1 and each tile has 2k signed coordinates. The score is

    f(x)=c_0||x||^2+(W^-4/(nN)) sum_i (v_i/T_0)^2,

with first term <=W^-4 in its bounded box. At s<t^8, f<=W^-4(1+2k/T_0^2)<W^-2 t^-8=j(s) for large W. At s>=t^8, if s sum(v_i/T_0)^2<nN then sf<=2W^-4<sj(s)=W^-2. At s=1 the data-distance excess cannot evade this estimate: local flattening and the norm identity over the positive signed components give each tile displacement <=sqrt(sum_tile v_i^2)+sqrt(2k)eta. By Cauchy--Schwarz, sum along all good paths divided by n is at most N(T_0+sqrt(2k)eta). Add eta at each good path endpoint and o(1) for the bounded N-length bad paths. The total is <1 for large W since NT_0=O(t) and eta=O(T_0). Thus strictly positive limiting excess forces s sum(v_i/T_0)^2>=nN eventually.

Mark a tile with a deterministically chosen signed coordinate satisfying s(v_i/T_0)^2>=1/(4k), if one exists. Unmarked tiles contribute <=nN/2; each marked tile contributes at most 2k/T_0^2 to the full signed-coordinate sum. Therefore at least T_0^2 nN/(4k) tiles are marked.

For each mark within any group set a=ceil(delta*l). If at least 2H_0 a unused marked tiles exist, separate them into H_0 disjoint sets of 2a. At least a first tiles are reachable. Any a reachable outputs have joins to all but <a of the next input set, because otherwise two subsets of size a violate the sampler property. Thus at least a of the next set are reachable; backwards choice gives a chain through all H_0 sets. For a maximal tile-disjoint collection, unused tiles per mark/group are <2H_0 a. The total unused marks are <=4kH_0 delta C_W nN+o(n), since the number of groups is o(n), all constants fixed. With 4kH_0 delta C_W<T_0^2/(8k), the count of disjoint chains is at least (T_0^2 N/(8k H_0)) n-o(n). Fixed bounded degree and chain length permit a greedy scan of candidates at constant cost per position for fixed parameters. This verifies the counting implication conditional on the subdivision layout.

## 4. Strict Bregman margin

A probe bounds the endpoint distance of the corresponding chain by 1+eta in its local Euclidean coordinates for all but o(n) chains (distinct starting centers and fixed discrepancy threshold). For any marked coordinate v_i>=T_0/(2 sqrt(k s))>=T_0/(2 sqrt k). If every marked coordinate on that chain remained >v_i/2 in a probe-consistent array x', then its positive projection is >T_0/(4 sqrt k)-eta>0. The common mark telescopes over the chain since joins coincide. The endpoint projection would be >H_0(T_0/(4 sqrt k)-eta)>=8 sqrt k-.32>1+eta, contradiction. Thus at least one marked v_i'<=v_i/2.

For phi(u)=(u-M)_+^2, with A=(x-M)_+, B=(y-M)_+, the scalar divergence equals B^2-A^2-2A(y-x). If x<=M this is B^2; if x,y>=M it is (B-A)^2; if x>M>y it is A^2+2A(M-y)>=A^2. So D_phi(y,x)>=(B-A)^2 always. For each good chain one distinct changed coordinate contributes to (s/2)D_f at least

    s W^-4 v_i^2/(8 nN T_0^2) >= W^-4/(32 k nN).

All other contributions including the quadratic part are nonnegative by convexity and the normalized gradient convention. This lower bound exceeds 2 t^p0/n for large W with p0>1: N=O(t^-1), so W^-4/(64 k N t^p0) tends to infinity. Number of probes equals number of chains; subtract total padding t^p0/n per probe, including the o(n) bad chains. Since chain count/n has a strictly positive lower bound, the liminf margin is strictly positive. This proves the abstract activation inequality conditional on the local geometry, layout and advice hypotheses. It does not yet establish a global routing potential or the integral two-error substitutions needed to decrease it.

## 5. Reproducibility

Python 3 standard library, exact Fraction arithmetic. Directional inequalities tested by squaring positive bounds, CAT(0) tail on finite rational metric trees, hinge divergence and sampler avoidance checked against exact finite ratios. These tests do not establish the ultralimit premises or spectral geometry.

```python
from fractions import Fraction as F
from math import comb
from itertools import product

directional=0
for M in range(2,13):
    for x,y in product(range(-8,9),repeat=2):
        a,b=F(x,8),F(y,8)
        D2=a*a+b*b
        if D2>1:continue
        S=(M+a)**2+b*b
        U=M+a+F(1,2*(M-1))
        assert 0<M+a and (M+a)**2<=S<=U*U
        directional+=1

# A metric tree: q is at side-branch height d over parameter u
# of the geodesic [0,M]. Distances are all rational.
tails=0
for M in range(2,9):
    for r in range(1,M):
        for j in range(M+1):
            for d in (F(0),F(1,2),F(1)):
                D=j+d
                E_r=abs(r-j)+d-r
                E_M=abs(M-j)+d-M
                assert 0<=E_r-E_M<=D*D/F(2*r)
                tails+=1

hinge=0
for x,y in product(range(-20,21),repeat=2):
    a,b=F(x,8),F(y,8)
    va,vb=max(a,0),max(b,0)
    D=vb*vb-va*va-2*va*(b-a)
    assert D>=(vb-va)**2
    hinge+=1

avoid=0
for l in range(1,31):
    for a,b in product(range(l+1),repeat=2):
        prob=F(comb(l-b,a),comb(l,a)) if a<=l-b else F(0)
        assert prob<=F(l-b,l)**a
        avoid+=1
print("directional checks",directional,"CAT(0) tree tail checks",tails)
print("hinge divergence checks",hinge,"sampler avoidance checks",avoid)

```

Observed:
```text
directional checks 2167 CAT(0) tree tail checks 588
hinge divergence checks 1681 sampler avoidance checks 10415
```

All passed, zero floating-point error.

## 6. Next obligation and status

Verify recovered [ET] standalone subdivision lemma two.tex and its fixed layout/advice bounds, then [AR] 4365 onward: local substitution and routing-length potential (including precision-independent structural constants, two-error communication, and strict termination). Conditional local flattening and probe margin reconstructed; no unconditional modular spectral premises established. Full compressor/acceleration, modular-flat dimension induction, field-extension descent, general [36] comparisons, packet law (4.108) and BSD remain unverified. No decisive global gap established. The dated baseline is unchanged.
