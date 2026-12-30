# Audit 179 — staircase pairing and affine gauge

Date 2026-12-29 (America/Chicago). Base main 997445602096da70cbbd8499e516c167fa3ed4a2. Read RESEARCH_CHARTER.md, research-log/2026-12-29.md and audit 178 first.

## 1. Sources and scope

Newer candidate: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed), printed pp.387–389, Definition 6.32, (6.10), §6.3.5. Rechecked pp.379–383 (6.6)–(6.8), Theorem 4.16 pp.125–126, Lemma 6.12 pp.360–361, §6.3.3 and (4.3); read ahead through p.393. Newer [34] candidate Sha manuscript pinned openai/math commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52. Checked lines 11900–12013 on concavity and four-point comparison, 12065–12091 on binary pairing, 12300–12445 on truncated leakage and Lipschitz tests. These results require the candidate category's legal lattices, length laws and specialization; not independent foundations.

Historical pre-2026-12-19 comparator: E. H. Lieb and M. Loss, *Analysis*, 2nd ed., AMS 2001, Theorem 1.13 (layer cake), pp.25–26; public PDF https://fs.namln.org/Lieb%2C%20Loss%2C%20Analysis.pdf#page=45. The theorem integrates nonnegative superlevel measures; for signed score differences the finite common-threshold integral below avoids subtracting divergent terms. I.D. Berg and I.G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geom. Dedicata 133 (2008), 195–218, DOI https://doi.org/10.1007/s10711-008-9243-3, institutional record https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ ; metric Cauchy–Schwarz in geodesically connected CAT(0) spaces. Explicit formula and attribution to Corollary 3 also checked in P. Preechaslip, Filomat 34:4 (2020), 1349 equations (12)–(13), https://www.pmf.ni.ac.rs/filomat-content/2020/34-4/34-4-23-7552.pdf#page=3. This historical theorem does NOT prove that manuscript flag spaces are CAT(0). Baseline files unchanged.

## 2. Finite staircase and conditional product formula

Work first in a finite apartment with normalized positive length. Indices j=0,...,J-1 (J=2nR), l=0,...,N-1 (N=nt). Let return score Y have law nu, trace m. Assume the joint mass on each sector/layer atom and score subinterval is exactly (sector share)*(layer share)*nu(score subinterval). This is the product premise asserted on p.387 via Theorem 4.16(1) and Lemma 6.12; it is verified here as a conditional finite implication, not from the generalized category.

Let D(j,l) be the bounded coordinatewise nondecreasing staircase, and M the mask l>=h(j). Then
    beta(M,Y+D)= (1/(JN)) sum_{j,l} 1_{l>=h(j)} (m + D(j,l)).
Proof: disjoint joint masses telescope or integrate by finite summation on the common refinement into sector, layer and score parts. Each contribution is its unnormalized mass times score. No division by the length of any piece is needed, including vanishing pieces. Given levels d_0<...<d_q, exactly
    D = d_0 + sum_{i=1}^q (d_i-d_{i-1}) 1_{D>=d_i}.
Each upper set is a nested suffix in both variables. This is a standard-finite sequence when the sector/layer partition is standard finite, so if each cut satisfies (6.6) and the starting flag is reachable, Definition 6.26 makes Y+D reachable. A single lower triangular invertible matrix on ordered position factors at fixed layer preserves each upper cut: the image of an allowed column j has nonzero components only at i>=j, still allowed. Inclusion is equality by invertibility (or triangular inverse). The Newton matrix fixes the replica only under the stated spectator invariance. This distinguishes the D-cut from the probe mask: the matrix need not fix the mask, it carries it to the plain code.

Necessity of joint proportions: in J=2,N=1 with return scores +1,-1 at positions 0,1 respectively, take the suffix mask selecting only position 1 and D=0. Global mean is zero and mask mass 1/2, but true pairing is -1/2, not zero. Marginal length equality alone cannot prove (6.10). Likewise the matrix [[1,1],[0,1]] fails to preserve the suffix line spanned by the second vector; the lower triangular direction matters.

## 3. Relative pairing, change of order and uniform bounds

For finite subspaces, or a modular length lattice, let normalized length be L. At threshold t let A=X_t, B=Y_t, C=A intersect B, Q fixed probe. Put
    a=L(Q intersect A)-L(Q intersect C), b=L(Q intersect B)-L(Q intersect C).
Both nonnegative and a<=L(A)-L(C), b<=L(B)-L(C), by the injections of subquotients (Q intersect A)/(Q intersect C) into A/C, etc. Therefore |a-b|<=a+b<=L(A)+L(B)-2L(C). Integrating over a common threshold interval covering both score lists gives
    |beta(Q,X)-beta(Q,Y)|<=d1(X,Y).
