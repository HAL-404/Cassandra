# 076 — Adelic lattice comparison, price consistency, and invariant heights

2026-12-23 Central. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log (548178b183f25730534af823bb796cb014c1e7a8), audit 075 (5eb60ba9239edbfb85a3fec6447362ccac49a4b7). Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This is a downstream conditional candidate dependency, not an independent proof of the manuscript or BSD; pre-December-19 baseline untouched.

## 1. Sources and assumptions

Pinned candidate revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16, https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16. Checked files and blobs:
- src/New/Model/Adelic/Main.lean 3fa51d91a70f6031f9899b9ad20d094fca2ccb76; Defs.lean e0d617df2596025294078d3ff1f53dca724eaff9; Lattices/Defs.lean 4cce0e493af1e9004fef92f9004345e356a9a402; Lattices/StepLattice.lean 54de083edc28fc7799408cfb6fb5c7f574a20701; Lattices/BuiltFrom.lean d9d8970a25e897af486abedf84cbb2bedb23c613; Lattices/Hadamard.lean 1f5871167bf3640fb488fd3d1d2146f638c5f97c; Degree/Existence.lean 7e33a5f47791d01e650283eb8cf71684497912c6.
- src/New/Model/Gaussian/Main.lean 022a08bbd2d702de5033b4f5660cab322a13ba58; src/New/Foundations/RankModule/GeneratedHom.lean 82036402495e9b7d924c22ae77241bb8f6d1baf8; src/New/Foundations/Place/IntegralStructure.lean 01852092d3d420edf1ebf0bbe476b5e9d9862cdf; src/Lib/NumberField/Prime/Weight.lean f0778e0078afd4f52b25c19a9f8432e0dd1b8c74; src/Lib/Analysis/Normed/MarkovKakutani.lean eb69f68aed86a0b28516aed6cc7f64413a34b82c.

Historical sources (separate from candidate): MIT 18.785 Number Theory I, Fall 2016, Lecture 6, §6.4 and Prop. 6.11, https://math.mit.edu/classes/18.785/2016fa/LectureNotes6.pdf ; 2025 Lecture 6, Cor. 6.9 and Thm. 6.10, https://math.mit.edu/classes/18.785/2025/LectureNotes6.pdf (principal ideal field norms and prime ideal norms). S. Kakutani, *Two Fixed-point Theorems Concerning Bicompact Convex Sets*, Proc. Imperial Academy 14 (1938), 242–245, Thm. 1, https://doi.org/10.3792/pia/1195579652, https://www.jstage.jst.go.jp/article/pjab1912/14/7/14_7_242/_article (commuting continuous affine maps on a nonempty compact convex subset of a locally convex TVS). Neither result establishes the existence of the proposed log-volume system.

Assume the preceding Gaussian.LocalLogVolumeFamily, including convex J over K and Δ_p over all algebraic integers, with at every integral surjective bordered matrix the nonnegative weighted finite-prime loss bounded by row log masses, and local ideal annihilation. Rank modules, ray laws, PP-formulas, completeness, step convergence and exact homogeneous trivial-valuation condition counts from earlier audits are assumed. Let w_p=log(Np)/[K:Q]>0, h(v)=sum over rows log(1+sum of houses), and C=k log 2 for k input steps. For nonzero integral a, unique ideal factorization and ideal norm multiplicativity give sum_p w_p ord_p(a)=log|N(a)|/[K:Q]≤log house(a); finite partial sums no larger. Zero is a convention in source Weight.lean, not actual logarithmic product formula for zero. All usage of determinant/order as genuine norm requires nonzero.

## 2. Signed count defects and local/global comparison

StepLattice.abs_countDefect_le: fix a product of k steps of depth n, integral v, row depths d_j≤n and a finite prime set s. Let δ_s be the weighted difference between trivial and local condition counts. At parameter t≥0 before step limit, the exact difference is
δ_s(t)=L_s([I;v], labels(t p,(0,-d)))−L_s(I, labels(t p)),
where L_s(w,q) is the weighted global-minus-local log-volume of the bordered matrix [w|I] with shifts q. Bordering by identity is surjective over the integers, unlike arbitrary v; it permits application of the product inequality. This identity follows by writing a condition count on the intersection of the base and labelled box as the difference of the counts after and before adding the equations. Shift terms cancel across valuations. The first loss lies in [0,C+h(v)] and the second in [0,C]. The depthwise step convergence in the metric and continuity of conditions give δ_s(t)→δ_s with no rate needed. Therefore the source absolute bound follows, and the following sharper signed and total-variation bounds hold:

    -C ≤ δ_s ≤ C+h(v)   for every finite s.
    sum_p max(0,w_p δ_p) ≤ C+h(v)
    sum_p max(0,-w_p δ_p) ≤ C
    sum_p w_p |δ_p| ≤ 2C+h(v).

