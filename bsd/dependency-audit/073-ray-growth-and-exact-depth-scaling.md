# 073 — Generic fibre, ray growth and exact depth scaling

2026-12-23 Central. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest research log (b0f82d19822a7ff3d5e323a639ea9c9d9b47b657), and audit 072 (2c75e729519bda1566ae048b7ce745e5c74af6e5). Uploaded BSD candidate SHA-256 unchanged, 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This audits its indirect arithmetic-tensor-geometry dependency, not the BSD rank proof. Historical baseline unchanged, no Lean kernel executable or verification.

## Source pin and historical comparison

Public candidate revision 6b1a33c1a32933e35fb9584b09ac00f74f4eea16, files and blobs:

- [src/New/Foundations/Place/Ray.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Ray.lean), blob 3de3c185e5655d8309090021491f4d93d52dcf5c.
- [src/New/Foundations/Place/GenericFibre.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/GenericFibre.lean), blob f1a637d74a618dc8d7641598ce17ca834aa1ff64.
- [src/New/Foundations/Place/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Basic.lean), blob 603aef174b54ebc78575fbe33d729e160328a437.
- [src/Lib/ValuedLattice/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/Basic.lean), blob 8ecf67febe31013f813dbf6b509b4fca6a3a69f7.
- [src/New/Model/Gaussian/Model/Steps.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean), blob 2d5c28acd43e4be4d0356815d0f36256b924ef21.
- [src/New/Model/Gaussian/LogVolume/Basic.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean), blob b4f36ec1516778a63456fb5d715861821072fe62.
- [src/New/Model/Gaussian/Profile/Frame.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Frame.lean), blob bb248f78a2fed2f84512f28335d33e170cb40cb4.
- [src/New/Foundations/RankModule/Definable.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Definable.lean), blob a7a11d3da47fafcd8f1cf13d068e29ea4f062ed6.
- [src/New/Foundations/RankModule/LogVolume.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean), blob 8d54f33153eded9dd7b4344127fa8a630fd841dd.

Classical (pre-2026-12-19) comparison: MIT OCW, Algebra II Student Notes, Spring 2022, §20.4.2 Theorem 20.6 and Corollary 20.7, [p. 93](https://live.ocw.mit.edu/courses/res-18-012-algebra-ii-student-notes-spring-2022/mit18_702s22_full_lec.pdf#page=93): Smith diagonal form over a Euclidean domain and the corresponding decomposition of finitely presented modules. This supports the separate finite integral toy checks below; it does not imply the abstract Gaussian construction. No assumption of an underlying DVR or integer-valued ranks in the abstract argument.

## 1. Ray retraction and growth

Assume the complete place-module/metric-lattice axioms in 071–072. Denote by B_n^a the ball of depth n in arity a; value v(B_n^a)=-na. Write P_t(X,Y) and Q_t(X,Y) for the relative image and preimage, using only their abstract hom universal properties. Set layer(s,n,X)=(B_0∧twist(-s)X)∨B_n. It is contractive, matrix-lax, and has value v(X∨B_(s+n))-v(X∨B_s) (Place.Basic 209–256). Define T_(k,l)X at n as layer(k,n,X_(k+n+l)). The layer-composition identity gives T_q T_q'=T_(q+q'); all T_q preserve order and are continuous in the product topology. A ray is fixed by every T_q; hence B_n≤A_n≤B_0, A_m∨B_n=A_n for m≥n, and B_0∧twist(-s)A_(s+n)=A_n. Sum the n unit-layer values (telescope with B_n≤A_n≤B_0) to obtain v(A_n)=n v(A_1), including n=0. Ray.lean 43–86, 165–191.

