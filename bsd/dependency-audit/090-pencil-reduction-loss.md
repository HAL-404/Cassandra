# 090 — Pencil reduction: rank-one contact loss, resultant certificate and condition balance

Date 2026-12-26 (America/Chicago). Continuation of 089, not a new BSD proof. Historical baseline unchanged.

## Provenance and source check

Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (e386892b546a8bbac3c202c184792a94b4c20256), and audit 089 (74cf216beb263a3724f353779b95ad5aed1a80d9). Rehashed uploaded BSD manuscript: SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; §1.3.1 p.5 concerns elliptic point counts and Frobenius intersections, not the generalized pencil reduction theorem below.

Candidate source pinned at [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/Pencil/Reduction.lean a91137b12cb8e545c25a9ae73b1a449f30139132, 59–120 and 136–182.
- src/New/Lift/Pencil/Conditions.lean 0164fee37e2baff92403754a258fa7c412e7ee7f, 45–108, 122–183.
- src/New/Lift/Pencil/DiscPairing.lean b34f1e49662caf73ccd7c0ed20f8ec9929f4eca1, 59–84, 90–147, 152–173.
- src/New/ModP/ParabolicBundle/Reduction.lean b218c0da4f079cf633ba140c5e3fa0b7fa253dc0, 44–119, 128ff. This actual imported dependency supplies the parabolic semicontinuity, rather than a classical external theorem alone.

Pre-cutoff sources located and statements checked:
1. Robert L. Benedetto, *Non-archimedean dynamics in dimension one: lecture notes*, Arizona Winter School 2010, §4.2, Definition 4.5 and Remark 4.9, printed pp.32–34 ([author lecture notes archived by AWS](https://swc-math.github.io/aws/2010/2010BenedettoNotes-09Mar.pdf)). For normalized homogeneous coprime presentations of positive degree over a nonarchimedean field, good reduction means the reductions have no projective common zero; a homogeneous Sylvester determinant detects this. This is an ordinary finite polynomial statement.
2. Stephen S. Shatz, *The decomposition and specialization of algebraic families of vector bundles*, Compositio Math. 35 (1977), 163–187, Theorem 3 p.180 ([Numdam](https://www.numdam.org/article/CM_1977__35_2_163_0.pdf)): for a family of bundles with the paper's projective nonsingular variety hypotheses, the HN polygon rises under specialization. Does not give the claimed real-dimensional cone or ultralimit construction.
3. Andres Fernandez Herrero, *Harder-Narasimhan stratification for the moduli stack of parabolic vector bundles*, [arXiv:2101.08871](https://arxiv.org/abs/2101.08871), submitted 21 Jan 2021, PDF Prop.5.6 p.32 and Thm.5.11 p.34. For a DVR over the base field k and a parabolic bundle over C_R, the special HN datum bounded by P implies the generic datum bounded by P. Thm.5.11 is openness of the bounded-HN substack. These are family statements in the paper's category, not an unconditional mixed-characteristic rank-module theorem. Candidate cites them as comparisons; neither proves its foundational hypotheses.

## 1. Independent finite theorem: exact degree loss and refined local deficit

Let O be a DVR with uniformizer pi, normalized valuation v(pi)=1, fraction field K and residue k. Let F,G be homogeneous binary forms of degree d over O, relatively prime over K and collectively primitive (some coefficient unit). Let L be the subbundle O_{P1_K}(-d) -> O^2 with generator (F,G); it is a subbundle because no projective common zero. Let H=gcd(Fbar,Gbar) homogeneous, h=deg H, allowing one reduced form to vanish identically (then H is the other one). Both cannot vanish. Removing H gives the saturated line subbundle in the special fibre, degree -(d-h). Thus quotient-degree loss equals h, in unnormalized rank units; normalized by ambient rank two it is h/2. This is an exact identity, not an asymptotic claim.

At a section s specializing to a point of P1(k), use an integral chart (finite s or infinity). Let h_s=ord_{sbar} H in that chart. A primitive constant flag line with direction (a,b) in O² has determinant C=aG-bF. Write n=ord_s C and nbar=ord_{sbar}(Cbar/H), using infinity for zero polynomial order. For finite weight w>=0 define contact c=min(w,n), cbar=min(w,nbar). These are the ordinary rank-one bounded jet contacts: the condition of aligning the line with the flag to order j is exactly divisibility of its determinant by the local parameter to order j, since at least one component is a unit in the local ring. In the reduced saturated line the same argument applies.

Taylor coefficients of the forms at the integral section are integral; if the first n coefficients of C vanish then their reductions vanish. Hence n <= nbar+h_s including the zero-polynomial cases. For finite w this gives
    c-cbar <= h_s.
For any finite family with distinct reductions, sum h_s<=h because a degree-h homogeneous polynomial has total zero multiplicity h over the algebraic closure. Therefore
    sum c - d <= sum cbar - (d-h).
This proves semicontinuity independently for the finite rank-one subbundle and single-step flag weights, with a sharper per-point loss budget. At h=0 all individual contacts cannot decrease. The proof also allows any finite collection of primitive directions, one per node. It does not establish arbitrary weighted multi-step flags in the generalized model.

For a local disc define V(A)=min_j(v(A_j)+j) for Taylor coefficients A_j of a polynomial in U=T-s, V(0)=infinity (the chart at infinity uses U=Y/X). Equivalently V is the coefficient valuation after U=pi W. Define m=min(V(F),V(G)), and elementary normalized Gauss contact b=min(w,V(C)-m). Since C=aG-bF (here a,b denote primitive direction coordinates), V(C)>=m, and since Taylor coefficients integral, V(C)>=n. At least one of F,G has reduced order h_s; its coefficient at order h_s is a unit, so m<=h_s. Thus
    c-b <= m <= h_s.
The first inequality is obtained by truncating n<=V(C) and using the 1-Lipschitz property of min(w,x); zero C causes no exceptional case. V depends only on the residue class of the centre: translating W by any O-element preserves the minimum coefficient valuation (translation and its inverse preserve coefficient integrality after factoring the minimum power of pi). This elementary Gauss expression agrees with the source's displayed (1,f) example; identification in general with the source's Rees-filtration pairing is NOT assumed. It yields an independent disc-loss analogue and exact local degree error without any limiting exchange.

Sharpness: (F,G)=(pi^a Y^d, X^d), a>=d>=1, s=0, direction (1,0), w>=d. Here h=h_s=d, c=d, cbar=b=0. Both degree-loss bounds are attained and cannot be removed. Distinct residue caveat: (F,G)=(pi Y,X), K=Q_p. At s=0 use flag (1,0), at s=pi use (1,1), with weights 1. Each contact is 1; both reduced contacts are 0, but h=1, so summing over colliding residues would give a false bound 2<=1. These are ordinary arithmetic-geometry examples, not contradictions to the candidate with its stated assumptions.

## 2. Independent resultant budget for lost degree

For d>=1 consider the Sylvester map S: (A,B) -> AF+BG on pairs of homogeneous forms of degree d-1, with target forms of degree 2d-1. Both spaces have dimension 2d. Over K this map is nonsingular: coprime F,G force A,B divisible by degree-d forms, hence zero. In residue, write Fbar=H f, Gbar=H g with f,g coprime degree d-h. If neither is zero, the kernel consists exactly of (gQ,-fQ) with Q homogeneous of degree h-1. The kernel has dimension h (zero when h=0). If one reduced form is zero, then h=d and kernel is the entire other coefficient slot, still dimension d. Hence
    h=2d-rank_k(Sbar).
As S has integral entries, its determinant is the homogeneous resultant up to sign. Smith diagonalization over the DVR gives v(det S)=sum of the nonnegative invariant-factor valuations, of which exactly h are positive. Thus h<=v(det S), and good reduction iff v(det S)=0. In particular for primitive integral F,G over Z, sum_p h_p log p <= log |det S|, using ordinary prime factorization (nonzero integer). If d=0, h=0 identically. This gives an effective finite bad-prime budget including zeros at infinity and is independent of the generalized rank-module height. At non-primitivity one must first normalize or exclude primes dividing the common coefficient content; the statement is not about arbitrary nonprimitive presentations.

## 3. Reconstructing the candidate's reduction step (conditional)

ModP/ParabolicBundle/Reduction 44–119 uses multiplication by local parameters, rank-preserving section reduction, monotonicity and rank-nullity to obtain the reduced subbundle map; no assumption that intersections commute with reduction. For finite-degree steps with integer weights (128ff), reduce x.sections(e) intersect parabolicSections(e) into the corresponding special-fibre intersection. The preserved dimension is a lower bound for the dimension of that larger intersection. Subtract both dimensions from the same rank-times-e quantity; since the reduced dimension is larger the deficit is smaller. The asserted asymptotic section-deficit formula converts this to a larger parabolic degree, then Lovasz integration extends the comparison to finite filtrations. This chain is valid conditional on rank-module construction, degree/section formula and finite Lovasz identity. Shatz and Fernandez Herrero do not replace these.

Reduction 99–120: choose integral approximations to the weights and representative finite filtrations with lower bounds c_k tending to the limiting parabolic degree. Each reduced representative has finite degree and scaled parabolic degree >=c_k. The representation characterization yields the limit inequality and finiteness. At empty set gives degree after <= degree before. Reduction 157–182: finite-stage inequality Dbar_k<=D_k-(con_k-disc_k) after dividing by positive k!, then pass via DegreeLE using convergence of the three bounding quantities, not convergence of all actual degrees. DiscPairing 90–147 uses the Rees gain bounds and Cesaro of the difference of section deficits; conditional on both finite-stage gain bounds, asymptotic section-deficit limit and jet-pairing representation, the inequality direction is correct. No uniform convergence in the prime or independent existence of the limit model follows.

## 4. Reconstruct and refine Conditions 122–156

Write q=p>0, 0<=t<t', d bound, d' hub offset, g the reduced constant-fibre pairing, E=d-d'. All assumptions remain: finite degree, distinct auxiliary residues, hub at infinity, q linear conditions, cap on every fibre, and local/constant inner-product bounds. Apply semicontinuity to hub plus q residue representatives. Infinity's local term is bounded by q*t*g+deg(reduced), canceling degree exactly. Local contacts of scaled weights at q nodes are each <=t'(c'+c-g). Therefore
    q(t'-t)(g-c) <= E.
Apply hub plus the single target condition at u:
    b-con <= E+q*t*(g-c).
Combining gives b-con <= t'*E/(t'-t). Both multipliers are nonnegative; E need NOT be assumed nonnegative in the algebra. For E=0 all conditions survive, and for t=0 the error is E; the hypothesis t<t' is essential for the division.

Refinement: let r_i=t'(c'+c-g)-con_i >=0 be the actual finite cap slack at each auxiliary node, and let R=sum_i r_i. The same balance retaining actual local contacts yields q(t'-t)(g-c)<=E-R, and hence
    b-con <= (t'*E-t*R)/(t'-t).
R is a measurable nonnegative defect if the contacts are known; not a claim it is strictly positive. At the scalar-inequality level the original coefficient t'/(t'-t) is optimal: choose g-c=E/[q(t'-t)] and b-con=E+qt(g-c). Both constraints saturate (not claiming a geometric realization), so an improved universal constant requires more information.

Good reduction (168–183): degree_red<=degree_original<=d<=degree_red forces equality throughout. Apply singleton condition before and singleton semicontinuity after to obtain b<=con<=con_red, independently of hub/cap. Without equality loss cannot be omitted; section 1 provides an example. No circular use of good reduction to establish good reduction.

## 5. Exact finite checks

Python 3.12.16, SymPy 1.14.0, seed 901. 1,600 candidate pairs, rejecting jointly nonprimitive mod p or zero determinant; 1,466 valid pairs, 572 positive losses, 31,480 local comparisons (each checks both inequalities), 1,466 global multiplicity budgets and determinant-valuation comparisons. All exact, no floating approximation except infinity sentinel. Test script below; these checks are corroboration, not the proof.

```python
from random import Random
from math import comb
from sympy import Matrix, Poly, symbols
X=symbols("X")
rng=Random(901)
def vp(n,p):
    if n==0:return float("inf")
    a=0
    while n%p==0:n//=p;a+=1
    return a
def order(A):
    return next((i for i,a in enumerate(A) if a),float("inf"))
def shift(A,s):
    return [sum(A[j]*comb(j,i)*s**(j-i) for j in range(i,len(A))) for i in range(len(A))]
def gauss(A,p):
    return min(vp(a,p)+i for i,a in enumerate(A))
def gcd_degree(F,G,p):
    f=Poly(sum(a*X**i for i,a in enumerate(F)),X,modulus=p)
    g=Poly(sum(a*X**i for i,a in enumerate(G)),X,modulus=p)
    d=len(F)-1
    return int(f.gcd(g).degree()+min(d-f.degree() if not f.is_zero else d,
                                     d-g.degree() if not g.is_zero else d))
def matrix(F,G):
    d=len(F)-1
    return Matrix([[A[i-j] if 0<=i-j<=d else 0 for A in (F,G) for j in range(d)]
                   for i in range(2*d)])
counts=[0,0,0,0]
for p in [2,3,5,7]:
    for d in [1,2,3,4]:
        for _ in range(100):
            F=[rng.randrange(-p,p+1) for _ in range(d+1)]
            G=[rng.randrange(-p,p+1) for _ in range(d+1)]
            if not any(a%p for a in F+G):continue
            det=int(matrix(F,G).det())
            if not det:continue
            h=gcd_degree(F,G,p)
            assert h<=vp(det,p)
            counts[0]+=1
            counts[1]+=bool(h)
            loss=0
            for s in [*range(p),None]:
                A,B=(F[::-1],G[::-1]) if s is None else (shift(F,s),shift(G,s))
                hi=min(order([a%p for a in A]),order([a%p for a in B]))
                a,b=rng.choice([(1,0),(0,1),(1,1),(1,-1)])
                C=[a*y-b*x for x,y in zip(A,B)]
                n=order(C)
                nbar=order([c%p for c in C])-hi
                depth=min(gauss(A,p),gauss(B,p))
                D=gauss(C,p)-depth
                assert depth<=hi
                for w in [1,2,3,5]:
                    con=min(w,n); red=min(w,nbar); disc=min(w,D)
                    assert con<=red+hi and con<=disc+hi
                    counts[2]+=1
                loss+=hi
            assert loss<=h
            counts[3]+=1
print("pairs, positive drops, local comparisons, global degree budgets:",counts)
```

## Status and next

Proved exact ordinary finite degree-drop formula, contact-loss bounds with sharp examples, and resultant budget; condition balance and refined slack reconstructed conditionally. No Lean/lake executable in this environment, no kernel validation. Generalized Rees gain, section asymptotics, and rank-module existence remain unestablished by this increment. Next: pinned New/Lift/Pencil/CheapestLifts.lean, Profiles.lean, Pairs.lean, specifically verify existence/degree-infimum attainment and interpolation, then transfer slack. Non-tree seed, ERH and BSD independently unestablished; no decisive global gap proved. No cryptography targets or attack work.
