# Audit 171 — insertion/shear and prefix-potential selection
Date: 2026-12-29 (Central). Continuation of audit 170, not a new BSD proof.
Source: uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, Proposition 5.21, §§5.4.2.1–2, pp.342–348 (also read ahead through §5.4.2.3–4). Re-read Definition 4.117, Theorems 4.118 and 4.121 (pp.279–281, 286–287), Proposition 5.14 and Definition 5.19 (pp.318,337). This is a conditional, bounded reconstruction: existence of the register, actual legal representations and full stage lookup are not proved here.

## 1. Frobenius adjunction, scalar degree and error
Historical source (pre-2026-12-19 baseline): J. H. Silverman, The Arithmetic of Elliptic Curves, 2nd ed. (2009), III §8, Proposition 8.2, p.97, https://www.dma.ens.fr/~benoist/refs/Silverman.pdf#page=115 (opened, extracted lines 6417–6478). For any isogeny f and prime-to-characteristic torsion order M, e_M(S,f^dual T)=e_M(f S,T), with the points in their respective source and target. For the good reduction elliptic curve over F_q, set f=pi (q-power Frobenius), V=f^dual. Alternation and adjunction give e_M(y,j pi t)=e_M(j V y,t). Bilinearity now gives exactly e_M(x,t)e_M(y,j pi t)=e_M(x+j V y,t). This checks the spectral-variable direction in p.343, using the sign convention of the manuscript's pullback; it is not an assertion that pi=V. Over characteristic q with q not dividing M the finite torsion is etale and pi is invertible there. At a good reduction place with gamma=sigma phi, reduction intertwining phi with pi implies pi red(gamma^-1 yi)=red(sigma^-1 yi), and multiplication by integers commutes with reduction, hence the asserted point-label cancellation also holds after multiplying by jM. These equalities by themselves do NOT identify the two local trivializations at thickened depth: need normalized biextension coherence, full-depth reading rule and branch-independent local unit ratio, not merely equality of residue-field points.

Let L=dh/(Q0 dv), beta=q/Q0; j=theta sqrt(L)+e, |e|<=1/2. Then exactly
    j^2 q dv/dh = beta(theta+e/sqrt(L))^2.
For |theta|<=K, beta<=B, the difference from theta^2 is at most |beta-1| K^2 + B(K/sqrt(L)+1/(4L)). In particular the quantity is bounded uniformly when L>=1 and beta bounded, and tends to theta^2 as L->infinity and beta->1. The interval exp(-rho)<=beta<=exp(lambda^.02) implies |beta-1|<=max(rho, exp(lambda^.02)-1) for rho>=0; the manuscript's stronger scale-negligibility requires its scale hierarchy. For r_h=kappa^2 dh, r_v=kappa^2 dv, eta_h=r_h ch^2/M^2, eta=r_v c^2/M^2, the pulled degrees of degree-two functions on ch and ch jV have normalized costs 2eta_h and 2eta_h j^2 q dv/dh, since deg([ch] jV)=(ch j)^2 q (zero map counted as degree zero). The sum of the two cross-product section degrees c_h^2 j^2 q+c^2 on the single vertical axis costs eta_h j^2 q dv/dh+eta. This checks the claimed order O(eta_h)+eta independently of any leakage theorem.

4.117–118 require actual good/Tilt axes, uniform block maxima over vertical components, local sections with unit evaluations, and for the alternative one-axis form the precise §4.10 data and reading rule. Their theorem bounds leakage by average b1(J1+epsilon)+epsilon/P (zero on wholly identity blocks), with uniform g-negligible epsilon and g-moderate b1, second normalized bound negligible at s if present. If these and the needed scale conversion hold, the single-axis bound applies to the normalized degrees above. The local scalar sum/product subadditivity cannot replace the unit and branch-independence tests. Gate splitting via 3.24/3.7, integral Poincare identifications at every allowed coarsening, equality of the full M-power label trivialization, and transfer of m-zero displacements to the claimed W-accuracy remain dependencies. The center comparison additionally uses Theorems 4.74, 4.121 (single-row recoding error O(W^.95)) and cheap low actions; retain sqrt(T_root)=O(W^.978) as a premise for §2.

