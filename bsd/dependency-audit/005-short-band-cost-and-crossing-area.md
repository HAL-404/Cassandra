# Checkpoint 005 — abstract short-band cost lemma and crossing-area audit

Date: 2026-12-20 (local research date). Continues checkpoint 004. No unconditional RH or BSD proof is established.

## 1. Evidence and sources

Rechecked the uploaded BSD manuscript (SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465), pp. 20–21: the uniform clipping estimate is used in the averaging argument for Theorem 1.2 (algebraic rank <= analytic rank). Read the relevant upstream text of companion [36] at the same pinned revision and blob as audit 004 (25d68c071b4859f800ddbe07a3d51f37830104d2; 12fe1d7513ec9d97d2b1977f44b4a49fa674d521).

[36] source: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex

Exact locations in the fetched 47,908-line source:
- 46914–46924: phase space Z=R x G, Haar measure, frequency R(z)=exp(t), mass and comass.
- 46979–46996: constant term xi(P), lower semicontinuity, homogeneity and lattice submodularity. These are derived in the source from the underlying restriction structure, not ordinary properties of arbitrary profiles.
- 47025–47040: increment (11.4), reducing it to Proposition 9.21/(9.42).
- 47046–47107: Definition of A, Lemma 11.11 (internal st:11.3), equations (11.5)–(11.6), the short-band functional argument.
- 47221–47258: Lemma 11.15, short-interval cancellation.
- 45571–45600: C_p and Proposition 9.21; 45602–45677: crossing-area argument (9.43); 45679–45693: degree loss.
- 45995–46057: Theorem 10.2, especially (10.15), nonnegative energy, covariance of degree under translations and regularity.

Pre-December-19 classical background: Folland, *A Course in Abstract Harmonic Analysis*, 2nd ed. (2016), chapter 2 (Haar measure, translation and convolution); cited in [36] at source line 47714. Also S. Raum, *Lecture notes on abstract harmonic analysis* (2017), Lemma 4.1.2 and Proposition 4.2.5, https://sven.raum-brothers.eu/data/teaching/2016-17/AHA/aha-lecture-notes-2017-05-18.pdf . Rechecked indexed discussion of uniform continuity for compactly supported continuous functions and Haar translation. Only ordinary L^1 translation, compactness, elementary finite-dimensional inverses and integration are used in the following abstract analysis. None of these baseline facts implies the bespoke arithmetic restriction structure.

## 2. Abstract assumptions, with exact dependency boundaries

Let Z=R x G, G a compact subgroup of the unit quaternions, Haar probability dg, dκ=dt dg, R(t,g)=exp(t). Profiles are bounded nonnegative lower semicontinuous functions of compact support (identify equal-a.e. profiles). Let xi be an extended-real cost satisfying the following properties on the relevant band, each claimed by the source:
- xi(P)>=-μ(P)ν(P), μ(P)=integral P, ν(P)=integral RP;
- xi(sP)=s^2 xi(P) for s>0 and xi(P_y)=R(y)xi(P) for P_y(z)=P(zy^-1);
- xi(P vee Q)+xi(P wedge Q)<=xi(P)+xi(Q);
- xi is L^1-lower-semicontinuous on bounded-height, common compact-support families.
- There exist nonzero regular profiles of positive mass with arbitrarily small support near the identity and finite xi; indicators of sufficiently short open log-frequency intervals have finite xi.

These are hypotheses of the reconstruction, not independent proofs of Theorem 10.2 or 9.1. In particular, existence of small regular profiles, the regularity/finite-xi equivalence, the box property, and degree covariance require the underlying arithmetic construction. They cannot be supplied simply by choosing ordinary continuous functions.

Fix ell<=1/10 and 0<h<ell/10; require each use of a common band to have length less than ell. Define A(U)=xi(sqrt(U))+integral RU, for U as above. Use A(0)=0. Square roots preserve min/max, and converge in L^1 on a common finite-measure support whenever U converges in L^1: ||sqrt(U)-sqrt(V)||_1 <= sqrt(measure(support)||U-V||_1), since |sqrt(u)-sqrt(v)|^2<=|u-v|. Thus A inherits lower semicontinuity and submodularity, is positively homogeneous of degree one and scales by R(y) under translation. It is nonnegative: for a band [a,a+b] with b<ell, Cauchy–Schwarz with P=sqrt(U) gives

μ(P)ν(P) <= sqrt[(integral_band R^-1)(integral_band R)] integral RP^2
         = 2 sinh(b/2) integral RU <= integral RU.

This improves on the coarser bound in the source, and is position-independent. Hence xi(sqrt(U))<=A(U) and A(U)>=0, including the infinite-cost case.

## 3. Harmonic sorting: subadditivity proved in the abstract setting

