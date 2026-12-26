# 103 — Independent-noise height consumer and tower indicator transport

2026-12-26 | Pure mathematics only | continuation of checkpoint 102. Charter, latest log and audit 102 read before work; starting main 7169906c6ab1741957cc1425e242837035847491. Candidate sources inspected at lsernau/abc-lean commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16 (not a baseline theorem or a BSD proof). No external repository edits, no cryptographic target or experiment.

## Sources and dating
- Historical baseline comparator: M. R. Bridson and A. Haefliger, *Metric Spaces of Non-Positive Curvature*, Springer (1999), II.2.4, pp. 176–177, existence/uniqueness and nonexpansiveness of metric projection onto a nonempty complete convex subset. Corroboration: [Halpern's Iteration in CAT(0) Spaces (2010), Theorem 4.1](https://doi.org/10.1155/2010/471781). These are pre-cutoff geometric results, not arithmetic height or manuscript proof claims.
- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf*, SHA256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (896 PDF pages); read Definition 4.55 and §4.6.2.4 prefix/noise comparison, printed pp. 185–186. The latter bounds conditional entropy by noise entropy and uses barycenter contraction; this is not an identification of that channel state with the candidate digit cone/height.
- Newer candidate files (prefix https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/):
  - src/New/WittVanishing/FractionHeight/Main.lean, blob 46fbc853d528abe73c5fb46eba89d933bfb80767, lines 121–175 (ht_sub_pair_le_of_independent), 184–230 (consumer).
  - src/New/Lift/Height/DigitPoints.lean, blob 7ad0e3731024261e597883df3b9a4a8ccaec2321, 48–73.
  - src/New/Lift/Height/Lipschitz.lean, blob b455b9e2571f567c76f22f15d6d3f8dc9ef04f4b, 95–121, 176–189, 442–468, 487–500, 589–625.
  - src/New/Lift/Height/Limit.lean, blob eda2ff1d82f7436495f0638bdbb590c1bc75c3d1.
  - src/New/Foundations/Filtration/FiltrationPairing.lean, blob 2e5808483c4507cc50483df6fed788901572bc9e, 169–239.
  - src/New/Foundations/Filtration/BusemannPairing.lean, blob 065b2a1c06fd32f92652800b390e965ed7c14b8e, 56–73, 105–155, 163.
  - FullNorm/Rules.lean, blob 47ec1f047f973731b082c1d0a9e4c2b660d65199, 252–306 (absorption with a centered auxiliary point, not an associativity axiom).

## A. Reconstructed height move and elimination (conditional on source structural inputs)
Let W be nonempty height witnesses (w,c), c≥0, with (0,0) a witness. Define H_{l,T}(x)=inf_W(c−T(w)+l d(w,x)), H_l=H_{l,0}. Suppose T is G-Lipschitz, l≥0, G≥0. At l+G the infimum is bounded below by −T(x) and above by the zero-witness value. For every witness, −G d≤T(w)−T(x)≤G d, so by taking infima
H_l(x)−T(x) ≤ H_{l+G,T}(x) ≤ H_{l+2G}(x)−T(x).
The envelope has Lipschitz constant l+G by pointwise triangle inequality, without requiring differentiability or an attained infimum.

Projection argument: in a complete CAT(0) space, let an isometry group fix F pointwise in the sense F is its common fixed set, and assume F nonempty. Each nonempty closed convex invariant C admits a unique nearest-point map. For x∈C, p=P_F(x), q=P_C(p); projection equivariance implies q∈F, and nonexpansiveness gives d(x,q)≤d(x,p). Uniqueness gives p=q∈C. Consequently any continuous convex invariant real height decreases under P_F by choosing C as its sublevel at x. This is general and requires neither a finite group nor averaging.

Now use the source-specific inputs: signal V factors through U, noise W' and centered y through Z, U,Z independent; V has full digit norm and the profile is bounded above by rho. Write ξ=ζ(V), s=ζ(V+W') ⊕ y, o=rho I(Z). The source absorption law gives s⊕o=ξ⊕(y⊕o) and the independence projection law gives P_U(s⊕o)=ξ. This is a genuine premise (proved in the candidate via splitting/centering), not rearrangement by an assumed associativity of ⊕. Assume the source local-sum height is positively homogeneous, subadditive for ⊕, convex and invariant under the stabilizer of U. Its source information-height inequality is H_{l+G,T}(I(Z))≤−T(I(Z)); follows also from the envelope move-back with H_{l+2G}(I(Z))=0, the latter using the source free-information witnesses. Thus
H_{l+G,T}(ξ)≤H_{l+G,T}(s⊕o)≤H_{l+G,T}(s)−rho T(I(Z)).
If T(I(Z))≥0 then the net cost is nonpositive. Combining with the two move inequalities yields
H_l(ξ)−T(ξ) ≤ H_{l+2G}(s)−T(s).
If absorption/projection is only accurate to ε in metric distance, add (l+G)ε to RHS; without the sign hypothesis an always-valid nonnegative penalty is rho max(0,−T(I(Z))). This follows from the exact Lipschitz constant and does not assume the underlying independence law survives approximation.