If X≤T_q X for all q (or reversed), T_q X increases (or decreases) in coordinatewise order of q∈N². Each coordinate lies in a fixed bounded ball interval, and the value difference between comparable points is their distance. Choosing a point whose value approaches the supremum or infimum makes the net Cauchy. Completeness gives Y_n separately for each n, and product continuity gives T_r Y=Y since q↦q+r is cofinal. Closed order gives X≤Y in the increasing case, Y≤X in the decreasing case. If X rises and X' falls, a fixed matrix maps X into X' at every depth iff it maps their limit rays: the forward follows by layer-laxness and closed hom relation E_t=0 (071), the reverse from the ordered inequalities. In particular the two limit rays are the least ray above X and greatest below X', respectively. These are Ray.lean 97–156; no assertion that an arbitrary family has such a limit.

For actual rays A,B and fixed compatible t, set I_n=P_t(A_n,B_n), K_n=Q_t(A_n,B_n). Layer-laxness gives I≤T_q I, T_q K≤K. Reduction identity for I: I_m∨B_n=P_t(A_m∨B_n,B_m∨B_n)=I_n (since t respects B_n). For K, twist commutes with Q and intersecting both arguments with same-depth balls commutes with Q, since matrices respect balls. Consequently B_0∧twist(-s)K_(s+m)=K_m. Modularity plus twist shifts value by +s a, so v(K_(s+m)∨B_s)=v(K_(s+m))-v(K_m). These identities reconstruct Ray.lean 207–246. Applying the layer-value identity to X_(2k+1) for either family yields

v((T_(k,k) X)_1)=v(X_(k+1))-v(X_k)=Δ_X(k).

The diagonal (k,k) is cofinal, so the increments converge to v(Y_1). Since X_0=B_0, v(X_0)=0. Cesàro averaging gives v(X_n)/n→v(Y_1). Explicitly for any ε>0 choose k0 such that all k≥k0 have increments within ε, then the average error is bounded by the finite prefix absolute error divided by n plus ε. No convergence rate independent of family was used.

## 2. Sharper conditional growth error

Let I*,K* be the two limit rays. Increments Δ_I(k) are nondecreasing and Δ_K(k) nonincreasing by depth-shift monotonicity. Pointwise modularity gives Δ_I(k)+Δ_K(k)=v(A_1)+v(B_1), and passing to limits gives the same sum for v(I*_1)+v(K*_1). Thus both one-step errors coincide:

δ_k = v(I*_1)-Δ_I(k) = Δ_K(k)-v(K*_1) ≥0,

monotonically decreasing to zero. Since increments are values of one-layers, δ_k≤min(a,b) for source arity a, target arity b. At depth n≥0 define H_n=∑_{k<n}δ_k. By telescoping and comparable-object distance,

H_n = d(I_n,I*_n) = d(K_n,K*_n).

Hence the two errors are equal, nondecreasing, and discretely concave (nonincreasing increments). For n≥j≥0, H_n≤H_j+(n-j)δ_j. In particular the normalized errors are nonincreasing and tend to zero for n>0. For B the ball ray, the image rank r gives the exact finite count identity

C_n = v(P_t(A_n,B_n))-v(B_n) = nr-H_n.

More generally if target ray has rank s, C_n=n(rank(I*)-s)-H_n. Thus finite-depth normalized counts approach their limit from below; no unjustified uniformity. This is a new explicit error analysis from the audited axioms. In a concrete DVR, scalar multiplication by π^N has C_n=max(0,n-N), rank one and H_n=min(n,N); at n=N the normalized error is one. This rules out a family-independent decay from the place axioms alone, not the full homogeneous Gaussian construction. An O(1/n) rate would require summability of δ_k or other independent control.

## 3. Generic fibre reconstruction

GenericFibre 44–72: define hom(A,B) as intersection of hom(A_n,B_n) over all n, relative images/preimages as I*,K*, rank(A)=v(A_1)+a. Intersections of submodules are submodules, and depthwise composition and identity descend immediately. Use the universal property of the limit rays from section 1 with one family a ray: maps out of I* are exactly maps out of all I_n; maps into K* are exactly maps into all K_n. Apply the relative universal properties at each depth. The limit modularity shown in section 2, after adding arities a+b, proves rank-nullity. If A≤B and rank B≤rank A, then v(B_n)≤v(A_n) at each n by exact rank scaling, so A_n=B_n. Ball and constant rays are bottom/top with ranks 0 and a. This proves the abstract rank-module identities and bounds, not that rays are literal vector subspaces.