Suppose U,V occupy a common band of length <ell, and A(U),A(V)<infinity (otherwise subadditivity is automatic). Use a finite comparison sort on the 2N profiles U/j,V/j, j=1,...,N, replacing a compared pair by its pointwise maximum and minimum. At every step the sum of costs does not increase, by submodularity. Max/min preserve lower semicontinuity and the bounded support and heights.

The kth largest profile W_k stabilizes for N>=k: entries with denominator >N cannot beat the first k entries of their own sequence. At each point let S=U+V. If S=0 the order statistic is zero. Otherwise for N>=k, at threshold x=S/(k+1) the total number of entries >=x is min(N,floor(U/x))+min(N,floor(V/x)), at least k because U/x+V/x=k+1 and the floors sum to >=k (and if one truncates at N there are already >=k). Conversely at any threshold x>S/k the count is <k. Therefore

S/(k+1)<=W_k<=S/k, and ||kW_k-S||_1<=||S||_1/(k+1).

The rescaled profiles have uniform bounds and a common band. Lower semicontinuity gives A(S)<=liminf_(k->infty) k A(W_k). Nonnegativity permits discarding the last N sorted profiles, so

sum_(k=1)^N A(W_k) <= (A(U)+A(V)) H_N, H_N=sum_(k=1)^N 1/k.

For each 0<=b<A(S), there is k0 such that A(W_k)>=b/k for all k>=k0. Divide by H_N and let N grow; H_N diverges and H_(k0-1)/H_N tends to zero. This forces b<=A(U)+A(V). Letting b approach A(S) (or arbitrarily large if it is infinite) proves A(U+V)<=A(U)+A(V). The A(S)=0 case is immediate. This proves precisely the analytical implication used in [36] lines 47070–47079; no continuity in the pointwise values of A or additional monotonicity of A was assumed.

## 4. Positive convolution and the uniform position-independent polynomial cost

Let W_n be the finite-dimensional space of restrictions to G of real polynomials in four coordinates of degree <=n, with the uniform norm. Left translation f(g)->f(v^-1 g) preserves W_n (unit-quaternion multiplication is real-linear). Uniform continuity of translations on a basis implies operator norm continuity on W_n. Fix 0<c<C and choose a nonzero finite-cost profile P0 of small support near the identity, U0=P0^2, supported within |t|<h and a sufficiently small phase neighborhood. Put M=integral R U0>0. Define on W_n

(Tf)(g)=M^-1 integral e^u U0(u,v) f(v^-1 g) du dv.

This is an average of operators arbitrarily close to the identity. Choose its support so that ||T-I||<=epsilon with epsilon<1 and epsilon/(1-epsilon)<c/(2C). The Neumann series gives ||T^-1-I||<=epsilon/(1-epsilon). For every H in W_n with c<=H<=C, f=M^-1 T^-1 H satisfies c/(2M)<=f<=3C/(2M). The support choice depends on n,c,C,h but not H or the eventual interval location.

Define the profile

F(t,g)=integral_[-2h,2h]xG U0((t,g)(t',v')^-1) exp(-t') f(v') dt' dv'.

