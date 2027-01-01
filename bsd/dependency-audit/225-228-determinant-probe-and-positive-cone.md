# Audits 225–228 — determinant probe identity, conditional two-vertex realization, and collaborative reproduction

Date: 2026-12-31 (Cassandra log date). Continuation of committed audit 224; checkpoints 225–227 were previously informal professor/assistant experiments in Codespaces. Source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, December 19, 2026, PDF pp.506–515 (Defs.8.5–8.20, Thm.8.21), pp.538–539 Lemma 8.45, pp.548–551 §§8.13–8.14, equations (8.0), (8.2)–(8.5), (8.32), (8.45)–(8.47). Recomputed uploaded PDF SHA-256: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This corrects the transcription error (duplicated a8) in audit 224. Audit 224's script also used fractional exponentiation for two positivity samples, which creates a float in Python; the moment comparisons were exact. The present script replaces that positivity check by b>=0 and b²>=64|q|². The previous log's claim of entirely rational arithmetic is therefore corrected. Earlier files left intact for provenance.

## 1. Exact target and distinction from characteristic polynomial

Let r = r_an > 0, the order of the central L-zero (integer); the case r=0 has the trivial reverse rank inequality and is excluded from dividing widths by r. For the matrix D of centered effective widths and mixed degrees, the manuscript's equation (8.0) is stated formally as Thm.8.21(iii), (8.5), with **zero background and D positive semidefinite (PSD)**:

    V(D) = F_r(D) := [u_1 ... u_n] det_H(I + U D)^r, U=diag(u_i).

Here V is a centered limit of normalized ranks of simultaneous diagonal cuts, not the rank of D. Def.8.13 requires total wave errors ->0, forward comasses ->0 in some ordering, prescribed effective widths k_i=r D_ii, and convergence independent of all centering sequences. The determinant is the real-analytic positive branch of the fourth root of |det_R| near the identity; it is not a signed determinant of an arbitrary non-Hermitian quaternionic matrix globally.

Historical baseline: S. Alesker, *Quaternionic plurisubharmonic functions and their applications to convexity*, arXiv:math/0606756v3 (2016), §1, Claim 1.7 (selfadjoint spectral theorem), Thm.1.8 (normalized fourth-root polynomial), Thm.1.9 (congruence), Ex.1.10 (2x2), Thm.1.16 (ordered cycles). Author paper https://arxiv.org/pdf/math/0606756 checked. No new candidate result is deduced from that reference alone. For a Hermitian matrix H, eigenvalues real and det_M(tI+H)=prod(t+lambda_i); order at zero is n-rank_H(H). For arbitrary A the algebraic multiplicity equals dim ker(A^n), not necessarily dim ker A; the 2x2 nilpotent [[0,1],[0,0]] is the counterexample. These classical single-variable identities do not establish (8.5).

## 2. Independent multivariate expansion

For u_i>0 close to zero, I+UD is similar to I+sqrt(U)D sqrt(U), a positive definite Hermitian matrix. Its fourth-root germ agrees with the signed Moore determinant there. Expanding the Moore ordered-cycle expression, each term of a selected principal submatrix acquires product of u_i over precisely its indices (each index appears once as a row and once as a column); diagonal identity contributions select the complement. Hence equality of analytic germs:

    G(D;u)=det_H(I+UD)=sum_{S subset [n]} det_M(D_S) prod_{i in S} u_i,

including the empty minor 1. This extends polynomially in all real u, not necessarily as the absolute fourth root globally. Each variable has degree at most r in G^r. Consequently

    F_r(D)=sum_{(S_1,...,S_r) ordered disjoint partition of [n]}
                prod_j det_M(D_{S_j})

with empty blocks permitted. Equivalently sum over unordered set partitions pi of [n] with |pi|<=r, weighted by falling factorial (r)_{|pi|}. This proves the coefficient is a homogeneous polynomial of degree n in D, affine in each effective width k_i, with derivative in k_i equal to F_r(D_{-i}) (differentiate minors containing i along the diagonal; there are r choices for the block, cancelled by 1/r). For PSD D all principal minors nonnegative. Thus F_r>=0 there. For n=2, write D=[[a,q],[q*,b]], q*=quaternion conjugate:

    F_r(D)=r²ab - r|q|² = k_1 k_2 - r |q|².

For n=3, write m_ij=det_M(D_{ij}), m_123=det_M(D):

    F_r(D)=r m_123 + r(r-1)(m_12 D_33+m_13 D_22+m_23 D_11)
             + r(r-1)(r-2)D_11 D_22 D_33.

These are polynomial identities, not statements about the arithmetic volume. Note scaling: using r² on the off-diagonal term would be incorrect; at r=2 and D=[[1,i],[-i,1]], F_2=2 even though D has quaternion rank 1. That example rules out identifying F_r with matrix rank or ordinary determinant.

