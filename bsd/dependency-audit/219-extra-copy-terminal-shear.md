# Audit 219 — terminal shear and extra-copy penalty

2026-12-31 (America/Chicago). Continue from audit 218. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §7.6.7 pp.488–490; SHA-256 recomputed `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Also read §7.3.2/Theorem 7.12 pp.431–433, Lemma 7.13 p.433, §7.4 p.434 hypotheses, Definition 7.48 pp.482–483, §7.6.1 (7.11) pp.479–480, Theorem 6.8 pp.356–357 and Prop.6.16 p.373. Ordinary estimates proved below. Arithmetic/categorical realizations and the prior calibration remain conditional; historical baseline before 2026-12-19 unchanged.

## 1. Strong convexity and comparator change (p.489)

Let (M,d) be CAT(0), H convex along geodesics, and P_X(Z)=H(Z)+λd(X,Z)^2/2 (λ>0). This is λ-strongly convex. If Y is a δ-optimal point (P_X(Y)≤inf P_X+δ) and the geodesic from Y to Z is within the same admissible set, applying strong convexity at parameter 0<t<1 gives
P_X(Z)−P_X(Y)≥(λ/2)(1−t)d(Y,Z)^2−δ/t.
For exact optimality let t↓0. For δ>0 and d>0 with sqrt(2δ/λ)/d<1, optimize t to get a loss √(2λδ)d from λd²/2. More generally use any fixed t and take standard parts first if δ infinitesimal and d limited; then t↓0. Cannot drop δ/t when t tends to zero first. Example H=0, M=R, X=0, Y=√(2δ/λ) with Z=0 is δ-optimal but violates exact quadratic growth. For each fixed standard v the distances are limited by prior relative laws; take the standard part before v→∞ (do not take v internally unbounded simultaneously).

For four points the CAT(0) quasilinearization Cauchy–Schwarz inequality gives
|d(T,Z)^2−d(X,Z)^2−d(T,Y)^2+d(X,Y)^2|≤2d(T,X)d(Z,Y).
Combining exact quadratic growth with this mixed difference, and writing a=d(Z,Y), b=d(T,X):
P_T(Z)−P_X(Y)≥(λ/2)[a²+d(T,Y)^2−d(X,Y)^2−2ab]
≥(λ/2)[d(T,Y)^2−d(X,Y)^2−d(T,X)^2].
Include the growth error for approximate optimality. This proves the p.489 algebra without assuming a Hilbert space or a first variation formula. Use the previous conditional minimum at X_v,Y_v, whose benchmark P_Xv(Y_v) is independent of v because the row log-ratio and marker form differences are independent of v. Capped admissible geodesics, competitor transport and the common benchmark are real hypotheses, not consequences of this metric inequality.

Historical theorem check (pre-cutoff): Cornut, *On Harder–Narasimhan filtrations and their compatibility with tensor products*, Confluentes Mathematici 10(2), 2018, §2.3.7 and Prop.6 in §2.3.8 (author arXiv https://arxiv.org/pdf/1703.08047, PDF pp.11–12), establishes CAT(0) metric and nonexpanding grading for filtrations on modular lattices of finite length. Berg–Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geometriae Dedicata 133 (2008), 195–218, DOI https://doi.org/10.1007/s10711-008-9243-3, university bibliographic/abstract record https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ gives the CAT(0) quasilinearization characterization. Full publisher article not accessed. These results do not construct the newer manuscript's legal category.

## 2. Explicit generalized eigenvalue asymptotic and shear norm (proved)

Put r=r_alg>0, H_*=exp(r/λ), c_*=exp(2/λ), q=e²/s≥0, a=H_*+q, t=e/√s. For h∈{1,H_*}, relative row form for terminal T versus diagonal (h,v) is the positive definite matrix
B_h=[[a/h,t/√(hv)],[t/√(hv),1/v]].
Trace L_h+1/v with L_h=a/h, determinant H_*/(hv)>0. The larger eigenvalue l_h≥L_h by Rayleigh quotient; l_h≤L_h+1/v by positive definiteness. Write l_h=L_h(1+δ_h), 0≤δ_h≤h/(av). The smaller eigenvalue is exactly (H_*/(av))/(1+δ_h). Thus both have the claimed leading value even when q=0 and without subtracting nearly equal roots. Let κ_h=log(1+δ_h), 0≤κ_h≤h/(av), b_0=log(H_*/(av)). The sum of squared logs is exactly
R_h=(log L_h)^2+b_0²+2κ_h(log L_h−b_0)+2κ_h².
Consequently
|R_h−(log L_h)^2−b_0²|≤2(h/(av))(|log L_h|+|b_0|)+2(h/(av))².
This is a uniform O((1+log v)/v) bound for fixed e,λ and a fixed compact positive-frequency slot, v≥1; uniform on a family requires uniform bounds on H_*, a, h, log L_h and s away from zero (or explicitly track these quantities). The marker terms cancel since T has the X_v marker and both relative distances to Y_v have the same marker contribution. Also row d²(X_v,Y_v)=(log H_*)². Therefore
R_1−R_H*−(log H_*)²
=2 log H_* log(1+e²/(sH_*))+error bounded by sum of the two previous errors.
Taking log-uniform mean then v→∞ is justified by the uniform bound on the fixed slot. Multiplication by λ/2 gives r avg_log s log(1+e²/(sH_*)). At e=0 the comparison term is exactly zero because T=X at time zero. Prop.6.16 supplies the log-uniform relative laws and second moment convergence on ordinary/thin slots; it is not proved by these matrix calculations. Theorem 6.8's displayed local-motion statement restricts l≤.10, while §7.6.7 allows .3; the broader relative-law assertion used here is specifically Prop.6.16, not unqualified extension of Theorem 6.8.

For displacement of T from X=X_1, relative matrix B at h=H_*,v=1 has determinant 1 and trace 2+q/H_*. Write eigenvalues exp(±θ), θ≥0, so cosh θ=1+q/(2H_*); cosh θ≥1+θ²/2 gives θ²≤q/H_*. Thus row squared distance ≤2e²/(sH_*), no marker term. If S is geometric midpoint of slot with 0<l≤.3, s≥S exp(−l/2), so ρ(T,X)≤sqrt(2 exp(l/2)/H_*) v0 with v0=e/√S. This gives an explicit bound for p.490's shear norm. Common insertion preserves this metric norm if its action is the asserted isometry.

## 3. Literal width comparison and (7.12)

Let j=C0 t_slot log(2/l)/s_left from (7.11), t_slot≈ew. For an integral map to critical width assume the gain on subdegree is nonnegative, monotone on cuts, and total gain on whole objects across the two maps is ≤µj (see audit 217). Layering gives a monotone gain functional on flags; shifting all scores by k changes it by k times the whole gain. If Y−k≤Z≤Y+k literally, the difference of gains on Y,Z is bounded in absolute value by k times that whole gain, hence total normalized discrepancy ≤jk across both maps. The argument requires directional monotonicity of subdegree increments and legal critical comparison, not the weaker absolute bound on height individually. Corrected degree ≤ original degree (Prop.7.7(1)), equality at deep Y, so a lower bound using original degree difference for H(Z)−H(Y) transfers to corrected degree, and projecting paired flags transfers it further by the paired/corrected inequality and equality at deep lifts. The sign is correct for H=−d/µ.

Conditional on previous calibration, comparator transport and these gains, §1–2 therefore prove (7.12):
P_T(Z)−P_X(Y)≥r avg_log s log(1+e²/(sH_*))−jk
up to infinitesimals. At time zero omit logarithm. A literal order bound is not implied by small RMS: a single score 1 among n zeros has RMS 1/√n but sup difference 1; this matters for the width gain and exchange budget. Conversely literal bound only on strictification may not suffice for actual degree manipulation.

## 4. Mixed pairing under a literal bound (proved in ordinary flags)

Let pairing ⟨A,B⟩ be sum/mean of product of scores in a common apartment of two flags. For bounded finite-step flags expand via intersection ranks with positive cut-step coefficients and bottom constants. For comparable comparator cuts C⊂D, the map U∩D→D/C has image length |U∩D|−|U∩C|, monotone as U increases. For comparable flags T≤T' this makes Δ(A)=⟨A,T'⟩−⟨A,T⟩ monotone in A: integrate the increments with the nonnegative step sizes (bottom term of A is constant in that comparison). Translation A↦A+k gives Δ(A+k)−Δ(A)=k(mean T'−mean T) by the apartment formula, even for signed scores. Hence F−k≤F'≤F+k implies |Δ(F')−Δ(F)|≤k(mean T'−mean T). For unordered T,T', insert their meet; on their common apartment, mean T + mean T'−2 mean(T∧T')=d1(T,T'). Thus for arbitrary comparators
|⟨F,T⟩−⟨F',T⟩−⟨F,T'⟩+⟨F',T'⟩|≤k d1(T,T').
Individual self-norm terms cancel in a mixed squared-distance difference, so the change of that penalty is ≤λk d1(T,T'). This reproduces p.490 without linearizing the whole flag space. Valid for ordinary subspace flags and exact length in a modular lattice, extends conditionally to manuscript legal capped arrays via uniform finite integration and strictification.

## 5. Restoring insertion and tracking errors (conditional)

At fixed positive layout parameters S,w,l and B≥1 (B is dimensionless radius multiplier), ζ∈(0,1], e>0, put D=B/√S, v0=e/√S, k=eD/4=Bv0/4. Use b' for the independent stabilizing coefficient of Theorem 7.12. The table obeys |u|≤4ζe. From audit 218 at c_*,1, anchor height difference is (c_*−1)r st avg u²≤16(c_*−1)r ζ²e². The one-slot version of Theorem 7.12 applies without the later global multi-slot stability conditions, but the three abstract assumptions in §7.4 p.434 remain prerequisites (calibrated global minimum, exact specialized representatives, anchor support). Using J0=w(ν/e)log(2/l) and ν/e≤w l exp(l/2)/S up to rounding errors, αµ=µ/(2eD)≈wl/(2D), gives
e^(−2)[P_Xtilde(I)−P_Xtilde(F)] ≤ O_λ(D[ζ²/(wl)+(w/S)log(2/l)])+o(1).
This assumes balanced paired tests of cap 12A, A-moderate degree and literal closeness ≤eD/2 in both coordinates. Constant dependence as in Lemma 7.13 (fixed curve and system; fixed λ), not arbitrary uniformity in the layout. This avoids circular use of the multi-slot result: only the independently argued single-slot case is invoked, conditional on previously established calibration/representatives.

For the coarse transport take dyadic integer b''=2^m with b''²/R∈[ζv0,4ζv0] (endpoints have multiplicative ratio four; require ζv0R≥1, power gaps imply for fixed positive standard ζ,v0 at each internal instance; b'' within allowed costs/divisibility as required by Lemma 6.12). Its numerator cost bound r u²/(b''²/R)≤16r ζe²/v0=16r ζv0 S, denominator cost zero. Dividing the associated pole by µ introduces ν/µ≤exp(l/2)/S, so ≤16r exp(l/2) ζv0 subject to the pole comparison. Lemma 6.12 and Prop.6.16 give d1 of both coarser images versus inserted Ytilde,Ttilde at most C_λ ζv0, conditional on the gate/exact commutation law, common denominator and legal deep graph. The mask metric weight zero does not by itself prove degree preservation or legal balance.

Apply Def.7.48 exchange to Y,F with radius k to obtain Z,F' within k of inputs literally. Its height budget ≤2k(dwhole−dgraph)/µ=O(k ζv0) and squared penalty sum contraction hold for identified comparators. §4 replaces coarse comparator by Ttilde at additional cost ≤λk d1(Tcoarse,Ttilde)≤C_λ kζv0. Thus
P_T(Z)−P_T(Y)≤P_Ttilde(F)−P_Ttilde(F')+C_λ kζv0.
Preservation of balance needs actual mask action equivariance under meet/join/grading, and degree/cap admissibility of outputs; if needed trim within stated cap with a degree error explicitly negligible at the relevant scale.

In strictification F' is the clamp of coarse Y about [F−k,F+k]. The clamp fixes I since I literally within k of F. By d1 contraction,
d1(F',I)≤d1(Ycoarse,I)≤C_λ ζv0+o(e).
Both within k of F, hence |score difference|≤2k and ρ²(F',I)≤2k d1(F',I). Triangle inequality with ρ(I,Ytilde)=o(e) gives ρ(F',Ytilde)≤C'_λ v0√(Bζ)+o(e) at fixed standard B,S and fixed layout. In detail the additional sqrt(2k o(e)) is o(e) for fixed B,S; this is not uniform for B diverging in the same limit. The paper takes inner tangent/sector limits then b'→∞, with ρ(I,Ytilde)=O(e/b'); preserve this order.

Define Δ(U)=P_Ttilde(U)−P_Xtilde(U), which cancels height. Since common insertion is an isometry, Δ(Ytilde)=P_T(Y)−P_X(Y). The four-point bound in §1 and shear norm in §2 yield
|Δ(F')−Δ(Ytilde)|≤λρ(Ttilde,Xtilde)ρ(F',Ytilde)
≤C''_λ v0²√(Bζ)+o(e²).
Rearranging the exchange bound and using (7.12) gives
P_Ttilde(F)≥P_Xtilde(F')+r avg log(1+e²/(sH_*))−jk−C_λ[kζv0+v0²√(Bζ)]−o(e²).
Here F' lies literally within 2k=eD/2 of I (both coordinates), so the single-slot bound applies if the balanced paired cap and moderate degree survive exchange. Replacing P_Xtilde(F') from below by that bound proves the algebraic sign of (7.5).

Quantitative rescaling:
jk/e²≤(C0 exp(l/2)/4)(wD/S)log(2/l) up to thickness-rounding error;
kζv0/e²=Bζ/(4S);
v0²√(Bζ)/e²=√(Bζ)/S.
Since B≥1 and ζ≤1, sum of last two ≤(5/4)B√ζ/S (not necessarily O(√(Bζ)/S) uniformly in B). Finally for x≥0, x−x²/2≤log(1+x)≤x by integrating 1/(1+t); hence
0≤1/(sH_*)−e^(−2)log(1+e²/(sH_*))≤e²/(2s²H_*²)≤e² exp(l)/(2S²H_*²).
The limiting negative leading term for the gain is −r exp(−r/λ) avg(1/s). Remaining terms are bounded as in Lemma 7.13 (7.5). This establishes the ordinary proof manipulation and fixed-layout quantitative estimates, not the categorical existence of the exchange or a global proof of the interpolation theorem. If e,ζ,B,S,w vary simultaneously, retain explicit errors rather than treating o(e²) as uniform.

## 6. Evidence and unresolved dependencies

Historical source checks above separate from the December 19 claimant manuscripts. Public search located [34] *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026 ; no independently checked §7.3/7.5 full source proof of exact-family separation or the necessary legal/coarsened graph. Prop.6.16, Lemma 6.12, Prop.7.7, Prop.7.9 and the single-slot Theorem 7.12 are internal claimed results, not established merely by verifying their statements. The arithmetic modular seed, generalized-category realization, AR/AH/SA and ERH remain open. All sources accessed 2026-12-31.

Exact Python standard-library evidence: 360 rational generalized eigenvalue bracket cases (no floating eigenvalue evaluation), 20,736 four-flag literal mixed-pairing instances in F2², 324 scale-error algebra cases; total 21,420. No Lean run, cryptographic targets or cryptographic inference.

```python
from fractions import Fraction as Q
from itertools import product
counts=[0]*3
# Generalized eigenvalue brackets certified using the characteristic polynomial.
for H,h,q,v in product(
    map(Q,[1,2,3,5]),[Q(1),Q(2),Q(5)],
    [Q(0),Q(1,100),Q(1,4),Q(1),Q(4)],
    [Q(1,2),Q(1),Q(2),Q(10),Q(100),Q(1000)]):
    a=H+q; L=a/h; tr=L+1/v; det=H/(h*v)
    p=lambda x:x*x-tr*x+det
    assert p(L)==-q/(h*v)<=0 and p(tr)==det>0
    assert tr>=L>0 and tr*tr>=4*det
    # small eig = det/large eig, bracket from large eig in [L,tr]
    low=det/tr; high=det/L
    assert 0<low<=high and p(low)>=0 and p(high)<=0
    assert high==H/(a*v)
    counts[0]+=1