At 0<=t<=h all the support of U0 is included after the change u=t-t', v=g(v')^-1 (so v'=v^-1 g); dt' dv'=du dv by invariance and unimodularity. Hence F(t,g)=exp(-t) M (Tf)(g)=R(t,g)^-1 H(g) on this band. Everywhere F is bounded and nonnegative; it is lower semicontinuous by Fatou and supported in [-3h,3h] x G, a band of length 6h<ell.

Use compactness of [-2h,2h] x G and strong L^1 continuity of translates of U0 (continuous compactly supported functions are dense in L^1, for which the continuity is direct). Partition this compact parameter set into finitely many Borel pieces of diameter tending to zero and choose a representative y_i from each. Write a_i>=0 for the exact integral of exp(-t') f(v') over piece i. Then sum_i a_i (U0)_(y_i) converges to F in L^1 by uniform continuity of the translation map on this compact set, with uniform height and support bounds. Applying homogeneity, subadditivity and covariance within the common band yields

A(F) <= liminf sum_i a_i R(y_i) A(U0)
     = A(U0) integral_[-2h,2h]xG f(v') dt' dv'
     <= 6h C A(U0)/M.

The equality uses uniform continuity of R on the compact parameter set. This fills in the source's positive-convolution approximation step and supplies one explicit finite constant.

It is important not to assert monotonicity of A: none was assumed. For J=(0,b), 0<b<=h, its indicator is min(1_(0,h),1_(b-h,b)); the two functions' constant phase is implicit. Since A is nonnegative and submodular, A(min(X,Y))<=A(X)+A(Y). Using translation covariance, A(1_J)<=2 A(1_(0,h)). Then on J, F<=C, and F wedge (C 1_J) is exactly 1_J R^-1 H. Thus

A(1_J R^-1 H)<=6h C A(U0)/M+2 C A(1_(0,h)) = K.

For an arbitrary interval J+a of the same length, the profile is exp(-a) times the right translate of 1_J R^-1 H by (a,1); positive homogeneity and R(y)=exp(a) cancel exactly. The same K works at all positions. This proves (11.5) as a consequence of the explicit abstract assumptions, including uniformity for all H in the stated bounded polynomial class. Cost finiteness for the single short band indicator and U0 remains an upstream arithmetic requirement.

For a sum of waves Q=sum Q_k, the numerator of rho Q_k lies between b_k/(2L_k) and 3b_k/(2L_k), with L_k>=1, b_k>=8|q_k|. On a mesh cell I, Q_I^2 is the sum of pieces 1_(I intersect I_k intersect I_j) R^-1 H_kj times b_k b_j/(L_k L_j), where 1/4<=H_kj<=9/4 and degree<=2. Apply (11.5) with c=1/4, C=9/4 and the appropriate constant K2; endpoints can be ignored. It follows that

A(Q_I^2)<=K2 (sum_(k: I meets I_k) b_k/L_k)^2.

Each I_k meets at most L_k/h+2 <= (1/h+2)L_k cells. By the triangle inequality in the finite square-sum norm,

sum_I A(Q_I^2) <= K2(1/h+2)(sum_k b_k/sqrt(L_k))^2.

This verifies the wave bound (11.6), with the stated geometric hypotheses. Each nonzero restriction has finite xi since xi(Q_I)<=A(Q_I^2); regularity of the complete sum follows only from finite-xi/regularity equivalence and closure under finite maxima in the restriction system.

## 5. Increment (11.4) and short-interval cancellation: precise conditional reduction

Equation (9.42) in [36] Proposition 9.21 states a cost upper bound for adding regular profiles Q_i on disjoint bands, each fitting in a box, with PQ=0 a.e. and mass<=w. It subtracts all C_p(Q,Q) and the mixed terms C_p(P,Q)+C_p(Q,P) only at L_p>d_P. The integrands are nonnegative. Subtract h_w(P)+w nu(Q) and divide rank and degree by the fixed family multiplier; since nu is additive, the difference on the left is F_w(P+Q)-F_w(P). Replacing each subtracted saving by omega_p in [1-1/p,1] times itself weakens that upper bound, so (11.4) follows from (9.42) with exactly the stated star convention. For P=0 the cross terms are absent. This step alone does not verify Proposition 9.21.

We can now explicitly close the conditional short-interval sign comparison. Assume (9.42), the energy bound (10.15) and the abstract regularity/finite-cost hypotheses above, plus the classical RH assumption for the scalar estimate in 004. Let I,J be ordered disjoint intervals of length<=h<log 2. Let u,v be mean-zero functions as in Lemma 11.15: restricted degree-n polynomials or clipped linear functions, bounded in magnitude by one. Form Q_± with rho Q_±=1_I(2+u)+1_J(2±v). For polynomials the squares have degree<=2n and range [1,9]. For clipped linear functions cap the clip level at one; squaring its positive shifted numerator commutes with the comparison operations, giving the min/max of three polynomials of degree<=2 and range [1,9]. From nonnegativity and submodularity, the cost of a min or max is at most the sum of the input costs. Take K' from (11.5) for degree max(2n,2) and c=1,C=9. The cost of each of these two slot profiles is <=3K', hence their xi sum <=6K'. (Strict c<C is satisfied.)

From energy >=0 and (11.4) with P=0 (the neutral profile has F_w(0)=0), it follows that Rcal(Q_±)-μ(Q_±)ν(Q_±)<=6K'. Haar mean zero and invariance eliminate the terms linear in u or v. As no lag fits within either interval, the angular cross-term is ±B, where B is the sum in (11.11). The common scalar term is -K0[f,f] with f=2(1_I+1_J), as in [36] and audit 004. Thus

|B|<=6K'+|K0[f,f]| <= 6K'+16[(2|c0|+D)h+4B0],

where c0,D,B0 are from audit 004 §2. The constant is independent of positions and clip levels; no elliptic RH is used. This extends the reconstructed clipping argument of 004 by verifying the short-band analysis and sign comparison as mathematical implications. The geometric and classical RH hypotheses are still open.

## 6. Additional bounded check: exact crossing-area calculation underlying (9.43)

In Proposition 9.21 the author works with packets J_i of thickness a_i>=0, ordered crossing rates eta_i>0 increasing with frequency, and total duration D>=sum eta_i a_i. Define S_i=sum_(j>i) a_j, H_i=sum_(j<=i) eta_j a_j. The joint region's boundary consists of affine segments ell_i(t)=H_i-eta_i(t-S_i) for S_i<=t<=S_i+a_i. The segments join because H_i-eta_i a_i=H_(i-1). Slopes in increasing t order are -eta_n,...,-eta_1, so the boundary is convex and decreasing. Hence each affine extension is no higher than the boundary, and ell_i(0)=H_i+eta_i S_i<=sum eta_j a_j<=D.

The area of the clipped triangle under ell_i on 0<=t<=a_i is
C_i=H_i a_i + eta_i a_i S_i - eta_i a_i^2/2.
The joint area contribution on S_i<=t<=S_i+a_i is
A_i=H_i a_i-eta_i a_i^2/2.
Therefore sum C_i-area(Omega)=sum eta_i a_i S_i=sum_(i<j) eta_i a_i a_j exactly. For example eta=(1,3,9), a=(2,1,3) gives S=(4,3,0), H=(2,5,32), joint area 61, clipped sum 78 and difference 17=1*2*(1+3)+3*1*3. This is pure real arithmetic, no arithmetic restriction structure assumed.

The transfer to module length is conditional on the exact packet axioms stated in the source lines 45602–45608 and 45663–45677: packet lengths m0 t d, exact compatibility with cutting/suffix projections, pairwise crossings, and additive length along the prefix/suffix filtration. Under these hypotheses the upper area bound is justified by projecting finite sums of selected packets to each suffix of duration D-s: packets ending at d<=s vanish, all other images cross into the last cell at thickness <=t+(d-s)/eta_i<=S_i+(H_i-s)/eta_i<=W(s), the width of the joint region there. The kernel of the next suffix projection then has length <=m0 W(s) Delta s. Add over a partition and take the upper Riemann sum limit. For a lower area estimate on each clipped triangle choose rectangles ending at successive partition endpoints, with thickness equal to the clipped triangle's width there; their surviving prefix layers give the lower Riemann sum. Taking finite approximations to the clipped regions and enlarging to the full J_i cannot reduce the defect, since any extra length of the sum is at most the sum of the extra individual lengths. This reconstructs (9.43) **conditional on the packet axioms**. It does not show that packets satisfying them exist in the proposed arithmetic system.

The source's last step 45679–45693 then compares the generic saturated evaluation degree loss to the sum of ordinary local cokernel lengths. It uses (9.37) for generic surjectivity, a Section 5.3 loss bound, and exact dual factorization through row packets (6.4), (9.2), along with phase masks. Why the restriction on old cells matters: if a row has just one old packet, it maps to zero in the dual target. Subtracting its length from the bound on the image and from the total individual domain length gives exactly the full row defect; with two old packets their overlap would overcount. The condition L_p>d_P ensures at most one old cell in any row. Next audit the asserted realization of these exact packet length/cutting/crossing identities and the global comparison with degree. These are not consequences of the elementary area calculation.

## 7. Classical RH dependency [35] recovered and isolated

The quoted Dec. 11, 2026 candidate paper is now available at the same repository revision, as LaTeX source rather than PDF:
https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex
Retrieved full 11,824-line text, blob SHA d2783a3cb8cda729d9eec750c3a06c4036ba12ce. Although dated before Dec. 19, this is a claimed major new proof, not an established baseline theorem.

- Lines 104–112: Theorem 1.1 states ERH for all number fields, hence RH for Q.
- Lines 2977–3000: two key claims, arithmetic bound e(T)<=o(1) for every admissible family under the prime-excess inequality, versus geometric construction e(T)>=(Delta log q/100) A-o(A) for sufficiently large fixed q, A tending to infinity, without using prime excess.
- Lines 3013–3022: the proposed contradiction uses the same regular data and functionals H,J in both bounds, obtained from a zero off the critical line via lemma a:target. The final comparison is logically valid if the common hypotheses, construction, and arithmetic bound are verified. None of those main dependencies has been reconstructed here.

## Next obligations and verdict

1. Verify source [36] Theorem 9.1's actual restriction system, especially (6.4), (9.2), (9.37), exact packet/cutting/phase-mask hypotheses, and Section 5.3 degree-loss bound underlying (9.42).
2. Audit Theorem 10.2/(10.15) and its prerequisites (including local (10.7)), the source of the nonnegative energy, covariance and finite-cost hypotheses used above.
3. For the separate scalar RH premise, trace [35] lemma a:target and the arithmetic versus geometric bound dependency chain; retain conditional labels.

The main new verified mathematics is abstract: the short-band sorting/subadditivity and positive-convolution bounds, explicit clipping sign comparison under stated hypotheses, and the crossing-area identity. Both preprints' actual arithmetic constructions and their major conclusions remain unverified. No decisive mathematical gap or counterexample to BSD/RH has been established.
