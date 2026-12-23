# 071 — PP-formula modularity, completion and quantitative morphism defects

Study date: 2026-12-23 (America/Chicago). Continuation of audit 070; not a new BSD proof. Scope is abstract labelled matrices and a small exact finite-module check. No cryptographic targets. All conclusions are conditional on the previously audited log-volume axioms and appropriate label preorder; no assertion that those axioms furnish a concrete arithmetic module or witness the outstanding global estimates.

## Provenance and separation

The pre-2026-12-19 baseline is not modified. Classical context: G. Birkhoff, *Lattice Theory*, revised edition (1948), §6 Valuations, [historical scan](https://math.chapman.edu/~jipsen/summerschool/Birkhoff%201948%20Lattice%20Theory%20Revised%20Edition.pdf#page=92); isotone modular valuations motivate the distance used below. The direct proofs here do not require an extra lattice representation theorem. The later proof-claim dependency inspected is the fixed revision of lsernau/abc-lean below, not evidence that any global result has been independently verified.

- [src/New/Foundations/RankModule/Definable.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Definable.lean), blob a7a11d3da47fafcd8f1cf13d068e29ea4f062ed6.
- [src/New/Foundations/RankModule/LogVolume.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean), blob 8d54f33153eded9dd7b4344127fa8a630fd841dd.
- [src/New/Foundations/RankModule/Premodule.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Premodule.lean), blob 7f44f8585589b8b5219460fcb9fd3f4ae93447e0.
- [src/New/Foundations/RankModule/Completion.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Completion.lean), blob 3b692396920964ea70527d4279c1f853de86c09c.
- [src/New/Model/Gaussian/LogVolume/Realization.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Realization.lean), blob f186cda5c2c209c678fe6e7447acf94ae2914d17.
  
Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Lean executable unavailable; source-level reconstruction, not kernel verification.

## 1. PP-formula identities

Assume a commutative ring R, finite free coordinate modules, a nonempty preordered label set T, and a real LogVolume V on surjective labelled matrices satisfying block additivity, label-respecting column/row-operation inequality for equal row counts, and block-upper-triangular superadditivity (LogVolume definition and previous 070 slopes). A formula w=(k,p,a) has combined rows [k;p] surjective. Define v(w)=V([k;p],a)-V(k,a). A substitution θ from w to w' respects labels (θ_ji nonzero implies a_i≤a'_j); on kx=0 it satisfies k'θx=0 and p'θx=tp x. This defines a submodule of matrices t, with identity and composition: substitutions add, scale and compose, and label inequalities pass through any nonzero summand of a matrix product. No semantic realization is needed.

Write P_t(A,B) for the relative image and Q_t(A,B) for the relative preimage. For w,w' let H=diag(k,k'), S=[H;tp,p'], J=[S;p,0]. P has equations H and output (tp,p'); Q has equations S and output (p,0). Their stacked maps are onto: to prescribe J's coordinates choose x with (kx,px) prescribed, then x' with (k'x',p'x') prescribed after subtracting tp x. S is a projection of J. For P, restrict a substitution to (x,0) and (0,x'); conversely concatenate the substitutions. For Q, projections give 1 and -t, and the reverse stacks substitutions for s and -ts. These are exactly the two universal properties (Definable 42–110; LogVolume 75–133).

Kernel factor lemma (LogVolume 186–213): if M=V0 θ and W are onto with equal row count, θ respects the labels and ker M⊆ker W, lift each basis vector to obtain a right inverse u of M. Since x-uMx lies in ker M, W=WuM. The operation inequality applies with row map Wu. Thus volume of W is at most volume of V0; equality if θ=I and kernels coincide (apply both directions). Zero-row maps compare in both directions with zero substitutions; block additivity then forces their common volume to be zero.

Monotonicity (lines 230–251): a substitution θ for identity from w to w' gives D=diag(k,[k';p']), Q=[[I,0],[θ,I]], L=[[k,0],[p,p'],[0,k']]. Q respects labels and is invertible. DQ and L are onto (triangular surjectivity for L). If DQ(x,x')=0, then kx=0, k'θx=0, p'θx=px, so k'x'=0 and px+p'x'=0. Hence ker DQ⊆ker L; equal row counts are explicit. With common concatenated labels,
  