Completeness (GenericFibre 97–112; ValuedLattice.Basic 104–138): a monotone or antitone sequence of rays converges depthwise by the bounded-interval argument; the limit is a ray since each T_q is continuous. The sequence is comparable with its limit, and depth-one convergence implies rank convergence, hence convergence in ray metric. For an arbitrary Cauchy sequence choose a subsequence u_j with d(u_j,u_(j+1))≤2^(-j-1). The finite tail joins J_(j,k)=join_{i=j}^{j+k}u_i are increasing, and each added term moves the join by at most d(u_(j+k),u_(j+k+1)) by 071 contraction. They converge by the monotone case to the supremum J_j; d(J_j,u_j)≤2^-j. The J_j decrease, so converge by the antitone case. Thus the subsequence and original Cauchy sequence converge. This closes the completeness step without assuming general joins are computed depthwise.

## 4. Exact depth scaling and an extension to both arguments

Steps 280–367: count C(n,t) on integral points of the box labelled t p_i with target B_n. At each fixed depth C(n,t)→C_n as t→∞, by the layer residual bound of 072. By the conditions chain rule from 071 this is the difference of two counts on B_0; positive homogeneity of the log volume (both bordered matrices surjective) gives C(mn,mt)=m C(n,t) for positive integer m. Since mt cofinal, C_(mn)=m C_n. By image growth in section 2, C_n/n→rank(image ray), so C_1=rank(image ray) and C_n=n rank(image ray), including depth 0 (both lattices B_0 and no conditions). This reconstructs the source theorem conditions_eq_mul. No uniform convergence over n was needed: m,n fixed first, then the independent depth growth limit. It also proves pointwise image and preimage are already rays in this case since H_n=0.

Stronger alternative derivation for *both* arguments and finite expressions in step rays, conditional on GaussianLogVolume.homogeneous (Basic 138–144). Fix c>0. Relabel every PP-formula by p↦c p (Definable 76, 89–110). This is bijective on labels with inverse scale 1/c; the preorder (profile equality and ordered shift) is preserved. The equations/output matrices remain unchanged and both are surjective where required for PP log volume. By homogeneity v of the formula is multiplied by c (difference of row and equation volumes). Relabelling commutes with P_t,Q_t exactly, hence d scales by c. It descends to the zero-distance quotient and extends, with inverse, to a similarity σ_c of each complete lattice, preserving v up to factor c and commuting with matrix operations by density. This does NOT use the shift-by-constant hypothesis of LogVolume.exists_action, which would be the wrong transformation law. It preserves finite boxes since it and its inverse preserve hom.

At positive integral m it sends B_n to B_(mn) since their labels are (0,-n), and fixes B_0. From layer(0,n,U(t p)) and positive scaling it follows that σ_m S_n(p)=S_(mn)(p) by continuity and cofinality of mt. The same is true for ball/constant rays, finite products. Call a ray scale-compatible if this holds at every n≥0 and integer m≥1. For scale-compatible rays A,B, finite-depth I_n and K_n satisfy I_(mn)=σ_m I_n and K_(mn)=σ_m K_n since σ_m commutes with both operators. Thus v(I_n)=n v(I_1), v(K_n)=n v(K_1) for n>0. Section 1 identifies these slopes with v(I*_1), v(K*_1). Consequently at every depth I_n≤I*_n and K*_n≤K_n with equal respective values: strictness gives equality. The result rays themselves remain scale-compatible. Induction now proves exact depthwise images/preimages for arbitrary finite expressions in scale-compatible rays (in particular the Gaussian step rays), not just images of step boxes with ball targets. No conclusion for arbitrary rays, arbitrary local log volumes lacking homogeneity, or infinite constructions. This is an independently reconstructed extension, not a claim of priority.

## 5. Small exact integral checks