## 3. Probe identity, equation (8.46), proved

Adjoin a column x and effective width t, i.e. D[x,t]=[[D,x],[x*,t/r]]. Add a commuting real variable v for this vertex. In the real determinant representation, ordinary block elimination gives, for u,v near zero,

    det_H(I + diag(U,v) D[x,t])
       = (1+vt/r) G(D - v xx*/(1+vt/r);u).

Indeed the lower-right block is scalar 1+vt/r; its real determinant is (1+vt/r)^4, and elimination has determinant one. Take the consistent positive fourth root (near identity), not a global choice. Raising to r, the scalar factor has linear coefficient t, while the updated matrix is D-vxx*+O(v²) for fixed t. Taking [v] and then [u_1...u_n] proves

    F_r(D[x,t]) = t F_r(D) - partial_{xx*} F_r(D).

No limiting probe width needed for the polynomial. For n=2 the derivative is exactly

    r²(b|x_1|²+a|x_2|²) - 2r Re(conj(q) x_1 conj(x_2)).

First-order coefficient extraction is exact, not an approximation. By a Schur complement, if D is positive definite then D[x,t] is PSD whenever t >= r x* D^{-1} x. Thus conditional on (8.5), the same identity gives the actual loss R_t on this range. For singular D and x outside its range, no finite t makes D[x,t] PSD: choose y in ker D with x*y nonzero and a scalar last coordinate of small appropriate sign, to make the form negative. Do not infer an arithmetic volume identity for an indefinite block. Concrete counterexample to polynomial extension: n=1, D=0, x=1, r>=1. The base width is zero; Thm.8.21(ii) predicts V(D)=V(D[x,t])=0 and zero loss. The polynomial gives F_r(D[x,t])=-r, and formal derivative r, contradicted by nonnegative volume if naively extended. This is NOT a counterexample to the manuscript, whose (8.5) is restricted to PSD and whose (8.3) is a left derivative of V, not of the polynomial off its proven cone.

## 4. Conditional reconstruction of the arithmetic induction in size two

Read §8.14 pp.550–551, traced (8.32) and (8.45) to Lemma 8.45 pp.538–539 and §8.13 pp.548–550. Explicitly assume the actual centered V exists, is locally Lipschitz, zero on nonpositive widths, has correct diagonal values, and the separate secant bound by V_{-i} (8.21(ii)); assume asymptotic probe derivative (8.3) and the stronger two-base-vertex projection inequality (8.45) for the same centered volumes. These are substantive arithmetic assumptions, not consequences of the matrix identities.

For n=2 and D>0 write h=V-F_r. Fix a vertex i, forward width step s>0 (in k_i), Δ_s f=f(D+s E_ii/r)-f(D), and g=-Δ_s h. From the secant bound Δ_s V≤s k_j and exact polynomial difference Δ_s F=s k_j, g>=0. As k_i->∞ at fixed other entries, V-F->0 by (8.3) on the one-dimensional base V(k_j)=k_j, and (8.46). Thus h is nonincreasing in k_i (over the positive definite ray), with limit zero; h>=0. If g=0 at D for every forward s>0, h stays constant along the ray and hence h(D)=0.

For a rank-one velocity [q]=qq*, evaluate the forward-width version of (8.45) on the augmented width T:

    Δ_s V(D[q,T]) ≤ Δ_s V(D)/k_j * V(D_{-i}[q_j,T]).

By the one-dimensional base and (8.3), the last factor equals T k_j - r|q_j|² + o(1). Meanwhile (8.46) gives Δ_s F(D[q,T])=s(T k_j-r|q_j|²). Subtract and cancel the terms proportional to T. Using (8.3) on both base endpoints and the polynomial identity yields

    partial^-_{[q]} g(D) ≤ (r |q_j|²/k_j) g(D).

No interchange between derivative and limit is needed here: s is fixed and the two endpoint losses each converge. On any compact rank-one segment inside the positive definite cone, k_j has positive infimum, the coefficient is bounded, and local Lipschitz gives absolute continuity. For almost every segment parameter the left derivative coincides with the usual derivative. By multiplying by exp(-C v), g(v)≤g(0)exp(Cv). From a diagonal initial matrix the two h values are zero, so g(0)=0 and g vanishes. Every positive definite D is reachable from cI (0<c<lambda_min(D)) by successive additions of nonnegative rank-one summands of D-cI; segments stay positive definite. Apply to each fixed s, then use the ray argument above. Continuity extends the equality from positive definite to PSD. This provides an end-to-end **conditional** proof of (8.5) for two vertices, and identifies the exact nonclassical bottleneck: (8.3) plus (8.45) (and the centering and secant premises). In particular, the simple two-variable determinant/rank tests alone never establish these premises.