V([k;p])+V(k') ≤ V(L) ≤ V(D) = V(k)+V([k';p']).
  
Subtract to obtain v(w)≤v(w'). Surjectivity cannot be removed silently (e.g. multiplication by 2 on Z/4 is not onto and lacks a right inverse).

Modularity (lines 253–269): J is a row permutation/shear of diag([k;p],[k';p']); hence same kernel, labels and row count. Telescope V(S)-V(H)+V(J)-V(S)=v(w)+v(w'). Thus v(P_t(A,B))+v(Q_t(A,B))=v(A)+v(B) exactly, without asymptotic error. The plus sign in the equation of Q is harmless specifically because -t substitutions also exist.

## 2. Metric and completion

Use the preorder given by identity hom; mutual inclusion yields a lattice quotient by the universal properties, but zero pseudodistance may identify still more objects. Write joins and meets for t=I. For objects A,B,
  
d(A,B)=2v(A∨B)-v(A)-v(B)=v(A∨B)-v(A∧B).
  
It is nonnegative, symmetric, zero on the diagonal; triangle follows because (A∨B)∧(B∨C)≥B and (A∨B)∨(B∨C)≥A∨C, using modularity. Also |v(A)-v(B)|≤d(A,B). For arbitrary fixed t, P and Q are monotone in both inputs by the universal properties. Compare the join of each pair of outputs to the corresponding operation on (A∨A',B∨B'); apply the distance formula and cancel with modularity. This proves the joint estimate

d(P_t(A,B),P_t(A',B'))+d(Q_t(A,B),Q_t(A',B'))≤d(A,A')+d(B,B').

This is the source Premodule 201–270 with constant 1 for the sum metric. Separate out the zero-distance quotient and complete each arity. The two binary operations and value extend uniquely; convergence errors are bounded by input distances with no coefficient growth for fixed t. This does not quantify convergence uniformly over a changing matrix as an algebraic topology on matrices.

Define hom in the completion by P_t(X,Y)=Y. On the dense original objects, the following equalities hold up to mutual inclusion, hence also after passage to zero distance: P_s(P_t(X,Y),Z)=P_st(X,P_s(Y,Z)); P_t(X,P_t(X,Y))=P_t(X,Y); P_0(X,Y)=Y; and P_(as+bt)(X,P_s(X,P_t(X,Y)))=P_s(X,P_t(X,Y)). They all extend by continuity. These give composition and submodule closure. The universal property of P follows by composition with its two canonical maps in one direction, and associativity and hom absorption in the reverse direction. For Q its projections give the forward direction; the always-valid identity P_s(Z,Q_t(P_s(Z,X),P_ts(Z,Y)))=Q_t(P_s(Z,X),P_ts(Z,Y)) gives the reverse by substituting the two hypothesized hom equalities. Modularity extends by continuity and if X≤Y with vY≤vX then d(X,Y)=0, giving equality. This reconstructs the abstract valued-module completion (Completion 55–182). It is not a claim that actual subgroups of an ordinary module realize every completed object.

## 3. New quantitative lemma: approximate morphism defect

In the above completed valued module set E_t(A,B)=v(P_t(A,B))-v(B). By modularity it equals v(A)-v(Q_t(A,B)); since B≤P_t(A,B) it also equals d(P_t(A,B),B)≥0. In particular E=0 iff t is an exact hom. E is monotone in A and antitone in B. If A≤A', then the monotone Q gives E_t(A',B)-E_t(A,B)≤v(A')-v(A). If B≤B', monotone P gives E_t(A,B)-E_t(A,B')≤v(B')-v(B). Compare to joins and use the triangle inequality (or the joint contraction directly and the triangle inequality for distances): 

|E_t(A,B)-E_t(A',B')|≤d(A,A')+d(B,B').

For compatible s,t, associativity and monotonicity give P_st(A,C)≤P_s(P_t(A,B),C). Since P_s is 1-Lipschitz in the first argument and v is 1-Lipschitz,
  
E_st(A,C)≤E_t(A,B)+E_s(B,C).

For same-shaped s,t and a,b∈R, the absorption identity gives P_(as+bt)(A,B)≤P_s(A,P_t(A,B)). Subtract v(B), telescope and use antitonicity to get E_(as+bt)(A,B)≤E_s(A,B)+E_t(A,B). This gives explicit bounded propagation for finite compositions and linear combinations; no vanishing conclusion for sequences absent quantitative control of input defects/sums. These statements are independent deductions from the audited axioms, not conjectures or claims of novelty in the published literature.

## 4. Realization bridge

LogVolume 280–377 and Gaussian Realization 58–170. The no-equation identity formula realizes a box of one-coordinate generators: coordinate projections and stacked substitutions give the product universal property. Its volume is V(I); P_t of two boxes has volume V([t|I], concatenated labels), since the equations have zero rows and the output is onto. For the Gaussian label family the identity normalization gives sum of shifts. Relabelling by (c,g) (uniform translation plus profile symmetry) raises the raw volume by c per row by the source's raise and invariance properties. Therefore PP volume gains c times the fixed output arity. It preserves both formula operations and d exactly, and extends uniquely by density to the complete arity. Monoid law follows by density. Translation is invertible; a symmetry monoid element need only be an isometric embedding unless invertibility is given. In particular twist s lowers shifts by s and the base box of arity n has twisted volume -ns. The one-profile generator U(x,beta) is monotone in beta, with distance exactly |beta-gamma|. Conditions in Realization 153–170 are E_t and (for successive restrictions) telescope: v(X)-v(Q_t(X,B)) is exactly the count of conditions as a real volume difference, not necessarily an integer. The subsequent fixed-frame lattice geometry is not verified here.

## 5. Exact finite reproducibility check

Enumerate all additive subgroups of (Z/4)^2 by successively adjoining cyclic subgroups generated by each of the 16 elements. All are Z/4-submodules. v=log2(cardinality) is an exact integer. Enumerate all 256 matrices for modularity, then the five listed matrices for joint contraction, defect Lipschitz, composition and linear combination. No floating-point approximations, random samples, real cryptographic data, real curve or target. Run Python 3 standard library only:

```python
from itertools import product
from functools import lru_cache
V=list(product(range(4),repeat=2))
def add(x,y): return tuple((a+b)%4 for a,b in zip(x,y))
def sm(t,x): return tuple(sum(t[2*i+j]*x[j] for j in range(2))%4 for i in range(2))
def mm(s,t): return tuple(sum(s[2*i+k]*t[2*k+j] for k in range(2))%4 for i in range(2) for j in range(2))
def join(A,B): return frozenset(add(x,y) for x in A for y in B)
L={frozenset([(0,0)])}
for x in V:
    C=frozenset(tuple(k*a%4 for a in x) for k in range(4))
    L |= {join(A,C) for A in L}
L=sorted(L,key=lambda A:(len(A),sorted(A)))
n=len(L)
idx={A:i for i,A in enumerate(L)}
v=[len(A).bit_length()-1 for A in L]
assert all(2**w==len(A) for A,w in zip(L,v))
d=[[2*v[idx[join(A,B)]]-v[i]-v[j] for j,B in enumerate(L)] for i,A in enumerate(L)]
@lru_cache(None)
def pq(t):
    P=[]; Q=[]; E=[]
    for i,A in enumerate(L):
        pp=[]; qq=[]; ee=[]
        for j,B in enumerate(L):
            p=idx[join(frozenset(sm(t,x) for x in A),B)]
            q=idx[frozenset(x for x in A if sm(t,x) in B)]
            pp.append(p); qq.append(q); ee.append(v[p]-v[j])
            assert v[p]+v[q]==v[i]+v[j]
        P.append(pp); Q.append(qq); E.append(ee)
    return P,Q,E
Ts=list(product(range(4),repeat=4))
for t in Ts: pq(t)
S=[(0,0,0,0),(1,0,0,1),(2,0,0,1),(1,1,0,1),(0,1,2,0)]
for t in S:
    P,Q,E=pq(t)
    for i,j,k,l in product(range(n),repeat=4):
        z=d[i][k]+d[j][l]
        assert d[P[i][j]][P[k][l]]+d[Q[i][j]][Q[k][l]]<=z
        assert abs(E[i][j]-E[k][l])<=z
for s,t in product(S,repeat=2):
    Es=pq(s)[2]; Et=pq(t)[2]; Est=pq(mm(s,t))[2]
    for i,j,k in product(range(n),repeat=3):
        assert Est[i][k]<=Et[i][j]+Es[j][k]
    for a,b in product(range(4),repeat=2):
        U=pq(tuple((a*x+b*y)%4 for x,y in zip(s,t)))[2]
        for i,j in product(range(n),repeat=2):
            assert U[i][j]<=Es[i][j]+Et[i][j]
print(n,len(Ts)*n**2,len(S)*n**4,len(S)**2*n**3,len(S)**2*16*n**2)
```

Observed stdout: `15 57600 253125 84375 90000`. Thus 57,600 modular equalities, 253,125 joint contraction and defect Lipschitz comparisons each, 84,375 composition and 90,000 linear-combination inequalities passed. These finite tests are sanity checks only, not proof of the abstract case (proved above) or a BSD conclusion.

## 6. Status and next bounded obligation

Conditional PASS: labelled formula monotonocity/modularity, abstract metric construction, completion, basic realization bridge and defect propagation. No unresolved gap identified within these abstract deductions. Remain: fixed-frame geometry and quantitative residual comparisons in Realization after line 175; then subsequent analytic/height and arithmetic implications. Prior unresolved non-tree seed, ERH and BSD remain unestablished. No decisive global gap is asserted.
