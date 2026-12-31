# BSD dependency audit 209 — Jensen, flag selection and cancellation to point-insertion inequality

Date 2026-12-31 (America/Chicago). Continues audit 208. Candidate uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed), §7.5.12 pp.473–475 through (7.7), Theorem 7.29 p.452. Historical baseline through 2026-12-18 unchanged. No generalized-category assumptions upgraded to independent results.

## 1. Ordinary CAT(0) induction with an explicit rate

Historical citation checked: K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Mathematics 338 (2003), 357–390, Props.4.3–4.4, Def.4.6, Thm.4.7 and Thm.6.2, https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf (PDF printed pp.14–17,24–25). Hypotheses: global NPC (=complete CAT(0)) space, finite second moment for the inductive mean estimate, independent identical draws; Jensen for lsc convex functions with defined integral. The manuscript needs concave degree, so apply to its negative in the ordinary case. This does not give legal internal geodesic paths.

Let b minimize E d²(V,b), σ²=E d²(V,b), V_h iid. Define D_1=V_1 and D_h=(1−1/h)D_{h−1}⊕(1/h)V_h, where ⊕ denotes geodesic interpolation. CAT(0) gives
    d²(D_h,b)≤(1−1/h)d²(D_{h−1},b)+(1/h)d²(V_h,b)−((h−1)/h²)d²(D_{h−1},V_h).
The variance inequality, conditioning on preceding draws, bounds the last squared distance from below by σ²+d²(D_{h−1},b). Multiplication by h² and expectation gives h² e_h≤(h−1)²e_{h−1}+σ², e_h=E d²(D_h,b). Since e_1=σ², e_h≤σ²/h. If a concave degree g is L-Lipschitz on the relevant box, g(D_h)≥h⁻¹Σ g(V_j) pathwise. Hence g(b)≥E g(V)−Lσ/√h, by Cauchy–Schwarz. This is a finite quantitative alternative to a limit argument, and suffices for precision δ when h≥(Lσ/δ)².

In the candidate, V_h sampled from sign orbit of α(1_C−1/2), α=N/T (audit 206). If g=deg_mod is concave, sign-invariant and homogeneous for positive scaling, E g(V)=α g(1_C−1/2); divide Jensen by N to get deg_mod(Zrec)/N≥deg_mod(1_C−1/2)/T. With finite h the error is Lσ/(N√h). For generalized flags the required conditions are simultaneous legal paths of length h, exact positive-primitive updates and nesting, lawful conditional expectations, finite variance bound in residue order and the ability to choose h giving any required precision while hN log 2 stays f-moderate. The last bound counts at most 2^(hN) sign paths, not hN paths. This is the precise outstanding budget/realization obligation; the ordinary Sturm theorem alone does not discharge it.

## 2. Rounding, goodness, and selecting a fixed representative

In a finite flag with ordered scores, rounding every score by the same uniform offset θ∈[0,1) to mesh δ using δ floor(x/δ+θ) preserves ordering, and E rounded score=x. For scores constrained nonpositive, the rule never creates positive scores. Flag degree is linear in scores on its adapted flag chain (even for modified degree), hence its expectation unchanged; some offset gives no smaller degree. Every score moves at most δ, so d² per normalized rank changes by at most δ² for the rounding perturbation itself (combine with previous distance via triangle inequality or (a+b)²≤2a²+2b²). Active cuts in the rounded flag occur across intervals at least δ wide. Extending this to uniform legal approximation and sample-dependent choice of offsets remains conditional.

Goodness cannot be deduced from an expectation alone. Need per-sample lower bound for rounded ordinary degree. The centered degree identity of audit 208 gives one if each quotient degree and sum of core bar masses are R-moderate uniformly, the graph violation negligible and the torsion cokernel nonnegative; do not use only expected (7.9). If nonpositive score box [l,0], per-cut degrees upper bounded by ε, whole degree absolute ≤ε, and sum of component ordinary degrees ≥−A, then for any active cut U of any component with interval length Δ≥δ, remove its term in layering and upper-bound all other terms. This gives
    Δ deg U ≥ −A−2N|l|ε,