# Literal flag cut inclusions and mixed pairing bound on F2^2.
L=[frozenset([0]),frozenset([0,1]),frozenset([0,2]),
   frozenset([0,3]),frozenset(range(4))]
dim=lambda u:len(u).bit_length()-1
V=L[-1]; zero=L[0]
flags=[(u,w) for u,w in product(L,repeat=2) if w<=u]
# scores -1,0,1; flag cut at 0,1 respectively.
def cut(a,j):
    return V if j<=-1 else zero if j>=2 else a[j]
def shift_le(a,b,k):
    return all(cut(a,j)<=cut(b,j-k) for j in range(-1,3))
def mean(a):return Q(-2+sum(map(dim,a)),2)
def pair(a,b):
    return Q(2-sum(map(dim,a))-sum(map(dim,b))+
             sum(dim(x&y) for x,y in product(a,b)),2)
def d1(a,b):
    return mean(a)+mean(b)-2*mean(tuple(x&y for x,y in zip(a,b)))
for a,b,t,c in product(flags,repeat=4):
    k=next(k for k in range(3) if shift_le(a,b,k) and shift_le(b,a,k))
    mixed=pair(a,t)-pair(b,t)-pair(a,c)+pair(b,c)
    assert abs(mixed)<=k*d1(t,c)
    counts[1]+=1