Newer-source ledger, separate from historical baseline: [34], OpenAI, Finiteness of Tate–Shafarevich groups of abelian varieties over number fields, December 19 2026, public source located again at https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md (opened lines 169–173 and 198–202); this is a claimed result, not independent evidence. Its §7.3 direct sum calculus is invoked on p.345; it needs the actual idempotent and length representation, not the bare finite rank argument below. Prior audit 170 records pinned [34] checks; no new acceptance of global [34] here.

## 2. Ordinary finite geometry for the stage mechanism
For positive definite real matrices A,B, their simultaneous-congruence log midpoint is X=A^(1/2)(A^(-1/2)BA^(-1/2))^(1/2)A^(1/2). It is the unique SPD solution X A^-1 X=B: conjugate the equation by A^-1/2 and take the unique SPD square root. Therefore congruence preserves this midpoint, and commuting SPD matrices have midpoint (AB)^(1/2). Historical comparator: R. Bhatia and J. Holbrook, Riemannian geometry and matrix geometric means, Linear Algebra Appl. 413 (2006), 594–618, DOI 10.1016/j.laa.2005.08.025, https://www.sciencedirect.com/science/article/pii/S0024379505004350 (publisher opened lines 53–54,89–92; geodesic-midpoint identification; algebra here proved directly). This is not the manuscript's CAT(0) flag motion theorem.

Row clock midpoint (pp.346–347): r=exp(delta)>=1; put v=r, theta^2=h(r^2-1)/v. A±=[[h+v theta^2, ±v theta],[±v theta,v]]. Both SPD because determinant hv>0. Normalize by diag((h+v theta^2)^(-1/2),v^-1/2). The resulting matrices I±aJ, J=[[0,1],[1,0]], satisfy a^2=1-r^-2, commute and multiply to r^-2 I. Undo the congruence: midpoint diag(hr,v/r)=diag(hr,1). Thus the clock increases by delta while vertical returns to 0, with opposite angle endpoints compact for compact h and bounded delta. delta=0 is the identical-point case.

Marker reduction midpoint (p.347): active block I, one selected direction and extra unit axis. For 0<d<=1, take I±sqrt(1-d^2)J in these two directions; product d^2 I, midpoint dI. Congruence by diag(1,d^-1/2) leaves active diagonal 1 at both endpoints, midpoint diag(d,1). Other axes unchanged. Given general C_old>=C_new>0 on active space, conjugate by C_old^-1/2, orthogonally diagonalize the normalized new form, then decrease one eigenvalue at a time using the same extra unit direction (rest unchanged). Undo congruence. At most r_alg steps; fixtures compact if input eigenvalues uniformly bounded above and below. Endpoint cost equality relies on (5.7) active-block-only cost and lift invariance; it is not a consequence of matrix algebra.

Gram completion (p.346): for inclusion iota of active axes, (a^T iota)^T(a^T iota)=iota^T C iota=C_active when aa^T=C. The target iota sqrt(C_active) has the same Gram. The induced map between the column spans is a well-defined isometry; extend orthonormal bases of complements to obtain an orthogonal transformation R. If a spare live complement direction exists, flip it to make determinant +1 without changing target columns. Replacing a^T by R a^T keeps aa^T=C. Without a spare complement a determinant sign condition may prevent this; and the pulse constraint needs separate perpendicularity. This proves the ordinary linear algebra, not matching with a legal frame permutation.