so deg U ≥−(A+2N|l|ε)/δ. Together with the upper bound, all active cut degrees are R-moderate when A,N,|l|,δ⁻¹ are. Whole/zero cuts handled separately. This explains why common mesh ≍R⁻⁶ and the ordinary lower bound matter; it does not furnish the candidate's uniform clipped-degree upper bound or k-invariant representatives.

Selection lemma: on the finite probability space of sample and uniform component, assume E d²(Z_s,Y)≤e, H(Z_s)≥−κ, E H(Z_s)=M which is B-moderate (κ nonnegative). For 0<e<1, discard d>e^(1/4); discarded probability q≤√e. Conditional expected H on retained set is at most (M+κq)/(1−q). Thus one retained Z has d(Z,Y)≤e^(1/4) and H(Z)≤M+(M+κ)√e/(1−√e). If e=0, all positive-probability points have d=0 and one has H≤M. This verifies p.474 with uniform error requiring e negligible at B, not merely infinitesimal if M grows. The selected Z is fixed thereafter; expected mean d1(Z_s,Z)≤√e+e^(1/4) in normalized dimension one using d1≤d. No independence between the original optimizer and records is required for this distance estimate.

## 3. Bar contribution: sign, contraction, integrated excess, and error

For a torsion bar D of mass m and a prescribed high cut H, violation of U equals len(Ubar)−len(Ubar∩Hbar), i.e. −⟨1_Ubar,D_record⟩ where D_record scores 0 on Hbar and −1 on quotient. Applying degree modification to a general flag includes its bottom score times whole violation. Thus d_mod(F)−d(F)=⟨Fbar,D_record⟩; in particular it is nonnegative for nonpositive scores. For split flags sum these identities over disjoint bars. This verifies the sign in p.474.

If good-cut reduction has len(Ubar)=m rank U, monotonicity yields (U∩W)bar⊂Ubar∩Wbar and so
    len Ubar+len Wbar−2len(Ubar∩Wbar)≤m(rank U+rank W−2rank(U∩W)).
Integrate over thresholds in a common score box to bound d1 after reduction by m times d1 before reduction. The same inequality holds with uniform additive reduction errors. If total mass per core component is uniformly ≤C_B, multiplying the preceding selection mean distance by C_B bounds the cost of replacing the random flag by the fixed Z in all binary pairings. C_B=O(Σ_i n_i r_i/T)=B-moderate in the candidate; no product-of-expectations shortcut or unjustified independence required. Actual mass errors and transport errors must be controlled uniformly.

For negative flags F,G, with bottom scores a,b≤0, pairing equals the integral on [a,0]×[b,0] of colength of the join of their threshold cuts (independent binary representations, audit 208). On a bar, subtract nominal mass times generic colength. With proportional lengths for good reductions, the excess equals the excess intersection length. For disjoint bars its total is bounded, assuming Def.7.41, by the integrated degree defect deg(U+W)+deg(U∩W)−deg U−deg W. If the first two degrees ≤ε, the integrated upper bound is
    2ε|a b|+|b|(H(F)+a deg V)+|a|(H(G)+b deg V).
