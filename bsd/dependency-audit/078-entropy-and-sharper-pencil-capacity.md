# 078 — Entropy normalization and sharper conditional pencil capacity

2026-12-24 Central. Starting HEAD ff6ccc2db05d74858b22cd2fa52d441fc3de0207; read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log 2026-12-23 b13b68ef4141e2be2af2fb145f149e7aa24b4368 and audit 077 aff3a8063c7a8790901b603e9ba12e99f8c806a8. Uploaded BSD manuscript SHA-256 remains 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-extracted text: the manuscript uses entropy/refinement in its register readings (e.g. paragraph "Repetition and conditional entropy"). The following candidate entropy cone is not identified with the manuscript's registers without a proved bridge. Historical baseline untouched.

## 1. Pinned dependency ledger and limits

Candidate revision https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- src/New/ModP/Family/Entropy.lean fa25c6dc4e5179e66a94eb26508d2cf197bfdddd; EntropyCone.lean ebe5c35bab51e770e0e4e283c4f7cb8e1e77059f; Info.lean 1c9b553c76328b5d44fcf5e8ab1df428e37824e5; OppositeInfo.lean 5ceda294984c68ebac9904e726e14ab219c070f5; Basic.lean 33a91df688883215837e0b4f386784b18166e8ff; Order.lean 20ac1e4a0c4827b1d8c85c588f2338fc472968e0; SubtractInfo.lean 8dc2bbc305128074e813910e62bd4089ee55b321; Lattice.lean 7cca8c1172a37ae6fdc1004ffc303cebcaff3a31.
- src/Lib/Probability/Resampling.lean 672c62ba664224f15ff5b766fb34d0bfde73d96d; src/Lib/Entropy/Uniform.lean 4e90f7c7529f0f92b27e2e7d6821bffead05029b; MethodOfTypes.lean 4402c1cd4490c779b73737cd025403315a2b80b1.
- src/New/ModP/CenteredPoint/Main.lean 94b92518a2e47349c06bbdf1e6897a24e9e0339f; this is the separate geometric realization of the entropy cone, not yet independently reconstructed.
- src/New/Model/Adelic/LocalPairing.lean 926b05635d2c5bfcea4954957f8795eab00a00fb; Pencil/Capacity.lean f867a7dc02e044ed7b976bf6d3987c235ea721b8; Law.lean 5e47df2ef758083173003743e866403ea0376677; FarPoint.lean bbc47563903938a1e8bfd794d4eaad6be8604851. Read latter two's statements, not their full local-prime arguments.

Historical references (pre-2026-12-19): C.E. Shannon, *A Mathematical Theory of Communication*, Bell Syst. Tech. J. 27 (1948), 379–423, 623–656, §6 Thm 2 and Appendix 2, https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf (monotone uniform choice, grouping axiom and Shannon entropy); Y. Polyanskiy and Y. Wu, MIT 6.441 Spring 2016, Chs. 1–2, https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/ (entropy, divergence, conditional entropy and mutual information). These justify the classical scalar counting identities, not the novel CAT(0) family operations. In particular do not invoke Shannon's grouping axiom for the cone without proof.

Assume earlier audits' rank module, Gaussian and adelic inputs. For Sections 2–4 assume the stronger EntropyCone axioms (centered independent-variable orthogonality, centered closure of large-block splitting, coefficient addition, binary normalization), Info projection and family interface lemmas of the sources. The ModP.CenteredPoint.Main instantiation requires a separate checked derivation of the centered closure and independent HN-fibre orthogonality; a special fibre alone from 077 does not prove it. No Lean kernel run. For Sections 5–7 assume instead the 077 adelic slope theorem and the parabolic/HN interfaces as explicitly identified below; these do not require assuming the new entropy cone exists.

## 2. Uniform alphabet norm

For centered families on a nonempty finite set of N symbols, put g(N)=||I[N]||². Independent uniform coordinates give coneSum of the information points and orthogonality, so g(N^k)=k g(N). Relabelling gives dependence only on cardinality. The monotonicity g(M)≤g(N) for M≤N is **not** ordinary projection of a uniform N-variable onto uniform M (not always possible by a deterministic map). The source uses an injection f of alphabets and restrict/joinAlong: the restricted information family absorbs f, hence absorbs the input identity by f's injectivity; its norm is bounded by the original via the joinAlong projection-distance bound (Lattice.norm_restrict_le), while absorption order gives norm monotonicity (Order.LeAlong.norm_le at error 0). This establishes g monotone conditional on these family interfaces; no unproved balanced surjection inserted.

