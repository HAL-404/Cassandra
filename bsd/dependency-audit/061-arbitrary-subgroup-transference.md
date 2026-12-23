# Audit 061 — arbitrary-subgroup transference, first minima and bounded congruences
2026-12-23 | continuation of 060, closes mathematical obligation retained in 041 at paper-proof level. No Lean kernel certificate or BSD proof.

## Sources

New-claim source repository lsernau/abc-lean, pin 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [Transference.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/GeometryOfNumbers/Transference.lean), blob 4c21c3ab7909829afd21e754e3ffb09ac0c17550, 50–84, 89–157, 163–182, 195–227, 232–239, 247–291.
- [Minkowski.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/GeometryOfNumbers/Minkowski.lean), blob 8a6ee29352e8ca226c9b7ed88e9577dcd363ffea, 30–142.
- Earlier audit 041 checks ThinCycles.lean 226–257 application hypotheses and term budget; we now prove the geometric theorem rather than merely cite it.
Historical (pre-Dec-19-2026) dependency: MIT 18.225, Fall 2023, [Lecture 22–25, §7.9, Theorem 7.9.7](https://live.ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec22-25.pdf#page=21): Minkowski first convex body theorem, full-dimensional lattice, centrally symmetric convex body, strict volume >2^r covolume. The proof uses Blichfeldt; consistent with UCSD FA25 CSE206A [Lecture 2, Corollary 8](https://cseweb.ucsd.edu/classes/fa25/cse206A-a/Lec2-Minkowski.pdf#page=7). Neither textbook theorem directly addresses arbitrary nonclosed subgroups, which is handled below. No baseline file changes. Upload SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

## 1. Discrete subgroup and first minima: independent reconstruction

For a nonzero subgroup L of a finite-dimensional real Euclidean space, suppose every nonzero element has length≥δ>0. Distinct elements have separation≥δ, so a bounded subset contains finitely many elements (compactness or finite cover by balls of radius δ/3). Let U=span_R L, r=dim U≥1; choose r real-linearly independent members b_i of L, with Λ0 their integer span. Every L element is congruent mod Λ0 to an element in the bounded half-open fundamental parallelepiped of b_i by subtracting integer floors of coordinates. Thus L/Λ0 is finite of order h, and hL⊂Λ0. Consequently in real basis coordinates L is a subgroup of (1/h)Z^r containing Z^r, hence free of rank r. For completeness, subgroups of Z^r are free by induction: project onto first coordinate of subgroup, image dZ; if d>0 choose one preimage of d and subtract its multiples, splitting off one cyclic summand, while if image zero only kernel remains; induct on r−1. Containment of Z^r forces rank r. A Z-basis of L spans U over R and has r members, so is a real basis of U. This establishes full lattice structure **in its span**, not ambient full rank. The dual Λ* in U has basis matrix M^(−T) for basis matrix M in orthonormal coordinates, and covolume det(Λ*)=1/det(Λ).

Elementary first-minima bound: for a full-rank lattice Λ in R^r with covolume Δ>0 and bounded measurable S of volume >Δ, fold S into one half-open fundamental parallelepiped P. The integral over P of the number of translates x+λ lying in S equals vol(S)>vol(P); hence some x has at least two such translates and their difference is a nonzero lattice vector. (There are only finitely many relevant translates since S bounded.) Apply to half of the open cube with side length 2t/√r, t>√r Δ^(1/r), whose volume is >(2^r)Δ before halving. Difference lies in the open original cube and thus has Euclidean norm <t. The minimum nonzero lattice length λ1 exists by discreteness and compactness, so λ1(Λ)≤√r Δ^(1/r). Apply again to dual to get λ1(Λ)λ1(Λ*)≤r. No algorithm, no target, no appeal to cryptographic applications.

This also verifies the precise matrix dependency: for positive definite real symmetric A=M^T M, if x^T A x≥1/c for every nonzero integer x then λ1(M Z^r)²≥1/c. The bound gives det(A)=det(M)^2≥(cr)^(−r). For positive *semidefinite* A replace by A+εI, which obeys same lower bound and is definite for ε>0. Continuity of determinant gives the bound for A at ε→0, hence it is actually positive definite. This proves Minkowski.lean 73–120 mathematically. If c c' r²<1 and inverse form also satisfied lower bound 1/c', multiplying determinant inequalities gives 1≤(c c' r²)^r<1. Thus inverse has nonzero integer x with c' x^T A^(−1)x<1. Divide its entries by their positive gcd to make primitive, decreasing the nonnegative form value; Bézout gives integer u with x·u=1. This proves the primitive-vector claim 126–142, including strict inequality.

For nontrivial L in ambient dimension m, let ρ>0 and suppose λ1(L)≥mρ (the source uses 2mρ). Using r≤m and dual in U, choose a shortest nonzero dual vector a; ‖a‖≤r/(mρ)≤1/ρ. Shortest dual is primitive in its integer coordinate vector (otherwise divide by gcd to shorten), hence some v∈L has ⟨a,v⟩=1. All ⟨a,L⟩ integral by definition. This verifies Transference 50–84 under a **weaker** threshold mρ, without assuming all of E is spanned by L. Under source's 2mρ threshold the norm bound even becomes 1/(2ρ). The original theorem follows.

## 2. Arbitrary subgroup effective Kronecker: exact induction and sharper radius

Define L†={a∈E: ⟨a,z⟩∈Z for every z∈L}, not necessarily discrete. Suppose dim E=m, ρ>0 and for all a∈L† with ρ‖a‖≤m, ⟨a,y⟩∈Z. Claim:
  ∃z∈L, ‖y−z‖ ≤ B_m := (ρ/2) sqrt(∑_{j=1}^m j²).
This is stronger than source m²ρ. Proof by induction on m, **no closure or density assumption on L**.

m=0: E={0}, z=0. m≥1 and L={0}: if y≠0 and ‖y‖≥ρ/(2m), a=y/(2‖y‖²) satisfies ρ‖a‖≤m but ⟨a,y⟩=1/2, contradiction. Thus z=0 works since ρ/(2m)≤B_m (also trivial for y=0).

General projection for a,v with ⟨a,v⟩=1: p(x)=x−⟨a,x⟩v maps onto a⊥ and has kernel Rv; for c∈a⊥, ⟨c,p(x)⟩=⟨c−⟨c,v⟩a,x⟩. The induction will be applied to subgroup p(L) inside a⊥, dimension m−1, same ρ; this can be nondiscrete regardless of discreteness of L. A projected representative p(z) lifts to an actual z∈L by definition.

Case short member: some v∈L∖{0} with ‖v‖<mρ. Set a=v/‖v‖², so p orthogonal projection to v⊥. Any c∈v⊥ annihilating p(L) integrally with ρ‖c‖≤m−1 also pairs integrally with L, and hence y, and therefore p(y). All induction hypotheses hold. Obtain z∈L with length ‖p(y−z)‖≤B_(m−1). Let t=⟨a,y−z⟩, k any nearest integer. Then z'=z+k v∈L. Orthogonality gives
  ‖y−z'‖²=‖p(y−z)‖²+(t−k)²‖v‖²
             ≤B_(m−1)² + m²ρ²/4=B_m².
This strengthens source's triangle inequality by Pythagoras.

Case long: no short nonzero member, so §1 gives a∈L†, v∈L with ⟨a,v⟩=1 and ρ‖a‖≤1; thus ⟨a,y⟩ integral as m≥1. For c∈a⊥ satisfying ρ‖c‖≤m−1 and integral pairing with p(L), define t=⟨c,v⟩, k=round(t), d=c−(t−k)a. Its pairings with L differ from those of adjoint c−ta by integer multiples of ⟨a,L⟩, so d∈L†. Bound ρ‖d‖≤m−1+1/2≤m. Hence ⟨d,y⟩ integral; subtract k⟨a,y⟩ to obtain ⟨c,p(y)⟩ integral. The induction applies even though p is oblique; its norm is **not** assumed bounded. Obtain z∈L with ‖p(y−z)‖≤B_(m−1). The number ℓ=⟨a,y−z⟩ is integral, so z'=z+ℓ v∈L gives y−z'=p(y−z), with length≤B_(m−1)≤B_m. Done.

Since sum j²≤m³, B_m≤ρ m^(3/2)/2≤m²ρ for m≥1, proving exactly the required source result 89–157 and a sharper universal bound. All boundary cases covered; equality in the threshold belongs to the long case. One-dimensional near-sharp family: L=a Z, 0<a<ρ, y=a/2. The smallest nonzero dual norm 1/a>1/ρ makes short condition vacuous except zero; distance=a/2, approaching ρ/2. Thus no smaller universal constant than 1/2 in dimension 1. No sharpness claim in other dimensions.

## 3. Coordinate, torus and algebraic generation interfaces

For n>0 and R>0, assume integral pairings at y for every c∈H† with |c_i|≤R; Euclidean norm≤R implies coordinate bounds. Apply §2 with ρ=n/R, m=n to get a genuine h∈H satisfying
  ‖y−h‖∞≤(n/(2R)) sqrt(∑_{j=1}^n j²)≤n³/R.
For n=0 both sides zero. This proves 195–210. If H contains Z^n, pair each dual c with e_i to see c_i integral, so it suffices to test integer c (219–227). If the condition holds without size bound, for each ε>0 take R large enough that n³/R<ε to put y in closure (232–239). Do not infer y∈H, e.g. H=Q⊂R has dual {0}, y=√2 satisfies conditions but does not lie in H. Finite R still yields an actual nearby member.

For source 163–182, let f:G→E be additive, dim m≤D with D,R>0, all short integral duals (norm≤R) annihilate fg exactly. Then for any real t the same duals pair integrally (indeed zero) with t fg. Setting ρ=D/R in §2 gives dist(t fg,f(G))≤C=D³/R, and specifically actual representatives with that bound. This proves algebraic subgroup membership without an extra topology theorem: choose integer N≥1 with ‖fg‖/N≤C (if fg=0, g itself is short). At points j/N choose h_j∈G with ‖f h_j−(j/N)fg‖≤C, endpoints h0=0,hN=g exactly. Then each f(h_j−h_(j−1)) has norm≤2C+‖fg‖/N≤3C. Sum differences in G gives g; thus g belongs to **algebraic** subgroup generated by such elements. No topological-closure/finite-generation confusion. This checks the Macbeath interface by elementary finite subdivision. With m>0 one could likewise use the sharper positive C'=(D/(2R))sqrt(∑_{j=1}^m j²) in place of C. For m=0 f=0 and g already short.

## 4. Bounded-error integer congruence

Under source 247–249, let n=|X|, q>0, integer rows R_j and integer S, and assume every integral c with |c_i|≤q and c·R_j=0 for all j has c·S=0. Put H=span_R{R_j}+Z^n, target S/q. H† consists of integer vectors orthogonal to every R_j: integrality against standard basis gives integer coordinates; integrality against all real multiples forces c·R_j=0 (otherwise scale to 1/2). Conversely these conditions suffice. Hence every short integral dual pairs with target by zero. By §3 choose real g_j and integer Z so that
  ‖S/q−∑g_j R_j−Z‖∞ ≤ (n/(2q))sqrt(∑ j²).
Multiply q and round qg_j to nearest integer k_j. Coordinatewise triangle inequality gives
  |S_x−∑k_j R_(j,x)−q Z_x| ≤ (n/2)sqrt(∑_{i=1}^n i²)+(1/2)∑_j |R_(j,x)|.
This is at most n³+∑|R_(j,x)|, precisely original 255–291, with a tighter half-unit rounding term and uniform improved radius. Because LHS integer one may floor real upper bound. Handles empty row index, n=0, and positive q including one. No conclusion of exact congruence unless this bound is sufficiently small; no numerical approximant constructed for candidate's crossing instance. Audit 041's use of original bound and orthogonality condition is now justified mathematically by this proof; no source constants changed, and the other hypotheses of 041 are retained.

## 5. Bounded reproduction, exact rational arithmetic

Tests axis subgroups (including proper dense Q with rational test targets), oblique adjoint/rounding identities, orthogonal squared norm, one-dimensional sharpness family, and coefficient rounding. Not experiments on real systems or general lattices, and not a replacement for the foregoing proof.
```python
from fractions import Fraction as F
from itertools import product
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm2(a): return dot(a,a)
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(k,a): return tuple(k*x for x in a)
def integ(x): return x.denominator==1
# Axis model: group is zero, Q, R or a*Z. All tested targets rational.
opts=[('0',0),('Q',0),('R',0),('Z',F(1,4)),('Z',F(1)),('Z',F(2))]
ys=[F(0),F(1,4),F(1,2),F(2)]
accepted=rejected=0
for m in range(1,4):
 for rho in [F(1,2),F(1),F(2)]:
  cutoff=m/rho
  B2=rho*rho*sum(j*j for j in range(1,m+1))/4
  for groups in product(opts,repeat=m):
   for y in product(ys,repeat=m):
    valid=True; z=[]
    for (typ,a),t in zip(groups,y):
     if typ=='0':
      valid &= t==0
      z.append(F(0))
     elif typ in ('Q','R'):
      z.append(t)
     else:
      if 1/a<=cutoff: valid &= integ(t/a)
      z.append(a*round(t/a))
    if valid:
     assert norm2(sub(y,z))<=B2
     accepted+=1
    else: rejected+=1
# Oblique hyperplane projection and shifted dual identities
oblique=0
for k,h in product(range(-4,5),range(-4,5)):
 a=(F(1),F(0)); v=(F(1),F(k,2)); c=(F(0),F(h,4))
 t=dot(c,v); r=round(t)
 adj=sub(c,mul(t,a)); shifted=sub(c,mul(t-r,a))
 assert norm2(shifted)<=4 # m=2,rho=1
 for u,w in product(range(-2,3),repeat=2):
  x=(F(u),F(w,3)); px=sub(x,mul(dot(a,x),v))
  assert dot(a,px)==0 and dot(c,px)==dot(adj,x)
  assert integ(dot(shifted,x))==integ(dot(adj,x))
  assert sub(sub(x,mul(dot(a,x),v)),px)==(0,0)
  oblique+=1
# Orthogonal rounding decomposition and improved radius accumulation.
ortho=0
for v in [(F(1),F(2)),(F(-2),F(1)),(F(1,2),F(1,3))]:
 a=mul(1/norm2(v),v)
 for u,w in product(range(-6,7),repeat=2):
  x=(F(u,3),F(w,3)); t=dot(a,x); p=sub(x,mul(t,v))
  res=sub(x,mul(round(t),v))
  assert dot(p,v)==0
  assert norm2(res)==norm2(p)+(t-round(t))**2*norm2(v)
  assert norm2(res)<=norm2(p)+norm2(v)/4
  ortho+=1
# Sharp one-dimensional threshold: a<rho, half-step target; no short nonzero dual.
sharp=0
for k in range(2,101):
 rho=F(1); a=F(k-1,k); y=a/2
 assert 1/a>1/rho and abs(y-a*round(y/a))==a/2<rho/2
 sharp+=1
# Half-unit coefficient rounding, rational vectors.
rounding=0
for u,v in product(range(-4,5),repeat=2):
 for j,k in product(range(-3,4),repeat=2):
  g=(F(j,2),F(k,3))
  delta=sum((x-round(x))*a for x,a in zip(g,(u,v)))
  assert abs(delta)<=F(abs(u)+abs(v),2)
  rounding+=1
print(accepted,rejected,oblique,ortho,sharp,rounding)
```
Observed output `15659 27613 2025 507 99 3969` = 15,659 axis-group cases satisfying short-dual condition, 27,613 rejected cases, 2,025 oblique identities, 507 orthogonal identities, 99 near-sharp cases, 3,969 coefficient-rounding inequalities. Axis condition classification is exact for these product groups: a discrete aZ coordinate is forced in target when 1/a≤cutoff by its axis dual; if 1/a>cutoff every allowed dual has zero on that coordinate; trivial-group coordinates must have target zero via a small real dual; Q and R have zero dual. Tests use Fraction and no approximation to square roots.

## 6. Status

The specific open **mathematical** dependency in audit 041 (first minima, discrete lattice in its span, arbitrary-subgroup effective approximation, finite subgroup generation and congruence) is reconstructed at paper level, indeed with stronger bounds. Imported formal library and tactic/kernel checks are not independently replayed; Lean executable unavailable. This resolves that paper-level dependency, not every upstream construction in the seed chain. Next: revisit audit 039–040's tensor admissibility/wire simulation premises and audit 038's extension/seed interface, explicitly classify which remaining hypotheses are proved, conditional or unverified, then tackle the next geodesic/analytic/rank dependency. Non-tree functional, ERH and BSD still not promoted to independently established theorems. No decisive global gap proved. No baseline edits, other repository writes, paid services, or cryptographic targets.