This follows from H(F)=−a deg V−∫_a^0 deg F_q dq; no missing bottom term. If transported G has H controlled by B^C(1+R/j²) from smaller-gate inverse-pole bound and all score intervals B-moderate, the excess is O(B^C'(1+R/j²)) for some fixed C'. The factor T/N=1/R gives O(B^C'(1/R+1/j²)), negligible for j≈R^(1/10) and B power-separated below R. This explicitly gives the claimed error subject to the gate and reduction bounds.

For packet i, uniform marginal sheet law and threshold integration multiply the n_i summands by T/n_i after replacing Z_s by fixed Z. Mean over N core sheets yields prefactor T/N. At fixed charge sheet there are N core bars of nominal mass r_i/T; after multiplying by prefactor the generic contribution is r_i⟨Z,W_i⟩, conditional on gate cancellation and the common cut-compatible transport. Replacing Z by Y in this generic pairing uses d1 bound times max absolute score of W_i and bounded r_i, hence negligible under the stated scale separation. Assumptions needed for disjointness after removal, coarsening exactness, legal threshold family and uniform error summation have not been proved independently.

Combining E ordinary degree/N=−E H(Z_s)≤−H(Z)+selection error, these packet terms, Jensen and (7.9) yields
    Σ_i H(A_i) ≥ H(Z) − Σ_i r_i⟨Y,W_i⟩ + Σ_{i<j} r_ij⟨W_i,W_j⟩ −ε_total
where ε_total includes Jensen, selection, replacement, excess, gate, rounding and audit 208 errors. This is exactly the conditional p.474 inequality; individual convergence of all errors with B-scale is required.

## 4. Exact cancellation independent of arithmetic realization

Let π_i>0 sum to 1 and r_ij=r_ji with r_ii=0, E_j r_ij=r_i+S', S'=E_i r_i. The latter holds for symmetric z and squared canonical heights (audit 205) before standard parts. In a metric cone with homogeneous pairing via polarization 2⟨V,W⟩=||V||²+||W||²−d²(V,W), put V_i=U_i−B, V*=τY, W_i=(π_i/τ)V_i, X*=V*+B, assuming simultaneous central translations preserve distance and energy. From unrestricted maximization of −||Y||²/2+Σ⟨W_i,Y⟩−J(Y), take positive scalars λ around 1, using positive homogeneity of J. Differentiation of the scalar quadratic gives
    Σ_i⟨W_i,Y⟩=||Y||²+J(Y).
This also holds at Y=0 with J(0)=0. Multiplying by τ² and using J(X*)=τ J(Y) gives E⟨V_i,V*⟩−||V*||²=τ J(X*). A constrained radial maximum at a boundary would not suffice.

The pairing term P after multiplying by τ equals
    P=τ⁻¹[−E_i r_i⟨V*,V_i⟩ + (1/2)E_ij r_ij⟨V_i,V_j⟩].
The half factor arises because the pair sum i<j counts each unordered distinct pair once. Expand
    Q=S'J(X*)+(1/(2τ))E[(r_i+S') d²(V_i,V*)]−(1/(4τ))E[r_ij d²(V_i,V_j)].