As g(2)=log 2, for any N≥1 and k≥1 choose j=floor(k log N/log 2). Then 2^j≤N^k<2^(j+1). Applying monotonicity and the power identities gives
 j log 2/k ≤ g(N) ≤ (j+1) log 2/k.
The enclosure contains log N and has width log 2/k, hence g(N)=log N. For N=1, g(1)=0 also follows directly from g(1²)=2g(1). No continuity of g assumed. This fixes all per-alphabet constants in any entropy cone with the stated axioms, not automatically the Gaussian model over an arbitrary field.

Info.dist_info_sq_le: if Z' factors through finite-local Z, projection onto the stabilizer-fixed cone yields ||I(Z')||²≤<I(Z),I(Z')>; expanding squared distance gives d²≤||I(Z)||²−||I(Z')||². If Z is uniform the *reverse* inner-product inequality follows from Uniform.inner_info_le (opposite information splitting), hence equality of the inner product and ||I(Z')||². For uniform E and Z=κE, this is the mass identity M(I(Z))=||I(Z)||² on its E-family. The equality case does not require a Hilbert-space group structure.

## 3. Finite table resampling and upper entropy bound

Take N=|Γ|>0, a map κ with nonempty fibres F_c of size m_c, E uniform on Γ. A table τ chooses τ(e)∈F_{κ(e)} independently for each e. Number T=prod_c m_c^(m_c). Direct count:
 log T=N log N−N H(κE).
For base point ρ(e) in E's fibre, choose it consistently within each fibre. Given t=τ(e), define table A by A(ρ(e))=e, A(e)=τ(ρ(e)) when e≠ρ(e), A(i)=τ(i) otherwise. Recovery from (t,A): the fibre of t determines ρ, recover e=A(ρ), recover τ(e)=t, recover τ(ρ)=A(e) if distinct, and keep all other entries. Thus (E,τ)↔(t,A) bijective; moreover (κ(t),A) names exactly (E, all entries except τ(E)). This proves Table.exists_rest even for singleton fibres. Uniformity of (E,τ) gives independence and uniformity of (t,A) since the domain and codomain are the same finite product. Pair entropy is in this particular construction exactly
 H(t,E)=log N+sum_c(m_c/N)log m_c=2 log N−H(κE),
not merely ≤ (the more general entropy_pair_add_le only assumes a uniform margin and a common fibre).

For the source's N-input argument give Γ an additive cyclic group law (only its cardinality matters), take E and N independent full uniform tables R_s, independent of E. Set τ(i)=R_{i−E}(i), so conditional on E the entries are independent uniform on the proper fibres; τ independent of E. Let Y=(E,τ). For each s, t_s=τ(E+s), and A_s the above rest table with input E+s. Then (t_s,A_s) is uniform product, W_s=(κ(t_s),A_s) is a function of Y and of (E,R_j:j≠s). Independence yields ||I(W_s)||²=gκ+log T where gκ=||I(κE)||². Forget all R_s: I(Y)=I(τ)∔I(E), projection given E equals I(E), squared movement=log T. The metric Efron–Stein inequality in audit 075, applied with shared E and independent R_s, bounds the movement by sum_s d²(I(Y), I(W_s)), since I(W_s) lies in the corresponding omit-s fixed cone. Each is ≤ log N−gκ by the projection bound and the uniform norm of Y. Therefore log T≤N(log N−gκ), exactly gκ≤H(κE). This uses no entropy equality for nonuniform variables in the proof of the upper inequality.

## 4. Lower entropy bound by two exact subtractions; continuity gain

This part depends on the non-Hilbert absorption machinery. Write I for the unit information family, M(y)=<y,I>. M additive under coneAdd due to OppositeInfo splitting, nonnegative by the centered uniform inner bound. Important exact interfaces:
- LeAlong f x y is invariance of x(E+fD)∔y(D) for independent uniform E,D; it is not automatically reflexive. It propagates under balanced pullbacks, cone sums, products of absorbed maps and factoring through the absorbed map, for a multiple θI.
- If θI≤y in this order, there is z with y=z∔θI (SubtractInfo.exists_coneAdd_smul_one_eq), and addition of θI cancels within LeAlong without increasing its error. The source constructs the residual by adjoining the opposite of the full block on which D lives. Invariance under a local permutation fixing D is checked on an enlarged block: append independent fresh pattern J, move that pattern by a D-dependent permutation (absorption gives invariance), and subtract the opposite of the united block. The splitting hypotheses permit these specific reassociations. This is not unrestricted subtraction in a CAT(0) cone.
- Forgetting an independent uniform coordinate does not increase mass (Basic.inner_map_add_comap_one_le, with second additive family zero). Its proof is the opposite-block bound after moving the forgotten coordinate off a finite block, passed to the projection by the far-translate result audited in 075.

Now let y on uniform E absorb φ(E) in θI; take independent table τ of φ, t=τ(E), rest A, and form on (E,τ):
 u=y(E)∔θI(A), v=θI(t,E).
The two together absorb t and A, hence the whole pair (E,τ), so u∔v=z∔θI(E,τ). Project z to E to obtain m; M(m)≤M(z). The family u absorbs φ(t)=φ(E) and A, which together determine E. Because v absorbs every function of E, adding the matched θI term and canceling after marginalization shows m absorbs E in θI; consequently m=y'∔θI(E). More generally the same cancellation transports any original absorption in x∔θI to absorption in x by y', preserving the stated error δ; only the exact special case is needed here.

The mass arithmetic is
 M(z)+θ(log N+log T)=M(y)+θ log T+θ||I(t,E)||²,
 M(y')+θ log N=M(m)≤M(z).
By the *already proved* upper inequality and exact pair count, ||I(t,E)||²≤2 log N−H(φE); hence M(y')+θ H(φE)≤M(y). Apply with θ=1, y=I(κE), φ a representative of each κ-fibre. The source Order.one_leAlong_infoComp gives absorption of φ; φ and κ determine one another, so their entropy is equal. Nonnegativity of M(y') and the mass identity now give H(κE)≤||I(κE)||². Together with §3 this proves norm_info_sq for finite-local Z by writing it as a function of the finite uniform pattern. No circular use of nonuniform equality and no negative mass assumed.

A useful stronger conditional continuity bound: for local X,Y,
 d(I(X,Y),I(Y))²≤H(X|Y), by the projection inequality and the classical chain rule. If X,Y determine one another given V, the information points I(V,X), I(V,Y) coincide by equality of kernel partitions. Triangle gives
 d(I(X),I(Y))≤sqrt(H(V|X))+sqrt(H(V|Y))≤2 sqrt(H(V)).
The new first bound can be strictly sharper and vanishes when V is a function of both X and Y. Likewise d(I(X),I(Y))≤sqrt(H(Y|X))+sqrt(H(X|Y)), with no extra V. These are upper bounds, not isometric identities. This applies only to finite-local variables in the conditional cone. We have traced the entropy argument through named interface lemmas; the full centered-point realization and all absorption lattice premises remain separate obligations, not independently established for the BSD manuscript.

## 5. Step sum and jet algebra

Let q have integer jumps supported in [-R,R], total dimension of W =1, a≥R integer, and r a real log-radius. For each scalar jump λ, summing t−1/2 for integer t in (-R,a] with t≤λ telescopes to (λ²−R²)/2. Taking the spectral average proves Σ(t−1/2)r dim q_t=r(||q||²−R²)/2. The Lovasz integral with zero reference flag yields Σχ(q_t)=pair(q,x)−height(q)+Rχ(W), where χ=adelicDeg at unit radius. Translation by R changes pair by R times the local mean term, leaving R boxDeg(W) in place of Rχ(W). This proves LocalPairing.sum_adelicDeg_step; finite step count and definability essential. It also holds for negative r because it is an exact identity.

For the Capacity.IsSmallOnDisc jet conversion, let E>0 be polynomial coefficient count, linear parameter l of order one on the disc, local unit m and common factor V units, and a basis of homogeneous forms of degree E−1 with integral power-series quotients g_k. Taylor expansion in l,m makes the order-n coefficient row a sum of jet rows j≤n; j>n terms vanish, and j=n term is nonzero because V,m are units and l has order one. If earlier jets land in U then modulo U the nth row is a nonzero scalar multiple of the nth actual jet. This preserves preimage of U and image-plus-U, not equality of integral lattices. The local Rees-hom hypothesis is imposed on the actual integral row g coefficient, not just the generic jet. The majorant bound gives row norm≤exp(β−n log r), with radii exp(−w_k)/E because there are E basis elements. Positive radius is necessary.

For Hermite interpolation, prescribed jets at distinct projective points total m≤E. In K[X,Y], homogeneous degree E−1 sections in the kernel are divisible by the product of the marked linear forms to their prescribed multiplicities, using coprimeness of distinct factors. The kernel dimension is E−m (zero at m=E), so the jet matrix is surjective onto m scalar coordinates and splits over K. Its right inverse acts on arbitrary W by scalar matrices as in Capacity.exists_forall_jetRow_eq; it is not necessary that W be finite-dimensional over K. In particular this proves each next jet onto W when earlier jets required to vanish are imposed. At an unmarked x, dividing a vanishing section by its local linear factor preserves marked jet conditions, because the factor is a unit at every marked point and the conditions grow with derivative order. This gives saturated section kernel; the HN fibre evaluation identification and support bound are used from the source Sections.HarderNarasimhan and remain conditional interfaces.

## 6. Direct product box lower bound (new sharper lemma)

For definable subspaces S_i in separate coordinate blocks and compatible log radius vectors l_i, take any presentations P_i fitting the blocks. Expand to a common denominator q by 077 so their degrees do not decrease. Form the block-diagonal numerator on the direct sum of their definable sources. Its image is ⊕S_i and its kernel is the direct sum of their kernels. At every depth, direct-sum ray compatibility and length additivity give i_n(block)=Σi_n(P_i); finite limits and finite sums commute, then the nonnegative absolutely summable all-prime indices add. The height η is additive. Denominator cost adds because dimensions add. Thus the block presentation's degree equals the sum of the expanded degrees. It fits coordinatewise. Taking suprema (finite, nonempty for each definable subspace), 
 boxDeg((l_i), ⊕ S_i) ≥ Σ_i boxDeg(l_i,S_i).
Only the lower inequality is claimed; no maximizers or equality needed. For S_i=W full in each of E coordinate lines the local correction also adds: red_n(top) and the adic and Rees coordinate flags are direct sums, their degree-change inner products add at every n, and finite-prime sum/ultralimit preserve this finite equality. Therefore with χ=adelicDeg on W at radius one,
 adelicDeg(l,W^E)≥ Eχ(W)+Σ l_k.
This removes the source Capacity.sum_sub_le_adelicDeg_top loss E. This deduction uses the previously audited direct-sum ray laws, not a claim of equality of arbitrary box degrees. In particular with l_k=−w_k−log E,
 deg'(all sections)≥Eχ(W)−Σ w_k−E log E.
The coordinate basis matrix is invertible since it has a right inverse and square dimensions.

## 7. Improved capacity error from audit 077

Use the same hypotheses as Capacity.capacity_bound, including distinct marked points, x unmarked, integer jumps with definable steps, a_v≥R_v, E=Σ(a_v+R_v)>0, disc majorants and Rees-hom maps at all specified primes/depths. Write ρ=ΣR_v and χ for the marked-point unit-box adelic degree. At the marked v impose jets j=0,...,a_v+R_v−1 into U_vj=(z_v)_(a_v−j). Earlier constraints are monotone. The next image-plus-U is W by Hermite interpolation; hence its d=1 and the sharpened slope correction from 077 is H(dim U_vj) instead of 1. Telescoping gives the source Capacity.adelicDeg_top_add_sum_le with total additive error C_nodes=Σ_vj H(dim U_vj), 0≤C_nodes≤E log 2. At x, for vanishing order n=E−e−1, the kernel is the next saturated section space and the jet image is the HN fibre step V_e. Here U=0, so the optimized row correction is identically zero even when dim V_e=0; no E loss in at_point. The shifted local pairing adds −n(γ−log r0)dim V_e, where γ=log r0+Σ w_p d_p; combined with (ρ−1/2)γ−n log r0 this is (ρ−1/2−n)γ. This is exactly −γ(t−1/2) for t=Σ a_v−e, since E=Σ a_v+ρ. Thus §5 sums the fibre contributions without rounding error.

At each marked node, rate (a_v−j−1/2) log r_v times (1−dim U_vj) enters the degree gain. Sum of unweighted rates is ((a_v²−R_v²)/2) log r_v, then §5 subtracts this from the weighted sum. The terms ρ boxDeg(W) cancel between the lower bound from nodes and upper bound at x. Keep all source norm, height, and local-pairing terms unchanged. In Capacity.capacity_bound the original
 Σ w_k + E(3+log E)
can consequently be replaced by
 Σ w_k + E log E + C_nodes
 ≤ Σ w_k + E(log E+log 2).
This saves at least (3−log 2)E in the non-basis-weight error; the conditional inequality is stronger, and the additive correction vanishes at nodes with dimension 0 or 1. No capacity inequality asserted without the exact same Rees-hom and HN assumptions. This improved constant alone does not resolve a BSD proof obligation upstream. FarPoint/Law's specific fraction local-prime estimates remain unread in detail.

## 8. Exact reproducibility checks

All tests below are finite classical counting, rational weighted flags or rational polynomial jets; no cryptographic targets. They check the ordinary algebra, not the CAT(0) or HN realization.

```python
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from math import comb, prod
# Enumerate all canonical contiguous labelled fibre partitions of small alphabets.
def compositions(n):
    if n==0:
        yield ()
    else:
        for k in range(1,n+1):
            for rest in compositions(n-k):
                yield (k,)+rest
b=pair=0
for N in range(1,6):
  for sizes in compositions(N):
    labels=tuple(i for i,m in enumerate(sizes) for _ in range(m))
    fibre=[tuple(j for j in range(N) if labels[i]==labels[j]) for i in range(N)]
    tables=list(product(*fibre))
    assert len(tables)==prod(m**m for m in sizes)
    out=set(); names={}; counts=Counter()
    for e in range(N):
      for f in tables:
        t=f[e]; rho=fibre[e][0]
        a=tuple(e if i==rho else f[rho] if i==e else f[i] for i in range(N))
        assert all(a[i] in fibre[i] for i in range(N))
        out.add((t,a))
        key=(labels[t],a)
        rest=(e,tuple(f[i] for i in range(N) if i!=e))
        assert names.setdefault(key,rest)==rest
        counts[e,t]+=1
        b+=1
    assert len(out)==N*len(tables)
    assert len(names)==sum(len(tables)//len(fibre[e]) for e in range(N))
    for e in range(N):
      for t in range(N):
        assert counts[e,t]==(len(tables)//len(fibre[e]) if t in fibre[e] else 0)
        pair+=1
print("table coordinate and name cases",b,"pair probabilities",pair)
# Integer jump midpoint identity for finite uniform weighted flags.
ct=0
for R in range(5):
  for a in range(R,R+4):
    for jumps in product(range(-R,R+1),repeat=3):
      lhs=sum((F(t)-F(1,2))*F(sum(j>=t for j in jumps),len(jumps)) for t in range(1-R,a+1))
      rhs=(F(sum(j*j for j in jumps),len(jumps))-R*R)/2
      assert lhs==rhs
      ct+=1
print("midpoint jump checks",ct)
# Hermite jet matrix over Q; infinity in homogeneous degree E-1 reads reversed coefficients.
def rank(M,E):
    M=[list(map(F,row)) for row in M]; r=0
    for c in range(E):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        v=M[r][c];M[r]=[x/v for x in M[r]]
        for i in range(r+1,len(M)):
            h=M[i][c];M[i]=[x-h*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
ct=0
for E in range(1,8):
  for counts in product(range(E+1),repeat=4):
    m=sum(counts)
    if m>E:continue
    M=[]
    for x,k in zip((-1,0,2,None),counts):
      for j in range(k):
        M.append([int(i==E-1-j) if x is None else comb(i,j)*x**(i-j) if i>=j else 0 for i in range(E)])
    assert rank(M,E)==m
    ct+=1
print("Hermite jet rank checks",ct)
```

Observed stdout: table coordinate and name cases 21470, pair probabilities 573; midpoint jump checks 4900; Hermite jet rank checks 791. All passed. The table partitions are contiguous representatives of fibre-size compositions, not all labelled maps; relabelling invariant counts suffice for the tested identity.

## 9. Verdict and next obligation

Conditional reconstruction of uniform and finite-local entropy law through the identified cone interfaces, classical table identities, jet conversion and integer jump sum. New deductions: conditional entropy continuity bounds, exact coordinate-product box degree lower bound, and sharper capacity error E log E + C_nodes instead of E(3+log E), with no change to source's other terms. Not an independent proof of the entire candidate; source's centered-point realization, absorption interface foundations and HN fibre identification still require independent verification. Next: audit Pencil/FarPoint and Law arithmetic/local Rees estimates, including prime overlap and explicit constants; then audit centered-point realization and digit/spectral interface. Non-tree seed, ERH and BSD remain independently unestablished; no decisive global gap proved. The baseline and uploaded manuscript remain unchanged.