This is valid for signed scores: the constant baseline cancels before integration. No simultaneous apartment for Q,X,Y is necessary. In particular, changing two endpoints by d1 errors e_X,e_Y changes the relative pairing by at most e_X+e_Y.

For changing the probe itself, with normalized symmetric discrepancy delta=L(P+Q)-L(P intersect Q), the binary flag distance satisfies d2(1_P,1_Q)^2=delta. Under the CAT(0) four-point inequality,
    |(beta(P,X)-beta(P,Y))-(beta(Q,X)-beta(Q,Y))| <= sqrt(delta) d2(X,Y).
This follows from the metric quasilinearization formula since the squared norms cancel. Over a probability packet, Cauchy–Schwarz bounds the mean absolute error by sqrt(E delta)*sqrt(E d2(X,Y)^2). Thus a vanishing mean code discrepancy and bounded relative RMS suffice, without bounded absolute scores. The candidate's actual CAT property remains a premise. This also explains why a pointwise o(1) with no bound on relative RMS would not suffice.

Reconstruct the order change on pp.387–388 explicitly. Let X_i be the flag at endpoint i with staircase in its chosen order, X_* the common zero-staircase reference (same phase and return parameters) for both orders, M_i the corresponding sorted mask, P fixed probe. Apply (6.7) separately to (P,X_i,X_*) and (M_i,X_i,X_*); this is permitted by (6.6), reachability, uniform integrability of squared score differences and the proved standard-finite decomposition, conditional on actual candidate premises. Denote the two mean transfer errors by e_{Pi},e_{Mi}.

On a lens for order i the insertion-dependent gauge G(r0)^-1 U^k fixes the mask and D-cuts and sends P to the plain code within discrepancy delta_i. The gauge is fixed when varying the endpoint with insertion fixed. Replacing the gauged endpoints by their replicas costs at most twice the sum of their d1 approximation errors in the comparison of the two relative pairings. In these replicas the Newton isomorphism sends M_i to the code and fixes both replicas including their staircase. The conditional identity is then exact. By the previous inequalities, in packet mean the error for a single order is at most
    e_{Pi}+e_{Mi}+sqrt(E delta_i)*sqrt(E d2(X_i,X_*)^2)+2 E(e_{Xi}+e_{*i}),
with d2 evaluated after gauge before replica replacement. The reference can be the same for both orders because the zero-staircase replica is assumed order independent; the permutation of positions sending one mask to the other fixes it. In ordinary product coordinates the reference term is m_* times the total mask mass, unchanged when reordering its list of thresholds. Subtract the two anchored equations: their left sides subtract to beta(P,X_2)-beta(P,X_1), with the reference cancelling; the ordinary reference terms also cancel. This establishes the stated order change conditionally, with sum of the two individual error bounds and the radial error below. It does not assert invariance of an absolute, potentially unbounded pairing. Packet length and gauge invariance, common reference actual existence, and actual specialization (6.7) still need independent validation.

## 4. Radial reweighting lemma (independent finite proof)

Suppose ordinary lengths on a radial piece have positive weights w_o, horizontal lengths are the same elemental lengths multiplied by densities f in [a,b], 0<a<=b, and normalize each measure by its total. Then normalized density f/E_o f lies in [1/rho,rho], rho=b/a. For the increments a(t),b(t) from the common meet in §3 the absolute normalized change in their signed difference upon reweighting is bounded by (rho-1) times their ordinary sum. Integrating proves
    |(beta_h(Q,X)-beta_h(Q,Y))-(beta_o(Q,X)-beta_o(Q,Y))|
           <= (rho-1)*d1_o(X,Y).
Here the normalization and density comparison must apply to every relevant cut subquotient, not merely total length. More generally the same inequality follows whenever horizontal length on each subquotient lies between (1/rho) and rho times ordinary normalized length. For several radial pieces sum with their common global weights; if global weights differ they require a separate comparison of the same form. For fixed partition ratio tending to one and bounded averaged ordinary d1, the right hand side vanishes in the ordered limits. For the two anchored increments of §3 sum their separate d1 bounds. This proves the reweighting arithmetic of p.388 under its stated band-ratio length law. It is essential to reweight differences rather than individual pairings: weights (1/2,1/2) vs (1/2+1/n,1/2-1/n) and scores (n,0) give absolute trace difference 1 even as weight ratio tends to one. Taking X=Y makes the relative error exactly zero.

## 5. Affine integer gauge and explicit shear metric