Exceptional lanes (p.345): for a finite vector space, invertible U with rank(U-I)<=r, any subspace H has UH subset H+im(U-I), and dim(H+UH)-dim H=dim H-dim(H intersect UH)<=r. If U-I factors through an exceptional projector of rank r this applies, including if conjugated by an invertible matching map. Equal score ranges [-S,S] then give leakage<=2S r/N by cut integration under the manuscript's normalized finite-rank rule; with coupled scores d2^2<=2S d1. If k disjoint copies of an exceptional projector are genuinely orthogonal with equal ranks on an N-dimensional space, kr<=N, so k arbitrarily large polynomially compared with S proves a negligible displacement. For actual F need valid rank/length direct sum and enough copies relative to the score range, not merely numerical smallness of a frame fraction.

## 3. Finite potential sandwich (pp.345–348)
Let W>=1 and T>=0 on the tree of prefixes and allowed mesh (t,Z). Write U=sqrt T. Assume legal uniform representatives of the nonnegative potential on the synchronized locus Z=e^-t I; assume the root value at t=0 satisfies U<=B W^.978. Assume the clock and Loewner-decrease midpoint argument gives, per permitted bounded step including a default child, U_new<=U_old+A W^(-.98), uniformly with A depending only on compact bounds and fixed rank; at fixed (t,Z) any permitted child has no larger error. The latter uses 5.14(5) after commuting insertion with actual tests and the visit-weight telescope. These are the unproved analytic/representation inputs, not conclusions of the finite lemma.

Minimize F=T+(|t|+depth(p))/sqrt W over the legal synchronized representatives. Exact minimizer exists on a finite list. Comparison with root gives U<=B W^.978 and |t|+depth<=B^2 W^2.456. If bounded standard B and sufficiently large W, this leaves room inside depth W^3 and the t-center domain |t|<=W^3/2. If representatives differ from actual values by absolute epsilon in T, repeat with 2epsilon in the root and lower-bound comparisons; need epsilon=o(1) uniformly, rather than only relative error at a large T.

From chosen minimizer take N=floor(W^.0005) default unit advances with matrix shrunk by e^-1 at each. Upper bound U_final<=U_min+A N W^(-.98); for any prefix of this path,
    T_final-T_min<=2 B A W^(-.0015)+A^2 W^(-1.959).
The lower bound by minimality is T_final-T_min>=-2N/sqrt W >= -2 W^(-.4995), as absolute clock increases by at most N and depth increases N. Thus every synchronized node on this path has T=T_min+o(1), uniformly. Exact exponent check: .978+.0005-.98=-.0015; 2(.0005-.98)=-1.959. This is an absolute T-error; an o(1) error in U with no rate is insufficient (e.g. U=W^.978 and increment W^(-.978) give T increment 2+W^(-1.956)).