# Error-scale algebra, omitting sqrt by testing squared inequalities.
for e,S,B,z,w in product([Q(1,100),Q(1,10),Q(1)],
                           [Q(1,4),Q(1),Q(4),Q(16)],
                           [Q(1),Q(2),Q(5)],
                           [Q(1,100),Q(1,2),Q(1)],
                           [Q(1,4),Q(1),Q(3)]):
    # S here is geometric midpoint, v0^2=e^2/S, D^2=B^2/S.
    v02=e*e/S; k2=B*B*v02/16
    # after e^-2 scaling the first error is B*z/(4*S)
    assert k2*z*z*v02/e**4==(B*z/(4*S))**2
    # derivative error term v0^2 * sqrt(B*z)/e^2 exactly sqrt(B*z)/S.
    assert k2*z*z*v02/e**4 <= B*B*z/(16*S*S)
    assert B*z/(S*S) <= B*B*z/(S*S)
    counts[2]+=1
print(counts,sum(counts))
```

stdout: `[360, 20736, 324] 21420`.

## Verdict and next task

Ordinary strong-convexity, relative eigenvalue, mixed-pairing and explicit error calculations verified; (7.12) and (7.5) reconstructed conditionally. No decisive global contradiction or independent BSD proof. Next: §7.6.8 pp.490–493, matching digit rectangles (Def.7.50), normalized bin mass and Proposition 7.51 stability criterion, first/second moment matching and CAT(0) equality defect. Keep historical baseline unchanged.