Coefficients of ||V_i||² cancel exactly by E_j r_ij=r_i+S'. The remaining Q−P=S'J(X*)+(S'/τ)(||V*||²−E⟨V_i,V*⟩)=0. No bilinearity of arbitrary flag pairings or Hilbert structure is used, only polarization and homogeneity for positive scales. It is vital that this is exact before limits: translations by B can give huge norms. If row identity has errors δ_i, the uncancelled term is −E δ_i||V_i||²/(2τ), so infinitesimal δ_i without a norm-weighted error bound is insufficient.

Under regularity/recovery assumptions, LHS τΣ H(A_i) has standard part E h_{z l^T}(F); the distances, r_i, r_ij, J(X*) are bounded in the common finite-distance component. Hence τ H(Z) bounded above. For nonpositive Z the translated τZ+B has scores ≤B. Lower clamping to −B changes H by the integral from its old bottom to −B of (deg cut−deg V), nonpositive up to ≤removed interval length times (uniform upper cut-degree bound+|deg V|). This is negligible with B-moderate box and upper error negligible at B. Translation adds only −B deg V to H; scaling gives τ H(Z). Clamping is contractive for distance to in-cap X*, so the result represents X; then h(X)≤st τH(Z). These are conditional representative/degree properties, not an independent proof of regularity. Taking standard parts after the exact cancellation yields precisely (7.7) at P=0, with general P conditional on the insertion action/isometric invariance. No exchange of unbounded norm standard parts was made.

## 5. Exact non-Hilbert metric checks

Tested the complete CAT(0) metric tripod (three nonnegative rays glued at origin, cross-branch distance r+s), with rational distances. For four uniform distributions on three points, enumerate all iid paths up to length 7 (13,116 paths); all 28 averaged variance bounds pass, 24 strict. This is more than a Euclidean test: inductive means depend on draw order. Next use four symmetric scalar parameters z=(−2,−1,1,2), two symmetric probability laws, every allocation of four flag surrogate points among origin and radii 1,2 on each ray, two τ values and two nonnegative ray-linear homogeneous J costs. Solve the maximization exactly on rays, check radial identity and polarization cancellation for all 19,208 cases. Tripod is a surrogate for the homogeneous metric cone, not a model of the full flag category. Total 19,236 averaged-bound/cancellation parameter checks, no floating error or Lean run. Reproduce with Python 3:

```python
from fractions import Fraction as F
from itertools import product
# Tripod, points represented by branch index and nonnegative rational radius.
O=(0,F(0))
def pt(i,r): return (i,F(r)) if r else O
def dist(a,b):return abs(a[1]-b[1]) if a[0]==b[0] else a[1]+b[1]
def geo(a,b,t):
    t=F(t)
    if a[0]==b[0]:return pt(a[0],(1-t)*a[1]+t*b[1])
    s=t*dist(a,b)
    return pt(a[0],a[1]-s) if s<=a[1] else pt(b[0],s-a[1])
def pairing(a,b):return (a[1]**2+b[1]**2-dist(a,b)**2)/2
def optimum(V,p,tau,J):
    # maximize -||Y||^2/2+sum p_i <V_i,Y>/tau - J(Y) over rays
    slopes=[sum(w*pairing(v,pt(k,1)) for v,w in zip(V,p))/tau-J[k] for k in range(3)]
    k=max(range(3),key=lambda k:slopes[k])
    return pt(k,max(F(0),slopes[k]))
paths=0; means=0; strict=0
for lens in ((1,1,1),(1,2,4),(1,2,3),(3,1,1)):
    V=[pt(i,r) for i,r in enumerate(lens)];p=[F(1,3)]*3
    b=optimum(V,p,F(1),[0]*3)
    sig=sum(w*dist(v,b)**2 for v,w in zip(V,p))
    for h in range(1,8):
        err=F(0)
        for seq in product(V,repeat=h):
            x=seq[0]
            for j,v in enumerate(seq[1:],2):x=geo(x,v,F(1,j))
            err+=dist(x,b)**2
            paths+=1
        err/=3**h
        assert err<=sig/h
        strict+=err<sig/h;means+=1
# Exact polarization cancellation with symmetric z support and arbitrary flag allocation.
z=[F(-2),F(-1),F(1),F(2)]
r=[x*x for x in z];R=[[ (x-y)**2 for y in z] for x in z]
pts=[O]+[pt(k,a) for k in range(3) for a in (1,2)]
n=0
for p in ([F(1,4)]*4,[F(1,3),F(1,6),F(1,6),F(1,3)]):
    S=sum(w*x for w,x in zip(p,r))
    assert all(sum(p[j]*R[i][j] for j in range(4))==r[i]+S for i in range(4))
    for V in product(pts,repeat=4):
        for tau in (F(1,2),F(2)):
            for J in ((0,0,0),(F(1,2),F(1,4),F(1,3))):
                Y=optimum(V,p,tau,J);X=pt(Y[0],tau*Y[1]);cost=J[X[0]]*X[1]
                W=[pt(v[0],p[i]*v[1]/tau) for i,v in enumerate(V)]
                assert sum(pairing(w,Y) for w in W)==Y[1]**2+J[Y[0]]*Y[1]
                lhs=tau*(-sum(r[i]*pairing(Y,W[i]) for i in range(4))+sum(R[i][j]*pairing(W[i],W[j]) for i in range(4) for j in range(i+1,4)))
                rhs=S*cost+sum(p[i]*(r[i]+S)*dist(V[i],X)**2 for i in range(4))/(2*tau)-sum(p[i]*p[j]*R[i][j]*dist(V[i],V[j])**2 for i in range(4) for j in range(4))/(4*tau)
                assert lhs==rhs;n+=1
print("inductive paths",paths,"mean-square bounds",means,"strict",strict)
print("cancellation cases",n,"total bound/cancellation checks",means+n)
```

## 6. Disposition

Independently established ordinary CAT(0) variance rate, concave Lipschitz Jensen approximation, flag mesh/selection estimates, and exact cancellation to the formal RHS of (7.7), including error sensitivities. Conditional reconstruction of §7.5.12 pp.473–475 through (7.7) completed. Strict clipped heart, admissible long internal paths, generalized legality, bar/atlas estimates, simultaneous recovery and regularity remain unestablished. Next p.475 remainder Theorem 7.29: symmetric two-point limit and midpoint-to-quadratic polynomial (check dyadic scaling, nonnegativity, descent through null directions), then §7.5.13 pp.475 onward Cor.7.32 family calibration. No decisive global contradiction; generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished.