Here δ_p denotes the *unweighted* singleton condition-count difference; choose finite subsets of primes of each sign and take suprema. This is uniform in depth, row depths and labels for the fixed matrix and number of columns. It does not assert all δ_p≥0, finite support, or a uniform rate of convergence of arbitrary prime tails across varying matrices. At fixed depth a tail after deleting finitely many primes tends to zero in absolute sum. The bound is exact in the sense of no approximation introduced; optimality not claimed.

For singleton p with all d_j=n>0, the two normalized counts differ by ≤(C+h(v))/(n w_p), and converge individually to their respective image dimensions by the ray growth theorem (073). Their difference tends to zero, and positive w_p gives exact equality of dimensions. This is an estimate for cross-valuation *normalized finite counts*, not their individual convergence to the common dimension. Let U(label) be the global step and V(label) the corresponding local generic-fibre ray. Equality for every integral matrix on boxes is enough to construct reduction on all definable subspaces: an integral PP-formula with box X, equations e, output f has dimension dim([e;f]X)−dim(eX). Hence dimensions agree for each formula, including formulas for intersections, and the pseudometric d(A,B)=dim A+dim B−2dim(A∩B) agrees. Formula independence follows from strict separation after quotient/completion. Equality of inclusion is dimension comparison via intersections; integral maps into other subspaces are preserved by the same PP-formula calculations. Density and contraction/continuity extend the well-defined map uniquely to the complete rank-module domain. Equivariance on labels extends by induction through formulas and continuity, not by asserting that the reduction comes from a field homomorphism K→residue field. This is GeneratedHom.exists_reduction specialized to the integral ring and the local *generic fibre* of rays, not ordinary mod-p subspaces. Local ideal-annihilation follows from the assumed Δ_p order relation. This reconstructs exists_integralStructure and localLattices assuming the preceding log-volume input.

## 3. Lax integral structure and exact kernel-count error

Write B_n for depth n ball, L(S,n) for the ray member and i_n(t,S) for truncated index. Laxness gives t L(S,n)+B_n⊆L(tS,n) and L(S∩ker t,n)⊆Y_n:=L(S,n)∩t^{-1}B_n. The val identities and rank–nullity give
conditions(t on L(S,n) modulo B_n)=n dim(tS)−i_n;
i_n=val Y_n−val L(S∩ker t,n)≥0.
The ray layer equation (IntegralStructure.truncatedIndex_add_sub) gives, for m=n+k,
val(Y_m+B_n)−val L(S∩ker t,n)=i_m−i_k≥0.
It is obtained by subtracting the rank–nullity expressions and using compatibility of the ray's infComap log volume under adjoining the shallower ball. Monotonicity of i_n follows. If extra equations u have depths ≤n, adding B_n does not change their conditions; the difference of their counts on Y_m and the true kernel is between 0 and i_m−i_k (lattice quotient monotonicity). The total conditions of stacked [t;u] equal the t count plus the u count on its congruence kernel, so
i_k ≤ (n+k)dim(tS)+conditions(u on L(S∩ker t,n))−conditions([t;u] on L(S,n+k)) ≤ i_(n+k).
This reconstructs the exact two-sided residual used to propagate prices. No uniform stabilization of i_n for abstract infinite-dimensional modules. Likewise for an image tS the excess condition count for u on L(tS,n) relative to u t on L(S,n) is in [0,i_n], via the nested lattice images. The abstract full index cannot be declared finite merely from real dimension; IntegralStructure.index explicitly warns about unbounded conditional supremum.

Trivial valuation: each definable A=f(X∩ker e) from a step box. The index of t on A is at most the index of tf on X∩ker e, which is bounded by index of [e;tf] on X (same target images and congruence kernels). On a box the earlier exact homogeneous count is n dim(image), so index zero. Thus index is zero for all definable A over the trivial valuation at every n. This fact, not analogous local exactness, drives the signed estimates below.

## 4. Hadamard constant and price consistency

