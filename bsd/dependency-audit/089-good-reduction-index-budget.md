# 089 — Good reduction: weighted index budget and finite exact comparison

Date 2026-12-26 (America/Chicago). Continued from 088. Independent finite lattice and parabolic section lemmas; candidate's model-level estimates conditionally reconstructed. Historical baseline unchanged; no BSD proof claim.

## Provenance and sources

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log 2026-12-26 (4215ac6ed51d26745d71b5ff4ccf2ab7d838ef2d), audit 088 (a9648664cafb17738ed7182251a8c1c7b7f08561). Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Extracted text confirms separate uses of integral Smith form (e.g. intersection points and finite cokernels); not an identification of the candidate's normalized Gaussian rank module with a finite rational vector space.

Candidate pinned at [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/Adelic/GoodReduction.lean 22faf1343579b1c865fd65d295ec1d34ea9fa86e, 40–61, 72–120 (image continuity and HN fibre comparison).
- src/New/Model/Adelic/Reduction.lean cc70c5afb7e63ad1251ed31181dbacd126f49fee, 35–88 (special fibre and truncated index identity).
- src/New/Model/Adelic/Defs.lean e0d617df2596025294078d3ff1f53dca724eaff9, 52–93 (density, real-dimensional rank module, height law). Lattices/Defs.lean 4cce0e493af1e9004fef92f9004345e356a9a402, 70–94 (weighted index). Degree/SlopeInequality.lean 0146037b5fe51351c84eeefef6e9c36d11175cd8, 53–57 and 79–108 (singleton and finite sum index).
- src/New/Model/Adelic/Degree/Existence.lean 7e33a5f47791d01e650283eb8cf71684497912c6, 40–102; Main.lean 3fa51d91a70f6031f9899b9ad20d094fca2ccb76, 83–108: model existence depends on LocalLogVolumeFamily and nonnegative build-cycle cost. Lattices/Hadamard.lean 1f5871167bf3640fb488fd3d1d2146f638c5f97c, theorem hadamardBound line 185 (dependency located, not validated here).
- src/New/Lift/Adelic/FiltrationHeight.lean 51d1f371ec46ac7d70ea1832b6444b1ee78220a7, 39–109 (homogeneity, truncation and height less local terms).
- src/New/Foundations/Sections/Parabolic.lean 623ee42e7bba582a900e2a6c3ca25e0e9d992675, 207–244, 262–276 (constraints, reduction, definability). HarderNarasimhan.lean 462deb2e49b711c7c19a665c742f24a06b53c9d2, 308–360 (step formula off marked points, equal means and definability). src/New/ModP/ParabolicBundle/HNFiltration/Frobenius.lean 1e8cc60292b2723f0d7a4cb2e0d52d99543e72cf, 246–284 (evaluation inclusion).
- Located actual next files via pinned GitHub directory listing, src/New/Lift/Pencil/{CheapestLifts,Conditions,DiscPairing,JetCongruence,Pairs,Profiles,Reduction}.lean; Conditions blob 0164fee37e2baff92403754a258fa7c412e7ee7f, imports Reduction (a91137b12cb8e545c25a9ae73b1a449f30139132). Earlier narrative labels Pencil.Law/Capacity not filenames at this ref (404); no inference of absent mathematical dependency from filenames.

Pre-cutoff authoritative classical references:
1. Richard P. Stanley, *Smith normal form in combinatorics*, 2016, §2.2 Theorem 2.3 (cokernel decomposition) and §2.3 Theorem 2.4 (determinantal divisors over UFD with existing SNF). [Author-hosted PDF](https://math.mit.edu/~rstan/papers/snf_survey.pdf), [arXiv:1602.00166](https://arxiv.org/abs/1602.00166). Over Z a PID the diagonal form exists; over arbitrary rings it need not.
2. Michiel Hazewinkel and Clyde F. Martin, *A short elementary proof of Grothendieck's theorem on algebraic vectorbundles over the projective line*, J. Pure Appl. Algebra 25 (1982), 207–211, Theorem 4.1 ([CWI archived PDF](https://ir.cwi.nl/pub/10153/10153D.pdf), p.211). Algebraic vector bundles on projective line over any field k split into line bundles O(k_i), with decreasing integer degrees unique. Does not assert an analogous split for generalized real-valued rank modules. Used to corroborate finite-dimensional geometric context, not a replacement for the candidate's cone theorem.

## 1. Independent exact lattice discrepancy (ordinary Q^m)

Let S be a rational subspace of Q^m, t:Z^m→Z^n integral, Λ=S∩Z^m, M=t(S)∩Z^n, L=t(Λ). Both saturated lattices Λ and M are direct summands (quotients torsion-free finitely generated over PID Z); L⊆M and has full rank r in M. With Smith elementary divisors d_1|…|d_r>0 of L in M,
    M/L ≅ ⊕_i Z/d_i Z,  I=[M:L]=∏_i d_i.
For any prime p and depth a≥1,
    log_p |M/(L+p^a M)| = Σ_i min(a,v_p(d_i)).
Indeed each cyclic quotient contributes gcd(d_i,p^a), so this is exact, including zero rank (empty sum, I=1). For a=1 it is the rank defect of the reduced image: the difference between dimension of reduction of t(S) and the image t̄(red S). Since M is saturated, M/pM injects into Z^n/pZ^n; likewise Λ. Thus the two reductions commute exactly iff p∤I, and the product bound
    Σ_p log(p)·Σ_i min(a,v_p(d_i)) ≤ log I
holds with equality once a≥max_{p,i}v_p(d_i) (when I=1 all are zero). For a=1, weighted defect counts distinct prime powers only once per invariant factor. Equivalently, if Λ has an integral basis and A is the image matrix, I is the gcd of the nonzero r-minors of A by Stanley 2.4; I≤absolute value of any nonzero such minor. These are ordinary lattice lengths, not automatically the candidate's normalized lengths. Divide by a common ambient normalization N>0 if the model assigns all coordinate dimensions 1/N. This is a fully independent finite-dimensional analogue of Reduction 84–88.

## 2. Conditional global weighted budget in the rank-module setting

Use the candidate law Defs 87–88 for a definable S and integral t with B(S,t)=η(S)+hadamardSize(t)−η(S∩ker t). Write w_v=log(Nv)/[F:Q]>0. For EVERY finite set J of primes and a≥1, directly rearranging it yields
    Σ_(v∈J) w_v truncatedIndex_v(t,S,a) ≤ B(S,t).
Nonnegativity makes B≥0. This is stronger than the singleton bound in SlopeInequality 53–57. At a=1 use Reduction 84–88 to identify e_v=dist(red_v(tS),t̄ red_v S). Hence Σ_v w_v e_v≤B as a nonnegative sum (sup of finite sums); no interchange of an infinite sum with an unbounded limit. If one uses the untruncated index, finite monotone passage a→∞ is permitted for each finite J, as in SlopeInequality 99–108.

For arbitrary not necessarily definable S, GoodReduction 46–54 uses:
    |e_v(S)−e_v(T)|≤2 dist(S,T).
Proof: metric difference is bounded by sum of the two image discrepancies, each ≤dist(S,T) by reductions and image maps being 1-Lipschitz. For any η>0 density supplies a fixed definable T at distance ≤η; then
    e_v(S)≤2η+B(T,t)/w_v.
This explicit finite-approximation bound suffices for cofinite convergence (first select η, then prime threshold), but does NOT yield the stronger globally summable budget for arbitrary S, since the 2η term cannot be summed over infinitely many primes. No uniform B over an approximation sequence claimed.

Height construction audit: truncatedIndex_le is an immediate algebraic consequence of the height law, not another proof of the law. Main 83–108 obtains the height through LocalLogVolumeFamily.nonempty and the nonnegative build-cycle hypothesis of Degree.Existence 82. That remains a substantive prerequisite; no circular invocation of classical SNF in the real-dimensional model is justified. Special-fibre construction also uses a chosen scalar extension from the residue field to an algebraic closure and lattice step inclusions; not implied by primitive integral matrices.

## 3. Section comparison and strengthened GoodReduction estimate (conditional)

At finitely many nodes take integer jumps bounded by R_i, ρ=ΣR_i, unmarked s in characteristic zero. Γ_j=parabolic sections of degree≤j (j+1 coefficient slots), e_j(v)=dist(red_v(ev_s Γ_j),ev_(s̄)(red_v Γ_j)), j=0..2ρ−1. Source Parabolic 207–214 encodes the conditions as finite intersections of preimages of boxes of steps under Taylor charts. Reduction takes every such intersection into the intersection of reduced constraints: it is monotone, and for an integral linear map t and tS⊆U one has t̄ red S⊆red tS⊆red U, by the image-inclusion law. This is exactly the logical direction needed; equality of reduced intersections is not assumed. Jet charts commute with reduction by integral coefficient expansion. Parabolic 238–244 uses the same lax reduction; 273–276 proves Γ_j definable if input steps definable.

Then characteristic-zero fibre step y at ρ−j equals ev_s Γ_j by HarderNarasimhan 320 (off marked points). Its reduced section values are contained in characteristic-p fibre step x by Frobenius 251–284 (inclusion at any residue; need not be unmarked). One-sided relative valuation satisfies relVal(y_step,x_step)≤e_j(v), because enlarging target decreases the excess. The mean of y equals mean of x by the common sum of input means (both real/integer HN interfaces required); both have bounded jumps. The candidate's cone identity and bounded-pairing inequality give
    dist(y,x)^2 ≤ 2ρ(relVal(y,x)+relVal(x,y)) =4ρ relVal(y,x).
The equality uses val(y)−val(x)=relVal(y,x)−relVal(x,y)=0. Integer-step summation yields
    dist(y,x)^2 ≤ 4ρ Σ_(j<2ρ) e_j(v).
No sign switch: ρ=0 gives both filtrations 0. For ordinary finite-dimensional flags one can see the same constant by choosing a common adapted basis, with jumps u_i,v_i in [−ρ,ρ]; d²=Σ(u_i−v_i)², relVal=Σ(u_i−v_i)_+. The estimate |u−v|²≤2ρ|u−v| is sharp (take u=(ρ,−ρ), v swapped), and equal means balance the positive and negative excess. This argument is independent in finite dimension but requires the candidate pairing laws to generalize.

NEW summable error bound for definable input steps: Γ_j is definable by Parabolic 273. Let B_j=B(Γ_j,ev_s) (evaluation matrix integral for s integral or ∞). Apply section 2 to each of finitely many j. For any finite prime set J with distinct reduced marked points,
    Σ_(v∈J) w_v dist(y_v,x_v)^2 ≤ 4ρ Σ_j B_j.
Thus for δ>0,
    Σ_(v:dist>δ) w_v ≤ (4ρ/δ²) Σ_j B_j
over these primes, and individually d_v²≤4ρ ΣB_j/w_v. Since positive w_v grows cofinally, an explicit sufficient norm threshold is log Nv > [F:Q]·4ρ ΣB_j/δ². If using unscaled data at stage k and dividing weights by k!, divide the squared bounds by (k!)²; B_j and ρ depend on the stage. This is an actual weighted bound on exceptional primes conditional on the model law, not just pointwise 1/k! error. For nondefinable steps, approximate each fixed Γ by a definable T_j with errors η_j, giving d_v²≤4ρ(2Ση_j+ΣB(T_j,ev_s)/w_v). Cofinite convergence follows for each fixed k; no uniform-in-k growth estimate follows. Quantifier structure of 088 remains intact.

FiltrationHeight 91–109: the height minus the fixed local pairing is negative of a finite sum of degrees of steps plus a constant. Apply the assumed per-step supermodularity defect ≤1 exactly 2ρ times and sum; recovers defect ≤2ρ in height, not 1 universally. This step depends on SlopeInequality 105 and definable input steps; rescaling may reduce errors only if ρ/scale behaves appropriately, which must be checked in each downstream use. The truncation estimate 57–74 is recovered with D=C+|degree(top)| from bounded-above degree and zero bottom degree. No new global height theorem asserted from these elementary sums.

## 4. Independent finite bad-prime certificate for sections

For ordinary Q^m and bounded integer weights with rational flag steps at distinct integral nodes or ∞, choose integer annihilator matrices for each step. Their kernels are the specified steps; exclude primes dividing a chosen maximal nonzero minor of each annihilator to preserve rank, hence the reduced kernel equals the reduction of the saturated kernel. At every degree j, combine all Taylor constraints into integral matrix M_j, with ev_s represented by E_j. Over any field
    dim E_j(ker M_j)=rank([M_j;E_j])−rank M_j.
Proof by subtracting dimensions of kernels of M and of the stacked matrix; zero-rank cases use minor=1. Choose a maximal nonzero minor of each M_j and each stacked matrix. At p not dividing their product and the node differences (including the evaluation point if using the off-mark formula in residue), every relevant rank is unchanged; rank cannot increase since larger minors are identically zero. The reduced kernel of M_j equals reduction of the rational kernel by inclusion plus unchanged dimension. Evaluating reduced kernels then gives a subspace of the reduced rational evaluation image, and the dimensions are equal by the stacked-rank identity; hence equal. This proves exact section-value agreement outside a finite explicit exceptional prime set. For bounded jumps use j<2ρ; with the ordinary finite geometric HN step description, this proves exact HN fibre reduction outside that set. It is not an exact reduction theorem for the candidate's real-dimensional completion.

Concrete example of failure at a bad prime despite distinct base nodes: three weight-one line flags in Q² at 0,1,∞, on lines spanned by (−2,N), (−1,N), (1,0), respectively, N≥2. Check at u=2 (off the nodes), using primitive vectors/annihilators. At degree e=0 the intersection is zero. At degree e=1 parabolic polynomials are multiples of (X−2,N), with constant second coordinate since the leading coefficient at ∞ is in first axis. Evaluation gives the second axis and slope 3−1=2. At e=2, (X(X−1),0) and (X−2,N) have independent evaluations; lower slope is 1. For higher e the same polynomial sections (homogenized to e) suffice. For odd p|N, all three reduced lines are the first axis, and degree≤e second polynomial has roots 0,1 and highest coefficient zero. Thus e=0,1,2 gives rank 1 at u, e≥3 gives rank 2 (choose X(X−1) as second component at e=3). Slopes are 3 and 0; highest line first axis. The reduced rational fibre had weights (1,2) on (e1,e2); actual residue fibre has weights (3,0). Squared discrepancy 8 with unnormalized coordinate rank (4 if rank(Q²)=1). At p=3,N=3, the rational degree-one section evaluates to (0,3), reducing to zero even though the saturated rational image reduces to the second axis. This illustrates precisely why saturation after evaluation matters; it is a counterexample to all-prime exact commutation, not to eventual good reduction or BSD.

## 5. Reproducible finite checks

Python 3.12.16, standard library only. For all 2×2 matrices with entries −3..3 compute SNF factors from gcd and determinant; directly enumerate images modulo p^a for six small prime/depth pairs. Count exact section-image ranks via rational/modular elimination for N=2..10, degrees 0..5 and odd primes 3..19, verify good vs collision cases. Output:
    truncated-index checks, integer matrices, good section checks, collision examples: [14406, 2401, 342, 36]
2401 is count of matrices used in the 14406 tests, not additional independent cases. No rounding error or cryptographic targets.

```python
from itertools import product
from math import gcd
from fractions import Fraction as F
def vp(a,p):
    v=0
    while a and a%p==0:a//=p;v+=1
    return v
def rank(M,p=None):
    A=[[F(x) if p is None else x%p for x in row] for row in M]
    r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]),None)
        if i is None:continue
        A[r],A[i]=A[i],A[r]
        inv=1/A[r][j] if p is None else pow(A[r][j],-1,p)
        A[r]=[x*inv if p is None else x*inv%p for x in A[r]]
        for i in range(r+1,len(A)):
            c=A[i][j]
            A[i]=[x-c*y if p is None else (x-c*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
counts=[0,0,0,0]
for a,b,c,d in product(range(-3,4),repeat=4):
    g=gcd(a,b,c,d);det=a*d-b*c
    ss=[] if not g else ([g,abs(det)//g] if det else [g])
    for p,n in [(2,1),(3,1),(5,1),(7,1),(2,2),(3,2)]:
        q=p**n
        im={( (a*x+b*y)%q,(c*x+d*y)%q ) for x,y in product(range(q),repeat=2)}
        # Image of saturated rational image has cardinal q^len(ss).
        assert len(im)*p**sum(min(n,vp(s,p)) for s in ss)==q**len(ss)
        counts[0]+=1
    counts[1]+=1

def matrices(N,e):
    # Rows are annihilators of the primitive lines at 0,1,infinity.
    m=gcd(2,N); lines=[(N//m,2//m),(N,1),(0,1)]
    weights=[[int(j==0) for j in range(e+1)],
             [1]*(e+1),[int(j==e) for j in range(e+1)]]
    M=[[a*w for w in weights[i]]+[b*w for w in weights[i]]
       for i,(a,b) in enumerate(lines)]
    E=[[2**j for j in range(e+1)]+[0]*(e+1),
       [0]*(e+1)+[2**j for j in range(e+1)]]
    return M,E
for N in range(2,11):
    for e in range(6):
        M,E=matrices(N,e)
        rq=rank(M+E)-rank(M)
        assert rq==min(e,2)
        for p in (3,5,7,11,13,17,19):
            rp=rank(M+E,p)-rank(M,p)
            if N%p:
                assert rp==rq
                counts[2]+=1
            else:
                assert rp==(1 if e<3 else 2)
                counts[3]+=1
assert [rank(m+ev,3)-rank(m,3) for m,ev in [matrices(3,e) for e in range(6)]]==[1,1,1,2,2,2]
print("truncated-index checks, integer matrices, good section checks, collision examples:",counts)
```

## Status and next

Finite exact reduction certificate, lattice index formula and bad-prime example proved. Model-level weighted budget and cofinite bounds conditional; the height existence and underlying non-tree model construction not independently established. No Lean/lake executable, no kernel validation. Next: pinned src/New/Lift/Pencil/Reduction.lean and Conditions.lean (degree-preserving reduction and local condition inequalities), then transfer to chosen lifts and interpolation. If needed revisit Hadamard model existence separately; non-tree seed, ERH and BSD independently unestablished and no decisive global contradiction found.