For terminal prefix p and synchronized clock s0, fix compact allowed parameters t,Z, with |t-s0| bounded and alpha e^-s0 I<=Z<=beta e^-s0 I for 0<alpha<=beta fixed. Select standard integer b>|t-s0| and e^b>=beta, e^-b<=alpha. For W large N>=b; start b default edges before p at (s0-b,e^(-s0+b)I). Advance to (t,Z) and follow default edges to p, then take any specified legal child p'; final default edge advances to (s0+b,e^(-s0-b)I). This uses at most b+2 child edges (allowing fixed rank extra reduction edges if splitting, still bounded; if paths to p cannot be preserved under splitting one needs the manuscript's per-edge advance assertion, not only a sequence of extra edges). All clock changes are nonnegative and all matrix changes Loewner-decreasing. Along these bounded legs the upper change of T is O(W^(-.002)) using the preceding U bound. At the final synchronized point penalty differs from the original minimizer by at most (2N+2b+2+O(1))/sqrt W=o(1). Hence final T>=T_min-o(1); reversing the one-sided upper inequality on the last leg yields T(p',t,Z)>=T_min-o(1). The first leg yields the matching upper inequality. This proves conditional uniform near-constancy over that fixed compact family, including pulses if the cost comparison (5.7) and child inequalities apply. No extrapolation to external nonlegal witness lists, unbounded ranges, or the full stage lookup.

Finally if D equals this potential on the motion up to o(1), sqrt(2D) is 1-Lipschitz, and the true midpoint lies at distance r=O(W^(-.98)) of the parameter midpoint, then the resulting D error is at most sqrt(2D) r+r^2/2=O(W^(-.002)). The root bound plus sandwich gives D=O(W^1.956), stronger than the allowed O(W^1.958). By 5.14(3), with convexity gap g_D=o(1), the distance loss d2(x,y)-d2(Pi x,Pi y) is nonnegative and <=sqrt(8g_D)=o(1). This relies on actual flag midpoint comparison to the parameter mean, as checked statement of 4.121 requires compact h,v,C and bounded theta, legal setup, common Q and central stationarity. Raw motion versus inserted motion at the required accuracy is still a premise. No inference to stronger c_acc accuracy.

## 4. Exact reproducibility controls
Executed Python 3 standard-library only; 1,440 row and 171 marker midpoint cases, 2,688 finite rank-cut cases (16 distinct subspaces, all 168 invertible maps on F2^3). All passed, no rounding error. Finite controls are illustrative, not proof of the nonstandard realization, and involve no cryptographic targets.

    from fractions import Fraction as F
    from itertools import product
    def mul(a,b):
        return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    def inv(a):
        d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
        assert d>0 and a[0][0]>0
        return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))
    def diag(a,b): return ((a,F(0)),(F(0),b))
    n=0
    for r,t in product([F(i,j) for i in range(2,10) for j in range(1,i)], [F(i,j) for i in range(-4,5) if i for j in range(1,6)]):
        v=r; h=v*t*t/(r*r-1)
        A=((h+v*t*t,v*t),(v*t,v)); B=((h+v*t*t,-v*t),(-v*t,v))
        X=diag(h*r,F(1))
        assert mul(mul(X,inv(A)),X)==B
        n+=1
    m=0
    for i,j in product(range(1,20),repeat=2):
        if i>=j: continue
        s=F(i,j); d=(1-s*s)/(1+s*s); u=2*s/(1+s*s)
        A=((F(1),u),(u,F(1))); B=((F(1),-u),(-u,F(1)))
        X=diag(d,d)
        assert mul(mul(X,inv(A)),X)==B and d*d+u*u==1
        m+=1
    print(n,m)
    def span(v):
        S={0}
        for x in v: S|={y^x for y in S}
        return frozenset(S)
    S={span(v) for v in product(range(8),repeat=3)}
    def app(cols,x):
        y=0
        for i in range(3):
            if x>>i&1: y^=cols[i]
        return y
    def dim(s): return len(s).bit_length()-1
    k=0
    for cols in product(range(8),repeat=3):
        if len(span(cols))!=8: continue
        rank=dim(span([app(cols,1<<i)^(1<<i) for i in range(3)]))
        for U in S:
            UU={app(cols,x) for x in U}
            assert dim(U)-dim(U&UU)<=rank
            k+=1
    print(len(S),k)

Output: 1440 171; 16 2688.

## 5. Status and next obligation
Conditional partial verification of Proposition 5.21 through §5.4.2.2 (not its conclusion): adjunction and degree arithmetic, two midpoint operations, Gram and rank bounds, and finite potential-selection lemma. The p.347 assertion that one can both advance clock and decrease marker in one default child is retained as stated, requiring (5.7), cheap shear, legal midpoint realizations and prefix stability; two abstract midpoint identities alone do not show that combination on the identical child. Need check it against actual law before declaring full stage selection rigorously established. Next §5.4.2.3–4 pp.348 onward: full-box rounding/lookup, horizontal/vertical leakage, catalyst, orthogonal pulse witness, register-to-pool Moreau lower bound. Actual gate trivializations, legal selection, global realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap or new conjectured premise. No Lean run, no paid services, no external disclosure.