Call y an admissible Hadamard constant of A if for every finite matrix, depth and set of row depths, count defect on A is at most y+h(v) for all sufficiently large finite prime sets in the inclusion-directed order. Imposing no conditions gives y≥0. The box estimate gives y=k log 2 on a product of k steps, for all finite prime sets, stronger than eventual. Selecting/repeating coordinates with matrix q preserves y: the image excess is zero globally, nonnegative locally, hence defect ≤ defect for vq on A; h(vq)≤h(v) by triangle inequality for houses with row mass of q at most one.

For imposing equations t, fix finite s and k. Given extra conditions v of depths ≤n, impose [t;v] on A at depth n+k, with t at depth n+k. From §3, global total=expected exactly; at each prime total falls short of expected by ≥i_k. Subtracting counts and summing over s' containing s therefore bounds kernel defect by the original defect of [t;v] minus index(s',k,t,A). Since index is nonnegative and monotone in the prime set, this is at most y+h(t)+h(v)−index(s,k,t,A) for sufficiently large s'. Thus y+h(t)−index(s,k,t,A) is admissible for A∩ker t even when the price h(t)−index is negative. This use of eventual s' does not claim the same bound for every s' without the original eventual hypothesis.

To handle adding boxes during a chain rather than initially, use the strengthened invariant: y for A means A⊕V has constant y+number(V) log 2 for every step box V. Initially take A=zero (empty coordinate indexed module), y=0. Each box addition simply increases number(V); selections act beside the other summand; imposing equations uses [t 0], with size and truncated index unchanged on the direct sum (by ray direct-sum law). Hence inductively y is the total chain price. On reaching zero with empty V it is nonnegative. This proves Hadamard's no-negative-zero-cycle implication, conditional on the model axioms. Do not replace this by a bound on the number of steps alone ignoring the negative equation prices.

## 5. Price-list existence and a direct uniform index bound

Every A→B has a finite path: use PP-formula B=f(X∩ker e) with integral e,f, add steps and drop A, impose e using empty prime set, add a full step for each output coordinate, impose graph equations f x−y=0, project to y. Dropping all coordinates A→0 is free. Relabelling/reordering, adjoining zero, and adjoining a common summand preserve prices by the preceding identities. All paths can be chained; no arbitrarily negative cycles at zero by §4. Define γ(A)=inf path prices from zero to A. Nonempty and bounded below by zero because A→0 free; γ(0)=0 using the empty-coordinate identity map. Chaining gives γ(B)≤γ(A)+x for each price x. Hence the set C of normalized price-respecting functions is nonempty. It is closed convex in the product topology; choosing one finite path cost c_A bounds each coordinate in [0,c_A]. Tychonoff gives compactness; coordinate set need not be countable. No assumption that γ itself is additive.

The continuous linear increments T_Eφ(A)=φ(A⊕E)−φ(0⊕E) preserve C (normalize at zero; use common-summand prices). They commute on C: T_D T_Eφ(A)=φ((A⊕D)⊕E)−φ((0⊕D)⊕E); swapping D,E has price 0 in both directions. Kakutani's theorem applies to C as a subset of the product locally convex real TVS: the source uses commuting linear maps on a compact convex set; no need to assume global commutativity outside C. Their common fixed point satisfies η(A⊕E)=η(A)+η(E) because η(0⊕E)=η(E). The additive solution set remains nonempty compact convex. Local permutations preserve steps, integral maps and truncated indices, hence translate solutions into solutions. Every finite set of local permutations acts on a common finite site set and lies in a finite group; average over it to fix the selected elements. Compactness of the closed fixed-point sets and finite intersection property yield invariant η. Source Degree.Existence therefore follows with stated assumptions, no presumed additivity of the infimum, no invariant integration on a noncompact group. Bounds: 0≤η(A)≤any cost from 0 to A; 0≤η(U)≤log 2 for a single step; η on zero of nonempty coordinates is not necessarily zero (only zero in the empty power is fixed at zero).

Direct index consequence, without waiting for the later Presentation lemmas: for a definable A and integral t, any finite s and n,
0≤ index(s,n,t,A)≤ B:=h(t)+η(A)−η(A∩ker t)≤h(t)+c_A.
The central inequality is exactly the price inequality; B≥0 since s empty. Each w_p>0 and i_n is monotone, so i_∞(p) is finite and ≤ B/w_p. For any finite s take n→∞ inside the finite sum, then take the supremum over s; this proves sum_p w_p i_∞(p)≤B, with countable nonnegative absolute summability. For increasing cofinal finite sets s and depths n, total truncated indices tend to the same global sum: to approximate within ε choose finite s capturing the sum within ε/2, then n large for that finite set. No quantitative rate from bounded monotonicity alone. Useful certified error bound for any s,n:
0≤global full index−index(s,n,t,A)≤B−index(s,n,t,A).
This may be a loose residual (B need not equal the global index). It justifies sums of *indices* only, not arbitrary local pairing integrals or limits along varying matrices.