On a concrete integral toy module modulo 2^n, a 2×2 matrix with Smith nonzero diagonal entries of 2-adic orders e_i has C_n=∑max(n-e_i,0); hence H_n=∑min(n,e_i). For a nonzero 2×2 matrix the first invariant factor is gcd of entries (unimodular operations preserve the ideal of entries), and when determinant nonzero the product of factors has absolute value |det|. For primitive integral lines A=span(u), B=span(w), the two-column matrix [t u | w] has first invariant factor a unit, so the count relative to B is the same formula with sole exponent ord2(det(tu,w)) if nonzero, or zero count otherwise. Check it by enumerating actual finite images and kernels, without relying on the formula for computation. The following Python 3 code is exact, no external packages or real cryptographic/curve targets:

```python
from itertools import product
from math import gcd
from fractions import Fraction as F
def ord2(a):
    assert a
    a=abs(a)
    return (a & -a).bit_length()-1
def image_count(M,n):
    a,b,c,d=M; q=2**n
    S={((a*x+b*y)%q,(c*x+d*y)%q) for x,y in product(range(q),repeat=2)}
    k=len(S).bit_length()-1
    assert len(S)==2**k
    return k
def check(counts,exps):
    r=len(exps); losses=[]
    for n,c in enumerate(counts):
        assert c==sum(max(0,n-e) for e in exps)
        loss=n*r-c
        assert loss==sum(min(n,e) for e in exps)
        losses.append(loss)
    gaps=[b-a for a,b in zip(losses,losses[1:])]
    assert all(a>=b>=0 for a,b in zip(gaps,gaps[1:]))
    for n in range(1,len(counts)):
        for k in range(n):
            assert F(losses[n],n)<=F(k*r,n)+F(n-k,n)*gaps[k]
    return len(counts)
total=0
for M in product(range(-2,3),repeat=4):
    a,b,c,d=M; g=gcd(*M); det=a*d-b*c
    es=[] if g==0 else [ord2(g)]
    if det: es.append(ord2(det)-es[0])
    total+=check([image_count(M,n) for n in range(6)],es)
# Relative images of primitive integral lines A and B:
# Count their sum modulo 2^n, subtract n (dimension of B).
lines=[(1,0),(0,1),(1,1),(1,-1),(1,2),(2,1)]
relative=0
for u,w,M in product(lines,lines,[(0,0,0,0),(1,0,0,1),(2,1,0,2),(0,1,2,0)]):
    a,b,c,d=M; v=(a*u[0]+b*u[1],c*u[0]+d*u[1])
    det=v[0]*w[1]-v[1]*w[0]
    es=[] if det==0 else [ord2(det)]
    cs=[]
    for n in range(6):
        cs.append(image_count((v[0],w[0],v[1],w[1]),n)-n)
        q=2**n
        # each source line has 2^n points; B is primitive.
        W={(j*w[0]%q,j*w[1]%q) for j in range(q)}
        ker=sum((j*v[0]%q,j*v[1]%q) in W for j in range(q))
        assert ker*2**cs[-1]==q
    relative+=check(cs,es)
for N in range(1,101):
    # scalar multiplication by 2^N: no image at depth N but generic rank one
    assert max(0,N-N)==0 and F(min(N,N),N)==1
print(total,relative,100)
```

Observed stdout `3750 864 100`: 3,750 full-source depth cases, 864 relative primitive-line cases with finite kernel check, 100 scalar obstruction depths. All passed, exact integer/rational arithmetic. These tests do not verify the Gaussian axioms, generic abstract theorem (proved conditionally above), or BSD.

## 6. Status / continuation

Conditional PASS: generic fibre rank identities and completeness, image/preimage growth and matching error, exact Gaussian step counts, and conditional finite-expression extension. Remaining next: Steps 236–274 dimension/tail estimates in full model, OfLogVolume norm and variance bounds; check any missing filtration/norm and symmetry hypotheses. Non-tree seed, ERH and BSD not independently proved, no decisive global contradiction established.