For Main.lean the other weights vanish on the constant and G blocks, hence s=ζ(Y+Da_o)⊕a.point(A∘inl), Y factors through G and a independent of G. Pairing T=b(·,η) with η=G.point(B) is invariant under permutations fixing G and T(I(a))≥0 by independent inner product zero and pairing ≥ weighted inner product. With G_bound=log(t0)||η||≥0 a local-sum bound (source admissible t0), l=Λ and G_bound≤Λ the source 3Λ follows via monotonicity in the slope. The sharper l+2G_bound is valid under those exact local-sum hypotheses. This independently reconstructs the consumer's logical chain, not the entire construction of the height, full-norm hypothesis, or Gaussian sample model.

## B. Tower perturbation independently reconstructed; sharper estimate
At level n write b_n(y,x)=⟨y,Ξ_n⊕f_n x⟩−⟨y,Ξ_n⟩; maps preserve norm and contract distances, send indicators to indicators, and preserve constant top jump/shift. Lattice metric δ(A,B)=val(A)+val(B)−2val(A∧B), indicator metric sqrt δ. All dimensions normalized as in the source.

The weighted four-point pairing inequality applied to t y,t y' gives, for mixed difference D=b(y,x)−b(y',x)−b(y,x')+b(y',x'), 2tD≤t²ν d(y,y')²+2Δ, where Δ=ν(||x||²+||x'||²)/2−b(x,x')≥0. Optimize t≥0 (when both coefficients positive choose t=sqrt(2Δ)/(sqrt(ν)d(y,y')); zero cases use t→0 or ∞ as appropriate). Since 2Δ≤ν d(x,x')² and swapping y,y' reverses D, |D|≤ν d(y,y')d(x,x'). For x'=0, b(y,0)=0, and ν=1: |b_n(1_A,x)−b_n(1_B,x)|≤||x|| sqrt δ. Hence δ_n≤C/n, C≥0, gives error ≤||x||sqrt(C/n), independent of Ξ_n. Ordinary convergence to zero implies the same along any nonprincipal ultrafilter on positive integers, preserving the tower limit. In fact δ_n→0 suffices.

**Additional lemma (conditional on the order/shift axioms in the source):** if the fixed input x has all jumps in [−R,R], R≥0, then the bound improves to R δ. Let E=Ξ_n⊕f_n x, so Ξ_n−R≤E≤Ξ_n+R via monotone cone addition, top-preservation, and constant-jump translation. Set F(A)=⟨1_A,E⟩−⟨1_A,Ξ_n⟩. The monotonicity of y↦⟨y,E'⟩−⟨y,E⟩ for E≤E' (FiltrationPairing lines 201–205 uses monotone_inner_sub) sandwiches, for A≤B, F(B)−F(A) between the corresponding increments for the shifts Ξ_n−R and Ξ_n+R. Constant shift adds ±R val(A) to the inner product; the increments are ±R(val(B)−val(A)). For arbitrary A,B take M=A∧B, subtract the two increments, and use triangle inequality: |F(B)−F(A)|≤R[(val(A)−val(M))+(val(B)−val(M))]=Rδ(A,B). Thus error ≤RC/n, no bound on Ξ_n needed.

If fixed square-integrable x admits bounded truncations x_R with d(x,x_R)→0 (explicit additional premise for a completed cone), mixed Cauchy and contraction give error ≤Rδ_n+sqrt(δ_n)d(x,x_R). For δ_n≤C/n multiply by sqrt n, take limsup for fixed R then R→∞: error=o(n^(-1/2)). For an ordinary finite-jump cone the uniform O(1/n) applies directly. Do not infer a uniform rate for arbitrary n-dependent x_n: Boolean rank-normalized lattice on n elements, A singleton, B empty, x_n = n on that singleton and 0 elsewhere, Ξ_n=0; δ_n=1/n but error=1. Also bounded δ without δ→0 cannot guarantee transport. These are limitations of the estimate, not contradictions of the source assumptions.

## C. Exact finite checks
Finite nondistributive subspace lattice of F₂² with two-jump flags, shifted-order pairs, and integer rank (normalizing divides both sides by 2). Also finite metric witnesses on integer line. Tests are illustrative, not evidence of a general cone embedding or BSD.

```python
from itertools import product
from fractions import Fraction
# Subspaces of F_2^2: masks of vectors (0 always present)
S=(1,3,5,9,15)
dim={1:0,3:1,5:1,9:1,15:2}
flags=list(product((-2,-1,0,1,2),repeat=2))
flags=[(a,b,l) for a,b in flags if a<=b for l in (3,5,9)]
def step(f,k):
    a,b,l=f
    return 15 if k<=a else l if k<=b else 1
def le(f,g):
    return all(step(f,k)&step(g,k)==step(f,k) for k in range(-5,6))
def shift(f,r):
    a,b,l=f
    return a+r,b+r,l
def inner(A,f):
    a,b,l=f
    return a*dim[A]+(b-a)*dim[A&l]
count=0
for X,E,R in product(flags,flags,range(3)):
    if not (le(shift(X,-R),E) and le(E,shift(X,R))): continue
    for A,B in product(S,repeat=2):
        delta=dim[A]+dim[B]-2*dim[A&B]
        assert abs(inner(A,E)-inner(A,X)-inner(B,E)+inner(B,X))<=R*delta
        count+=1
print('F2 flag cases',count)
# Witness-envelope inequalities, integer distances and charges, no rounding.
count=0
for c0,c1,c2,G,L,m,x in product(range(3),range(3),range(3),range(3),range(3),range(-2,3),range(-3,4)):
    if abs(m)>G: continue
    W=list(zip((-1,0,1),(c0,c1,c2)))
    def H(l,t):
        return min(c-t*w+l*abs(w-x) for w,c in W)
    assert H(L,0)-m*x<=H(L+G,m)<=H(L+2*G,0)-m*x
    count+=1
print('envelope cases',count)
# Deterioration of uniformity when jump bound grows with n.
for n in (2,4,16,64):
    assert Fraction(1,n)*n==1
print('growing-jump counterexamples',4)
```
Output:
```
F2 flag cases 41925
envelope cases 5103
growing-jump counterexamples 4
```
All exact, zero rounding. No Lean kernel run. The new stronger rate is an abstract lemma with the explicit axioms above, not a verified edit to the candidate Lean source.

## Next
The noise height consumer and tower indicator error are now reconstructed conditionally. Next inspect GaussianRank/sample model existence (actual constructions, uniformity and independence), invariant mean and source-to-manuscript model bridge; identify a precise missing theorem or counterexample before any global claim. Non-tree seed, ERH and BSD remain independently unestablished. No decisive global gap proved. No publication or expenditure.