## 6. Model assembly and next obligation

Adelic.Main assembles G from J; L by §2; η by §5; density and tail inherited from 074. For normalized F(ξ) at step a, use local lattice label (c ξ,−a), where c=normalizingFactor>0. Then c(ξ+ζ)=cξ+cζ and −(a+b)=−a−b; the exact step-lattice interval from prior convex log-volume construction applies at depth 1, giving the required lower meet and upper join inclusion. No equality for arbitrary mixed frames. Normalization only fixes binary coefficient variance; entropy equality for all alphabets remains a later obligation. The finite-index result does not by itself establish the special fibre is a Gaussian model, nor the slope and capacity inequalities: read Adelic.Reduction, Degree/SlopeInequality, LocalPairing and Pencil next.

## 7. Exact toy checks

Integer enumeration on finite congruence modules (p=2,3) and primitive rational lines. Tests address the elementary index and price laws; no cryptographic target or theorem about the abstract candidate inferred. For primitive line (a,b), row (r,s), the index at p is min(n,ord_p(ra+sb)) if nonzero. The weighted partial log-index is log of the positive integer z formed by these prime powers. Since z divides |ra+sb| and |ra+sb|≤max(|a|,|b|)(|r|+|s|), the logarithmic line-height price bound follows; tests avoid logarithm roundoff entirely.

```python
from itertools import product
from math import gcd
def vp(a,p):
    assert a
    a=abs(a); k=0
    while a%p==0: a//=p; k+=1
    return k
def length(size,p):
    k=vp(size,p)
    assert p**k==size
    return k
def dot(a,b): return sum(x*y for x,y in zip(a,b))
# Whole plane, kernel of one nonzero row, and second congruence.
ct=0
for p in (2,3):
  for t in product(range(-2,3),repeat=2):
    if t==(0,0): continue
    g=gcd(*t); b=(t[1]//g,-t[0]//g)
    for n,k in product((1,2),repeat=2):
      m=n+k; q=p**m; qn=p**n
      pts=list(product(range(q),repeat=2))
      im={dot(t,x)%q for x in pts}
      I=m-length(len(im),p)
      assert I==min(m,vp(g,p))
      Y={tuple(z%qn for z in x) for x in pts if dot(t,x)%q==0}
      Z={tuple(z*a%qn for z in b) for a in range(qn)}
      assert Z<=Y
      assert length(len(Y)//len(Z),p)==I-min(k,vp(g,p))
      for u in product(range(-1,2),repeat=2):
        for d in range(n+1):
          D=p**d
          cZ=length(len({dot(u,x)%D for x in Z}),p)
          cJoint=length(len({(dot(t,x)%q,dot(u,x)%D) for x in pts}),p)
          loss=m+cZ-cJoint
          assert min(k,vp(g,p))<=loss<=I
          ct+=1
print("kernel count inequalities",ct)
# Primitive lines, weighted full index as product over rational primes.
ct=0
for a,b in product(range(-7,8),repeat=2):
  if gcd(a,b)!=1: continue
  H=max(abs(a),abs(b))
  for r,s in product(range(-3,4),repeat=2):
    c=r*a+s*b
    if not c: continue
    # exp of lower depth/finite prime weighted sum
    for n in (1,2,3):
      z=1
      for p in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        z*=p**min(n,vp(c,p))
      assert abs(c)%z==0
      assert z<=H*(abs(r)+abs(s)+1)
      ct+=1
print("primitive-line price bounds",ct)

```

Observed stdout: kernel count inequalities 4320; primitive-line price bounds 20448. All passed. No Lean executable available in this environment.

## 8. Status

Conditional PASS on local/global ray comparison, count residual, price consistency and invariant height construction from the stated log-volume family. New consequences this run: sharper negative defect bound, depth-uniform weighted total variation over primes, and explicit all-prime finite-index and residual estimates from height. No claims of a convergence rate for varying inputs or unconditional existence. Next: special-fibre reduction and degree/box-height slope inequality, then entropy normalization and capacity/height interfaces. Non-tree seed, ERH and BSD independently unestablished; no decisive global gap proved.