Let m=nR be a positive integer, B>0, u_1,u_2 real, s0>0, 0<tau<=1. Set D0=max(2,floor(2|u_2-u_1|/(tau sqrt(s0)))+1). For chunks [0,m-1] and [D0*m,(D0+1)*m-1], real affine function K(j)=Bu_1+B(u_2-u_1)j/(D0*m) has K(j)/B within |u_2-u_1|/D0<tau sqrt(s0)/2 of its chunk target. Nearest-integer rounding of intercept and slope gives integer affine k with
    max_chunk |k(j)/B-u_i| <= |u_2-u_1|/D0 + (1+(D0+1)m)/(2B).
Hence the requested tolerance follows whenever (1+(D0+1)m)/B <= tau sqrt(s0). W=D0+1 independent of R; this remains true for equal times or negative shifts. Asymptotically the rounding term vanishes at fixed tau,D0,R and positive standard s0 under m/B=o(1); for varying s0 the stronger scaled condition (m/B)/sqrt(s0)=o(1) is sufficient, not automatic from m/B=o(1) alone. On external slots of Lemma 6.33 one must take the slot's internal limit first or control this quotient uniformly. This is a concrete hypothesis check, not a counterexample to the paper's scale regime.

For the positive row matrix D(theta)=[[h+v theta^2,v theta],[v theta,v]], h,v>0, explicitly det D(theta)=hv. The relative matrix D(alpha)^(-1)D(beta) has determinant 1 and trace 2+(v/h)(beta-alpha)^2. Its eigenvalues are e^r,e^-r with cosh r=1+(v/(2h))*(beta-alpha)^2; they are positive by conjugation to a positive symmetric form. With the manuscript's metric delta^2=sum log^2 eigenvalues from p.125, exactly
    delta^2=2 arcosh(1+(v/(2h))*(beta-alpha)^2)^2 <= 2(v/h)*(beta-alpha)^2.
The inequality follows from cosh r>=1+r^2/2. This gives uniform global shear Lipschitz constant sqrt(2v/h), and the speed is constant (the quotient depends only on beta-alpha). On every frequency s>=s0, shear difference |k/B-u|/sqrt(s)<=tau yields ordinary d1 error <=sqrt(2v/h)*tau+o(1), conditional on the manuscript's RMS metric identification (4.3), §6.3.3.

Write C_i for coarser marker with shift k_i-l_i and eta_v b^2 in [Delta,4Delta]. Lemma 6.12 gives conditional marker replacement error O(vc0 Delta); the pole estimate on p.388 then yields
    pole(C_i)/mu <= r_alg (tau+|u_i-l_i/B|/sqrt(s0))^2/Delta.
Gauge transport is exactly T=C_2^-1 T0 C_1: for any graph vector (x,T0 x), applying C_1^-1 direct sum C_2^-1 gives (y,T y) with y=C_1^-1 x. Invertible transports preserve modular lengths and graph discrepancy if length invariant. The degree loss is at most the sum of inverse-marker poles only given the source integral comparison/degree law; ordinary invertibility does not establish that law.

Combine two alignment errors by triangle, plus audit 178's capped comparison 8 c t/R+o(1) at fixed cap c. On thin slot with l_i/B-u_i=o(sqrt(s0)), choose tau=Delta>0, so normalized marker pole per end <=r_alg tau+o(1) for fixed tau, and alignment O(vc0 tau)+sqrt(2v/h)tau+o(1). Then W fixed; choose standard dyadic R small enough that R log(2W)/s0 is arbitrarily small (positive standard s0). At fixed R, infinitesimal t gives t/R=o(1); (t/s0)log(2/L) must vanish separately as in (6.8). This order does not exchange the slot limit with tau->0 or R->0. Thus the degree and capped-error scale arithmetic is consistent conditional on the separated pole bound, actual deep graph construction and legal transport. No assertion of independently proving all of Proposition 6.16.

## 6. Exact reproducibility controls

Python standard library, deterministic seed 179. All 4,096 triples of subspaces of F_2^3; 1,000 normalized radial weight controls; 400 randomized product staircase identity/decomposition cases (23,559 suffix checks); 19,546 rounded affine gauge point checks; 1,000 relative shear trace/determinant checks. All passed with exact arithmetic; the analytic arcosh bound is proved, not approximated numerically. No cryptography, no Lean or CI, no rounding error beyond intentionally rounding the gauge and rigorously bounding it.