For larger size §8.14 uses (8.32), split-block multiplicativity and the auxiliary equality hypothesis in (8.47); that propagation remains a separate obligation. The source's proof of (8.45) uses evaluation-cell deletion, the rectangle rule, (8.17), slopes and transport; those assertions are not independently reconstructed in this increment.

## 5. Remaining external dependency and a quantitative check on centering

The source [36] is OpenAI, *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*, December 19, 2026 (author README https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/README.md). The public LaTeX listing (build/main.tex, 3.77 MB) could not render, and the raw PDF URL was not accessible through the search tool. Therefore [36] Theorems 9.1, 10.19 and 11.4, and the actual category/phase/evaluation laws remain unaudited at this step. Keep them separate from the pre-December-19 baseline. Do not infer phase-label Haar law merely from Sato–Tate on conjugacy classes.

The candidate Def.8.6 assigns error delta=b/sqrt(L). By direct integration of the wave on (v,v+L), mu=2b exp(-v/2)(1-exp(-L/2))/L and nu=2b exp(v/2)(exp(L/2)-1)/L. Product is 16b² sinh²(L/4)/L²; shifting v cannot make both masses small. For fixed b>0, choose any L→∞ and v=-L-2 log L; then nu=2b(1-exp(-L/2))/L² and mu grows, so centering can only be realized if the family can accommodate the increased actual width. Conditional on [36] Thm.11.4, (8.2) for a single wave gives excess energy within C b²/L of r|q|² for all positive residual widths, and the error tends to zero. For sums of waves the stated bound is C(delta_1+...+delta_N)^2, not sum of individual squares. This does not prove the joint volume or the pressure formula.

## 6. Evidence from Professor James and new exact repro

User-reported Codespaces terminal results (Python 3.14.2; no repository changes were made by those commands):
- Audit 224 profile test: all four reported checks passed. See floating-point correction above.
- Checkpoint 225: 15,625 matrices in the integer box [-2,2]^6; 78,125 exact complex determinant comparisons; rank counts 1, 168, 15,456 (ranks 0,1,2). Independent reported fraction-free Gaussian elimination: 15,625 rank comparisons, same histogram.
- Checkpoint 226: 1,000 seeded 3x3 Gram matrices, 250 for each rank 0 through 3; 5,000 determinant comparisons and 1,000 rank comparisons. User reported all assertions passed.
- Checkpoint 227: 19,530 diagonal spectral configurations, 131,835 exact coefficient comparisons, dimensions 1–6. Histogram at size n, rank k equals binom(n,k)4^k exactly; total comparisons equal sum_(n=1)^6 (n+1)5^n. User supplied complete PASS output.
- Total reported 231,585 comparisons for 225–227 (not counting subsidiary assertions or 224). User terminal transcript is reported evidence, not direct shell access by assistant.

Assistant reran equivalent implementations in a separate environment, using Gaussian-integer Bareiss determinants and independent fraction-free rank, preserving the original datasets and seed, and Tensor Lagrange interpolation for the new probe. Run:
    python3 repro/225_228_determinant_probe.py --collab
Default omits the previously run experiments and runs new probes only. Observed output:
    2x2: 78125 determinants, 15625 rank comparisons; ranks [1, 168, 15456]
    3x3: 5000 determinants, 1000 rank comparisons
    Spectral: 19530 configurations, 131835 coefficient comparisons
    Collaborative equivalent rerun: 231585 comparisons PASS
    Equation (8.46) exact probe comparisons: 32
    Independent multivariate determinant evaluations: 2008
    Boundary polynomial-extension counterexample: PASS
    All new assertions passed; no floating point.

New checks use r=1..4, four integer quaternionic positive definite bases and probe columns, each with two widths. Interpolate [u_1...u_n] from (r+1)^n exact evaluations of det_C rho(I+UD)^{r/2}, using integer square root of its perfect-square determinant before raising to r. H is PSD, so each value is the positive-root branch. Lagrange weights are exact fractions, independently checked against monomials through degree r. This avoids circularly generating the tested coefficients from the proposed 8.46 identity. Comparisons check the same algebraic identity, not actual arithmetic restriction kernels. Error in calculations is zero; coverage is finite. No cryptographic targets or claims. No software installation or CI.

## 7. Next task

Work backwards from the two-vertex reduction: §8.13 (8.45), then the foundational star/pressure and width-variation laws (8.3), including exact hypotheses and proofs in [36]. Target an independently established rectangle/deletion estimate or a concrete violation in a legal arithmetic model; don't accumulate more diagonal spectral tests. For the next cycle, resolve the external manuscript access if possible. Need actual category realization, common cuts and centering independence; generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and both BSD rank inequalities remain unestablished independently. This is a successful classical proof and conditional reconstruction, not a decisive gap in the full conjecture.
