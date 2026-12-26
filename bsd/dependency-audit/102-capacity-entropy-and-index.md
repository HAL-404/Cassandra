# 102 — Entropy-sharp capacity rows, finite local index, and reduction boundary

Date 2026-12-26 (Central). Continuing 101 at main d29b9fcafd1348ba6622282361c863c9b737ee56. **Independent finite-rank algebra and improved conditional capacity bound.** Private repository confirmed; no kernel certificate or verification of BSD.

## Provenance
Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log b3196fa021cd1ef9a42d2c4e1bb5ff48a4a35296, audit 101 blob 4e5b046367221c28f21e83c9d7de6d034033f6e3. Public candidate lsernau/abc-lean pinned 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [Pencil/Capacity.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean), f867a7dc02e044ed7b976bf6d3987c235ea721b8, 114–159 triangular chart and Hermite interpolation; 171–215 coordinate lines; 243–337 jet slope and imposed conditions; 369–412 marked-node degree estimate; 443–503 capacity.
- [Adelic/Degree/SlopeInequality.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Degree/SlopeInequality.lean), 0146037b5fe51351c84eeefef6e9c36d11175cd8, 61–129 presentation degree and summability; 145–223 local-to-global assembly; 235–254 denominator expansion; 317–337 box sup/scale; 428–451 slope_inequality.
- Adelic/LocalPairing.lean 926b05635d2c5bfcea4954957f8795eab00a00fb, 81–104 row inequality.
- Adelic/Defs.lean e0d617df2596025294078d3ff1f53dca724eaff9, model fields; Lattices/BuiltFrom.lean d9d8970a25e897af486abedf84cbb2bedb23c613; Lattices/Defs.lean 4cce0e493af1e9004fef92f9004345e356a9a402.
- [Foundations/Place/Pairing.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean), a8c1e6e6702cdf6beac4515db7f42cd6152d02f8, 173–255 reesHom; 287–313 index and pairing limits; 332–402 local index supermodularity.
- Historical source named in Pairing: Christophe Cornut, *On Harder-Narasimhan filtrations and their compatibility with tensor products*, Confluentes Math. 10(2), 2018, pp. 3–49, DOI [10.5802/cml.49](https://doi.org/10.5802/cml.49), [journal text](https://www.numdam.org/item/10.5802/cml.49.pdf), §§5.2.3, 5.2.12–14 (Busemann pairing of splittable norms and filtrations, and concavity; finite-dimensional context). Checked that Theorem 5.8 imposes a separable residue extension for its tensor compatibility conclusion. These results do not establish the candidate's abstract reduction tower or its indices; no use of Theorem 5.8 as such. Historical baseline files unchanged.
- Uploaded BSD manuscript SHA256 unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read Definition 3.79 and discussion near printed pp. 100–101 (degree envelope via legal maximizing paths on a quotient, independence of presentation by delayed recipes). This degree is not automatically the candidate's box supremum; applicability requires an independently established bridge.

## 1. Local index inequality: independent ordinary DVR proof

Let O be a DVR, F its fraction field, W finite-dimensional. For two commensurable full lattices L,P of the same F-space define j(L,P)=ord(det P)-ord(det L) with determinants computed relative to any common F-basis; equivalently signed lengths via a common sublattice. It is positive when P⊆L, and agrees with the unnormalized degree change plus presentation index in the source's finite-rank interpretation. Normalize by dim W when using normalized ranks. This signed relative index is additive in a pair of short exact sequences of lattices in the same F-vector exact sequence: choose a basis of the kernel lattice and lifts of a basis of the image lattice. The determinant is the product of the two determinants, and the common reference basis cancels. No inclusions between L and P needed.

Let A,B be finite-dimensional source spaces with full integral lattices A0,B0, matrices p,q to spaces S=pA,T=qB. Let P=pA0, Q=qB0. On S,T let L_S=S∩E, L_T=T∩F_lattice, with full ambient lattices E,F_lattice in source and range. Assume t L_S⊆F_lattice. Define Z=S∩t^{-1}T, V=tS+T; L_Z=Z∩E, L_V=V∩F_lattice. The image of the kernel of (t p,q) on A0⊕B0 under (p,0) is P_Z=P∩t^{-1}Q: a pair satisfying tP+Q=0 lifts to the kernel, including its sign. The presentation image of V is P_V=tP+Q. Both are full lattices in their vector spaces (intersection of full lattices in the common subspace, and image of full lattice). Put M=tL_S+L_T⊆L_V. Then
 0→L_Z→L_S⊕L_T→M→0,
 0→P_Z→P⊕Q→P_V→0
are exact, with injections z↦(z,-tz). Consequently
 j(L_S,P)+j(L_T,Q)=j(L_Z,P_Z)+j(M,P_V)
 ≤j(L_Z,P_Z)+j(L_V,P_V).
This proves the local inequality in ordinary finite rank using only integral lattice inclusion, not an ultrafilter. Equality holds when M=L_V. The source's presentation correction is necessary: take S=span(e1), T=span(e1+πe2), E=F_lattice=π^-1 Oe1+Oe2, identity t, original lattice O². Each line gains length 1, sum gains 1, intersection zero; the index of the sum of the original two line lattices in O² is 1. Without that index the inequality is false (2≤1).

## 2. Explicit obstruction to weakening abstract reesHom

Source Pairing 165–175 defines reesHom by *every* reduction level n and filtration step, not only actual lattice inclusion. This matters even for ordinary finite rank. Take W=F², S=span(e1+πe2), E=Oe1+π²Oe2, F_lattice=π Oe1+Oe2, t=id. Then S∩E=πO(e1+πe2)⊂F_lattice. At level n=1 and step a=-1 (the source's lattice image of π^(n+a)E∩O²), the reduction of S and the E-step both equal the first coordinate line, while the F_lattice-step is the second line. Thus t does not satisfy reesHom. This is a counterexample to the *converse* of the source's intended lattice-inclusion implication, not to its theorem. It prevents using audit 101's finite-rank proof alone as evidence of abstract reesHom.

The left-inverse transport in Pairing 201–213 can instead be reconstructed abstractly given its stated reduction axioms: if gi=1 and r i satisfies reesHom on S, for a reduced vector v in the reduction of i S, the lax matrix-image law puts g v in the reduction of S and (r-rig)v=0, because (r-rig)i=0. Integral g preserves all same-Rees steps by the power law. Applying r i to g v gives the required step inclusion for r v. This uses exact integrality of g, not just a rational inverse. For scalar shifts (218–255), the argument is conditional on the adic step-raising law, the reduction of generic matrix inclusions and the cone-add step inclusion: move π^e on the adic component, keep the reduced flag component, then add jumps. The source has these as separate laws, not consequences of actual lattice inclusion.

Source local supermodularity at 332–402: at each n the two presentation-image reductions have meet C_n and join I_r,n by matrix identities. It does not replace C_n by the image of the generic kernel without justification. Its generic-kernel reduction is contained in the modular kernel, and the latter's normalized excess dimension times n is bounded by index(r,D); mapping and triangle inequality give n dist(C_n, red_n Z_image)≤index(r,D)+index(u,Z). With finite indices (the model's η_infKer_add_le supplies bounds on truncated indices), the Cesàro index limit and the source's tendsto_ofTower_indicator transport this defect into degree change. The diverging mean adic jump cancels by dim Z+dim V=dim S+dim T. This explains the role of the source finite-index and reduction transport premises. The tower limit lemma itself and existence of a tower satisfying all reduction axioms remain unverified; no blanket transfer from O².

At global level, given the local inequality and the uniform truncated-index bound, nonnegative weighted indices have uniformly bounded finite sums, hence converge absolutely; adding finitely many pairing corrections is legitimate. Presentation η terms cancel by direct sum additivity and exact kernel identities. The denominator mismatch term is (log q'-log q)(dim V-dim T). The source's expansion law uses product formula divisibility to increase both denominators without losing degree. If the fitting presentation sets are nonempty and bounded above as in source, choosing ε-maximizers independently and expanding to common denominators proves the box slope inequality, then letting ε→0. This is a conditional reconstruction, not an independently constructed Gaussian/adelic model.

## 3. Exact Hermite and triangular chart algebra

For E≥1, homogeneous binary forms of degree E−1 have dimension E over a field. At distinct projective points, impose m_v successive jets, Σ m_v≤E. Vanishing at each point to order m_v is divisibility by its linear form to that power. The distinct linear forms are pairwise nonassociated primes in the polynomial ring; their product to these powers divides a form precisely when all individual divisibilities hold. The kernel dimension is E−Σ m_v (zero when equality). Rank-nullity proves surjectivity onto the joint jets; tensor with a vector space handles vector-valued sections. An integral or uniform size bound for the inverse is *not* required here and does not follow.

For a chart with local parameter l(Z)=l_1 Z+..., local unit m(Z)=m_0+..., and common factor V(Z)=V_0+..., with l_1,m_0,V_0 nonzero, the transformed nth coefficient for any form is a linear combination of jets J_j:
 [Z^n] F(chart)/V = Σ_{j≤n} [Z^n](l^j m^(E−1−j)/V) J_j.
The diagonal coefficient for j=n is l_1^n m_0^(E−1−n)/V_0, nonzero. Thus if lower jets on S already land in U, the chart row and the original nth jet yield identical image modulo U and identical inverse image of U. This proves the algebraic portions of Capacity 114–159, 251–258. From the stated power-series weighted size bound, each row coefficient is ≤exp(w_k+β)r^-n. Box radii exp(-w_k)/E give row norm ≤exp(β-n log r), with no extra rounding or coefficient count. Surjectivity when adding the next marked condition follows from Hermite with all previously imposed jets zero. Nested U_v,j is essential for the lower-jet hypothesis.

## 4. Entropy-optimal row error (new conditional lemma)

Assume the actual source box slope law, exact common-radius scaling D_c(U)=D_0(U)+c dim U, normalized dim W=1, and the required Rees maps. For a one-row matrix of norm ≤exp b on the source box, set U target subspace, V=tS+U, Z=S∩t^-1 U, u=dim U, v=dim V, 0≤u≤v≤1. For any r>0 give U log radius b+log r and V log radius b+log(1+r). The admissible radius inequality is exp b+exp b r≤exp b(1+r), equality. Applying slope and undoing the two scalings yields
 D(S)+χ(U)≤D(Z)+χ(V)+b(v-u)+v log(1+r)-u log r.
If 0<u<v, the derivative in r is ((v-u)r-u)/(r(1+r)), hence the exact minimum at r=u/(v-u). If u=0, take r→0; if u=v>0 take r→∞; if v=0 the error is identically zero. The inequality holds for every r, so take the infimum, without any limit of subspaces or models. The optimal extra error
 e(u,v)=v log v-u log u-(v-u)log(v-u)=v h(u/v)≤v log 2≤log 2
with 0 log 0:=0 and h(p)=-p log p-(1-p)log(1-p). This improves the source +1 in LocalPairing.slope_inequality_row. It is zero for U=0, or U=V, or V=0. For 0<u<v, h reaches its maximum log2 at u=v/2, by differentiation. This is optimal within this scalar choice of radii; it does not claim the actual degree inequality is sharp. No extra assumptions beyond the source slope and scaling laws.

## 5. Eliminate the coordinate-line loss and sharpen node/capacity budget

Given finite coordinate set I, source Capacity 171–215 inserts coordinate lines, losing 1 each. Under the same slope law let 0<δ<1, S_J the subspace supported on J, and give it log radii l_k on J and l_k+log δ off J. When inserting k∉J, give the incoming line log radius l_k+log(1−δ). The complement map has zero preimage of S_J, sum S_(J∪k); all rows meet the radius inequality, at k by δ+(1−δ)=1, elsewhere equality. Identity-coordinate injection preserves the same Rees lattice steps. Exact scaling on the incoming line shows inductively
 D_l(W^I)≥Σ_k(χ(W)+l_k+log(1−δ)).
The left side is independent of δ, so δ→0 gives D_l(W^I)≥Σ_k(χ(W)+l_k), with **no** per-coordinate loss. This does not require allowing zero radii.

Use E=Σ(a_v+R_v)>0, m_v=a_v+R_v, l_k=−w_k−log E, and χ for the radius-one degree with θ-local lattice. As in Capacity, when adding a jet U_v,j=z_v.step(a_v−j), the row image plus U_v,j is all W, so v=1. Use the optimal error e(dim U_v,j,1)=h(dim U_v,j). All earlier jet constraints remain in their nested steps (§3); slope permits each insertion in arbitrary marked-node order, within each node increasing j. Telescoping gives
 D'(top)+Σ gain(v,j)≤D'(Γ_E)+E χ(W)+Σ h(dim U_v,j)
where gain=χ(U_v,j)−(a_v−j−1/2)log r_v·(1−dim U_v,j). The exact coordinate bound gives D'(top)≥Eχ(W)−Σ w_k−E log E. The half-integer degree-step identity and rate sum from Capacity 399–408 (audit 101) give Σ gain=ρ degW−Σ nodeTerm_v. Therefore
 ρ degW−D'(Γ_E)≤Σ nodeTerm_v + Σ w_k + E log E + Σ h(dim U_v,j).
This is the source sub_adelicDeg_sections_le with E(2+log E) replaced by E log E+Σ h. At the unmarked target row of capacity_bound the image is the required step V_e while U=0, so §4 eliminates its +1 for all E rows. Its degree sum/cancellation is unchanged. Thus the final capacity error E(3+log E) is replaced by E log E+Σ h(dim U_v,j)≤E log(2E). In the source Law monomial case E=2ρ≥2 and σ=(2ρ−1)(k+1), the capacity component of audit 101 sharpens to
 2ρ σ + 2ρ log(4ρ)
or use exact entropy instead. This reduces the prior bound by at least 2ρ(3−log2). Other terms (collision and shift) stay unchanged. For E=0 handle the zero case directly. All bounds hold uniformly in the far denominator after accepting the stated source degree, Rees, and rank laws; no new unconditional model implication.

## 6. Exact reproducibility

Tests in ordinary small arithmetic only (no cryptographic targets). Signed index examples use two distinct lines (1,c),(1,d) and diagonal modified lattice π^A O×π^B O; valuation threshold h(c)=max(A,B−ord c), h(0)=A. The inequality for their presentation is −h(c)−h(d)≤−A−B+ord(c−d). The reduction obstruction is tested for four primes. Entropy optimization with rational rank u=a/N, v=b/N is tested in exponentiated form exactly, no log arithmetic. Triangular chart test checks orders and diagonal coefficients in nontrivial power-series coordinates.

```python
from itertools import product
from math import gcd
def v(a,p):
 a=abs(a);assert a
 n=0
 while a%p==0:a//=p;n+=1
 return n
idx=0
for p,A,B,c,d in product((2,3,5),range(-3,4),range(-3,4),range(-8,9),range(-8,9)):
 if c>=d:continue
 def threshold(c):return max(A,B-v(c,p)) if c else A
 h=threshold(c);j=threshold(d)
 assert -h-j<=-A-B+v(d-c,p)
 idx+=1
# A finite quotient counterexample: S=(1,p), E=diag(1,p^2), F=diag(p,1).
for p in (2,3,5,7):
 assert max(0,2-v(p,p))==1
 S={(a%p,(a*p)%p) for a in range(p)}
 E={(a,0) for a in range(p)}
 F={(0,b) for b in range(p)}
 assert (1,0) in S&E and (1,0) not in F
# Entropy bound and exact optimizer in rational ranks a/N <= b/N:
# after exponentiating by N, min ratio = b^b/(a^a*(b-a)^(b-a)).
from fractions import Fraction as Q
ent=0
for b in range(1,61):
 for a in range(1,b):
  r=Q(a,b-a)
  M=(1+r)**b/r**a
  assert M==Q(b**b,a**a*(b-a)**(b-a))
  assert M<=2**b
  for s in (r/2,2*r,Q(1)):
   assert (1+s)**b/s**a>=M
  ent+=1
# triangular chart coefficient rows at a projective point:
# local parameter l=2Z+3Z², local unit m=1-Z, common factor V=1+Z.
def mul(a,b,N):
 out=[0]*N
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   if i+j<N:out[i+j]+=x*y
 return out
def P(a,k,N):
 out=[1]+[0]*(N-1)
 for _ in range(k):out=mul(out,a,N)
 return out
tri=0
for E in range(1,13):
 Vinv=[(-1)**j for j in range(E)]
 for j in range(E):
  t=mul(mul(P([0,2,3],j,E),P([1,-1],E-1-j,E),E),Vinv,E)
  assert t[:j]==[0]*j and t[j]==2**j
  tri+=1
print('local signed index inequalities',idx,'finite reduction counterexamples',4)
print('entropy optimizers',ent,'triangular chart columns',tri)
```
Output:
```
local signed index inequalities 19992 finite reduction counterexamples 4
entropy optimizers 1770 triangular chart columns 78
```

## Next
The node-degree and capacity assembly are now reconstructed conditionally. Audit the independent-noise height consumer and the source tower transport lemma tendsto_ofTower_indicator as a specific outstanding local dependency (if not already settled in prior logs). Gaussian model existence, invariant mean, manuscript-model bridge, non-tree seed, ERH and BSD remain independently unestablished. Lean/lake absent; no kernel run. No decisive global gap proved.