```python
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(179)
# All subspaces of F_2^3, represented as sets of bit vectors.
subs={frozenset([0])}
for _ in range(3):
    for S in list(subs):
        for v in range(8):
            subs.add(S | frozenset(x^v for x in S))
dim=lambda S:len(S).bit_length()-1
count=0
for P,A,B in product(subs,repeat=3):
    M=A&B
    a=dim(P&A)-dim(P&M)
    b=dim(P&B)-dim(P&M)
    assert 0<=a<=dim(A)-dim(M)
    assert 0<=b<=dim(B)-dim(M)
    assert abs(a-b)<=a+b<=dim(A)+dim(B)-2*dim(M)
    count+=1
print("intersection increments",count)
# Random weighted pieces; arbitrary signed increments with cut-like bounds.
count=0
for _ in range(1000):
    N=rng.randrange(1,9)
    masses=[rng.randrange(1,12) for _ in range(N)]
    w=[F(rng.randrange(1,10),3) for _ in range(N)]
    o=[F(m,sum(masses)) for m in masses]
    h=[m*v/sum(a*b for a,b in zip(masses,w)) for m,v in zip(masses,w)]
    rho=max(w)/min(w)
    vals=[F(rng.randrange(-12,13),5) for _ in range(N)]
    assert abs(sum((a-b)*v for a,b,v in zip(h,o,vals))) <= (rho-1)*sum(a*abs(v) for a,v in zip(o,vals))
    count+=1
print("normalized radial weights",count)
count=0
for _ in range(400):
    J,L,K=[rng.randrange(1,9) for _ in range(3)]
    h=sorted(rng.randrange(L+1) for _ in range(J))
    Y=[rng.randrange(-9,10) for _ in range(K)]
    D=[[F(j*2+l,3)-2 for l in range(L)] for j in range(J)]
    levels=sorted({x for row in D for x in row})
    for j,l in product(range(J),range(L)):
        assert D[j][l]==levels[0]+sum(b-a for a,b in zip(levels,levels[1:]) if D[j][l]>=b)
    beta=sum(Y[k]+D[j][l] for j,l,k in product(range(J),range(L),range(K)) if l>=h[j])/F(J*L*K)
    formula=sum(F(sum(Y),K)+D[j][l] for j,l in product(range(J),range(L)) if l>=h[j])/F(J*L)
    assert beta==formula
    for axis in range(K):
        # Reference pairing only depends on total mask mass, not position order.
        rng.shuffle(h)
        assert sum(Y[axis] for j,l in product(range(J),range(L)) if l>=h[j])==Y[axis]*sum(L-x for x in h)
    # Any lower triangular invertible matrix across positions preserves each upper staircase cut.
    for cutoff in levels:
        for l in range(L):
            selected=[j for j in range(J) if D[j][l]>=cutoff]
            assert all(i in selected for j in selected for i in range(j,J))
            count+=1
print("staircase suffix checks",count)
count=0
for _ in range(1000):
    u1,u2=[F(rng.randrange(-50,51),7) for _ in range(2)]
    root=F(rng.randrange(1,10),3)
    tau=F(1,rng.randrange(1,15))
    m=rng.randrange(1,20)
    D0=max(2,int(2*abs(u2-u1)/(tau*root))+1)
    B=int(F(1+(D0+1)*m,1)/(tau*root))+2
    a=round(B*u1)
    b=round(B*(u2-u1)/F(D0*m))
    for i,u in enumerate([u1,u2]):
        for j in range(i*D0*m,i*D0*m+m):
            err=abs(F(a+b*j,B)-u)
            assert err<=abs(u2-u1)/D0+F(1+(D0+1)*m,2*B)
            assert err<=tau*root
            count+=1
print("affine gauge points",count)
count=0
for _ in range(1000):
    h,v=[F(rng.randrange(1,20),rng.randrange(1,10)) for _ in range(2)]
    a,b=[F(rng.randrange(-20,21),7) for _ in range(2)]
    # D(a)^-1 D(b); trace and determinant via rational matrix entries.
    A=(h+v*a*a,v*a,v); C=(h+v*b*b,v*b,v)
    det=A[0]*A[2]-A[1]**2
    p=(A[2]*C[0]-A[1]*C[1])/det
    q=(A[2]*C[1]-A[1]*C[2])/det
    r=(-A[1]*C[0]+A[0]*C[1])/det
    s=(-A[1]*C[1]+A[0]*C[2])/det
    assert p*s-q*r==1
    assert p+s==2+v*(b-a)**2/h
    count+=1
print("shear trace/determinant",count)
```

## 7. Next obligation

Lemma 6.33 pp.389–392: fixed-column geodesic line, bounded-radius clipping exchange/height estimate, penalized height convexity and endpoint sublinear growth, midpoint gap to individual-prime hinge via [34] §7.5.5–6, reflection/CAT(0) and UI for second moment. In particular check the scaled gauge rounding premise when s0 varies, and justified order of slot, clipping and optimization limits. Generalized-category realization, actual joint product/length, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap identified. Historical baseline unmodified.
