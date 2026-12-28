# 129 — All-place regularized envelope and mixed-product gradient maximization

2026-12-27 Central. Continued 128, starting main c9cb51be5a11beed8912b82e19b6173ba09e622f. Read research charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (20f3158b2e99c64504fbdb8b897f8c587828ed81), audit 128 (98aa070b42439b86894940b29d5268ab71065ed0), and comparators 010 §3 (related finite-place envelope by fixed-point method), 106 §2 (law selection), 107 §§1,4 (all-place envelope taken as a premise). Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; printed p.11 references [66,67]. Historical baseline files unchanged.

## 1. Sources and statement

Candidate [AH], *Adelic comparison for tensors and Hodge filtrations*, December 11 2026 repository version, TeX date December 9, [pinned main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex), blob c9f3e651efefe398c041b98ee0825b394d040f81, A7 lines 1503–1653, A8 1655–1838, A9 1840–1906. A7 cites [MM] *The matrix multiplication exponent is nine fourths*, November 24 2026, §5.2 proof of Theorem 5.1. Located actual cited [prices.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex), blob 873481c9be8c257b89848f75da4e7546427e65a8, lines 111–181. MM's assisted cost is superadditive/concave and minimized using an upper supporting plane; AH's regularized cost is subadditive/convex and maximized. Do not treat MM's proof or its paper's main claim as an established premise; derive the gradient argument here. These are pre-Dec-19 dated candidate manuscripts, separate from established baseline.

Historical sources checked: J. Shapiro, Princeton MAT520 Functional Analysis (Fall 2025), [Lemma 6.24](https://web.math.princeton.edu/~js129/PDFs/teaching/MAT520_fall_2025/MAT520_Lecture_Notes.pdf#page=53) (Fekete); R. Jerrard, University of Toronto 1501 [Differentiability properties of Lipschitz functions, §2.2 Theorem 3](https://www.math.utoronto.ca/rjerrard/1501/notes/week4.pdf#page=11) (Rademacher: Lipschitz on Euclidean space implies total differentiability a.e., including uniform directional remainder on a unit ball); T.M. Cover and J.A. Thomas, *Elements of Information Theory* (2nd ed., 2006), Ch.11 Theorem 11.1.3, [public chapter copy](https://samfinlayson.com/files/notes/Cover_and_Thomas_ch11_info_and_stats.pdf#page=4) (type count upper and lower bounds). The needed upper binomial bound is also directly derived. Finite-intersection compactness per prior 127. No assumption about the candidate's original BSD claim.

Fix a finite nonempty set S of sites, a number field K, one place v and lambda>0. Assume H is the candidate **given** ordinary geometric functional with nonnegative real values on nonzero tensors, H(0)=-infinity, log-product additivity and scalar invariance under nonzero scalars, local restriction monotonicity and soft ordinary sum of width W(S). Assume compatibility with empty/trivial legs, grouping, and translation, as reconstructed conditionally in 014,126,128. Norm F is the Frobenius norm at an infinite place or coefficient max at a finite place, using the extending absolute values of AH. On a fixed numerical format, ordinary sums satisfy triangle inequality (ultrametric at finite places); tensor products multiply F; separate-site maps have operator norms for the respective underlying Euclidean or max norm and these norms are stable under tensor with identity. For any other linear map L requiring an inheritance inequality, explicitly assume a uniform increase bound H(LT)<=H(T)+a for all relevant arrays including spectators, and a coefficient-norm operator bound stable with spectators. This checkpoint proves Aenvelope relative to these inputs. It does not construct the modular H.

Use natural logs, w=W(S)+lambda>0. For nonzero T define c(T)=H(T)+lambda log F(T), r(T)=inf_(T=sum_i T_i) w log sum_i exp(c(T_i)/w), and p(T)=lim_n r(T^n)/n. Decompositions are finite ordinary sums over K in T's format. Omit zero summands; set c(0)=r(0)=p(0)=-infinity, zero product absorbing. All permutations of labels within one site are local isomorphisms preserving H and norm, hence c,r,p. The claim: for each fixed T there exists one P on all tensors of S additive on products, satisfying all inheritance inequalities, P<=p and the soft ordinary sum upper bound of width w, such that P(T)=p(T). P may depend on T; it is simultaneous on products, not yet one maximizer for all tests or a common adelic law.

## 2. Regularization, finite type bounds and ambient independence

Write q=lambda/w<=1. Since H>=0 and F(T)<=sum_i F(T_i), concavity of x^q (or subadditivity at 0) gives F(T)^q<=sum_i F(T_i)^q<=sum_i exp(c(T_i)/w). Thus lambda log F(T)<=r(T)<=c(T). For sums, concatenate approximating decompositions and send each approximation error to zero; r obeys exact soft sum upper bound with w. Multiplying decompositions proves r(TU)<=r(T)+r(U) using c multiplicative in exponentiated form and factorization of the soft sum. For nonzero scalar b, multiplying all summands by b and by b^-1 proves r(bT)=r(T)+lambda log|b|_v, exact; in particular r(1)=0. By subadditivity in the power and the linear norm lower bound, Fekete gives finite p(T)=inf_n r(T^n)/n. It follows that p<=r<=c, p(UV)<=p(U)+p(V), p(T^k)=k p(T), and p(bT)=p(T)+lambda log|b|. Power equality follows by taking the convergent subsequence kn; no interchange of unrelated infima.

For a fixed block length k, fix T^k=sum_(j=1)^d B_j near-optimal, with b=soft_w(c(B_j))<=k(p(T)+epsilon). For n=mk+s, 0<=s<k, expand m copies of the block decomposition; group words by multiplicities alpha_j summing to m. There are at most (m+1)^d types. Each word of a type has c=sum alpha_j c(B_j), with exact invariance under permutations of local indices. For its ordinary sum, H increases by at most W log M, norm contributes at most lambda log M (finite-place term is actually zero), where M=multinomial(m;alpha). Since M exp(sum alpha_j c(B_j)/w)<=exp(m b/w), type sum has c<=m b. Multiply by T^s. Thus an explicit decomposition has at most (m+1)^d terms, each
    c<=n p(T)+n epsilon+C_k,
    C_k=max_(0<=s<k) s(c(T)-p(T)).
Here c(T)>=p(T), c(T^s)=s c(T). All constants depend on fixed T and block, not on n. For epsilon_l=1/l pick k_l,d_l and then increasing thresholds N_l so for every n>=N_l both C_(k_l)/n<=1/l and d_l log(n+1)/n<=1/l. At n use the largest l with N_l<=n (ensure N_l strictly unbounded). This yields count exp(o(n)) and each c<=n p(T)+o(n) for *all* sufficiently large n, with errors uniform over all retained terms; no claimed universal convergence rate in T. Converse: if along any unbounded subsequence there are decompositions into exp(o(n)) pieces with c<=n a+o(n), the soft sum bound implies p(T)<=a since p limit already exists.

Width may change when enlarging the ambient set S by trivial legs. The possible decompositions of a fixed format are canonically unchanged because these dimensions are one, and each c is unchanged by compatibility. The short-decomposition characterization (forward above and converse with the new fixed width) gives equality of p in the two ambients. This need not hold for the finite r. In fact r for singleton can be smaller-width than r in larger placement, though the limit is common; no identification of r across ambients is used. Translation also preserves p because c and decomposition sets are translation invariant. If L acts with spectators and has uniform increase bounds as in §1, apply L to each tensor copy of a short decomposition at the input sites. The resulting output c increases by at most n(a+lambda log||L||_v), and output site width remains fixed. The converse gives p(LT)<=p(T)+a+lambda log||L||. If output zero inequality trivial. When input/output supports differ use a fixed ambient union, p invariant; this does not imply every future maximizer has the exact smaller-width sum rule on subsets. A9 normalizes widths later.

## 3. Coordinate extraction, mixed rays and a quantitative compact-net limit

Fix finitely many distinct nonzero named tensors A_i and let U(k)=tensor_i A_i^k_i for k in Z_+^d. Define R(k)=r(U(k)) and P0(k)=p(U(k)). For a nonzero coordinate a_i of A_i, project the new A_i factor at each site to its corresponding basis coordinate; the output is a_i U(k). This map has operator norm one for both F, and H nonincreasing, so applying the projection to every term of a decomposition of U(k+e_i) gives
    ell_i=lambda log|a_i| <= R(k+e_i)-R(k) <= r(A_i).
The upper bound is product subadditivity. This projection also works if k=0, with U(0)=1. In particular R(k) cannot have arbitrarily negative tails beyond linear bounds. Similarly through the map on n-fold powers,
    ell_i <= P0(k+e_i)-P0(k) <= p(A_i).
Take a_i maximizing coefficient absolute value if desired. Let L_R=max_i max(|ell_i|,|r(A_i)|). Compare arbitrary lattice points via their coordinatewise minimum and unit increments. Then |R(k)-R(l)|<=L_R||k-l||_1; likewise for P0 with L_P<=L_R because p(A_i) lies between ell_i and r(A_i).

Extend P0 to rational orthant by P0(k/d)=P0(k)/d; compatibility follows from exact power homogeneity at common denominators. This is sublinear by subadditive p and is L_R-Lipschitz by clearing denominators. Extend uniquely to the closed real orthant preserving these inequalities.

Moving-ray lemma (explicit control, important for the binomial step): if k_N/N->x with arbitrary integer k_N>=0, then R(k_N)/N->P0(x), not merely along fixed rays. For a nonnegative rational y=b/d choose l_N=floor(N/d)b. Then by Fekete R(l_N)/N -> P0(y), also if b=0 since R(0)=0. The bound
    |R(k_N)/N-P0(x)| <= L_R||k_N/N-y||_1
      + L_R||b||_1/N + |R(l_N)/N-P0(y)| + L_R||y-x||_1
follows by the lattice Lipschitz estimate. First fix y close to x, take N large, then approximate x arbitrarily; no uniform Fekete rate presumed. In fact convergence is uniform on bounded exponent boxes in the following sense: given a bounded box [0,M]^d and eta>0, choose a finite rational eta-net {b_j/d_j} for the box (l1 metric). Use the same bound with x=k_N/N and nearest y_j. For every k_N/N in the box the error is <=2L_R eta+max_j L_R||b_j||_1/N+max_j |R(floor(N/d_j)b_j)/N-P0(y_j)|. Both maxima tend to zero since the net is fixed. Thus for any tolerance choose eta and then N; this proves uniformity on fixed boxes, not over changing lists of tensors. This upgrades the paper's moving count convergence at A7 1620–1629 to an explicit finite-net argument.

## 4. Entropic inequality and gradient constraints

Include any nonzero A,B,C=A+B in the finite list (same format), and use [A] etc for unit exponent vectors. For rational x,u>=0, choose N clearing denominators, with m=Nu integer. Expand C^m times U(Nx). For each count j of A there are binom(m,j) summands with identical r because their tensors differ only by local index permutations, not by cross-site permutations. Repeated soft ordinary sum gives
    R(Nx+m[C]) <= max_(0<=j<=m) {R(Nx+j[A]+(m-j)[B])+ w log binom(m,j)}
                      +w log(m+1).
For 0<j<m, binomial probability at j of Bernoulli parameter t=j/m is <=1, hence log binom(m,j)<=m h(t), h(t)=-t log t-(1-t)log(1-t), also true at endpoints. Divide by N. By §3's bounded-box uniform convergence, R/N on all these counts differs from P0 by o(1), uniformly in j; w log(m+1)/N->0. Compact interval and continuity of h and P0 now imply
    P0(x+u[C]) <= max_(t in [0,1]) (P0(x+ut[A]+u(1-t)[B])+w u h(t)).
For u=0 it is identity; extend rational x,u to all nonnegative reals by continuity (max of a continuous function over fixed compact t is continuous). No exchange of an infinite alphabet or growing sites.

For any uniform inheritance A->B of additive budget b the same map on uN copies with spectators gives
    P0(x+u[B]) <= P0(x+u[A])+ub.
For product identity D=A⊗B, P0(x+u[D])=P0(x+u[A]+u[B]); local coordinate identifications yield equalities, scalar multiplication gives exact scalar identities. All extend from rationals. The unit constraint P0(x+u[1])=P0(x) also holds.

Take a total differentiability point x of P0 in the strict positive orthant (nonempty open subset). Local Lipschitz and Rademacher give a dense full-measure set; one may extend by the McShane formula to all R^d before using the theorem, or apply it on each ball interior. Let g=grad P0(x). Increment intervals imply ell_i<=g_i<=p(A_i), and product/identity and inheritance relations differentiated at u=0 give precisely additive products, scalar/unit and map bounds for these names. For the sum inequality the total derivative remainder is o(u) uniformly in t because the directions t[A]+(1-t)[B] have uniformly bounded norm. More quantitatively if omega_x(u)=sup_(0<||h||_1<=u)|P0(x+h)-P0(x)-g·h|/||h||_1 within the orthant, then omega_x(u)->0; the entropy inequality at u>0 yields
    g_C <= max_t(t g_A+(1-t)g_B+w h(t))+2 omega_x(u).
The maximum equals w log(exp(g_A/w)+exp(g_B/w)): set alpha=e^(g_A/w), beta=e^(g_B/w); first derivative vanishes at t=alpha/(alpha+beta), strict concavity and endpoints give the maximum (both finite positive). Send u->0 to obtain the soft sum. This is stronger than merely bounding by max+ w log2. For an n-term sum include nonzero partial sums in the finite list; zero partial sums can be reset and zero operands omitted. Iterating the associative soft sum gives the general inequality.

Important counterexample to a shortcut: arbitrary supporting subgradients need not preserve this nonlinear sum relation. Toy convex homogeneous p(x)=max(g1·x,g2·x) on three coordinates A,B,C, g1=(log1,log4,log5), g2=(log4,log1,log5), w=1. Both linear pieces satisfy exp(g_C)<=exp(g_A)+exp(g_B) with equality; hence their maximum satisfies the mixed entropy inequality (each piece has its own maximizing t). At x_A=x_B>0 any convex combination is a subgradient. Midpoint g=(log2,log2,log5) violates 5<=2+2. This is not a model of all tensor axioms or counterexample to Aenvelope; it explains why MM's concave supporting-plane shortcut cannot be transposed to arbitrary convex subgradients. Density of differentiability points and taking limits of gradients is essential to this route.

## 5. Exact maximizing extension

For a fixed target T=A_i choose differentiability points x_j in the positive orthant tending to the coordinate vector e_i. Homogeneity gives Euler equality g_j·x_j=P0(x_j) by differentiating t->P0(tx_j)=tP0(x_j) at t=1. Consequently
    |(g_j)_i-p(T)| <= 2 L_R ||x_j-e_i||_1.
Indeed the difference can be split into g_j·(e_i-x_j) and P0(x_j)-P0(e_i), each bounded by L_R times distance. Bounded gradients have a convergent subsequence; its limit respects all finite constraints since ordinary sum softmax is continuous and product/inheritance linear in finite evaluations. It attains target p(T) exactly by this estimate.

Over the set of all nonzero coordinate tensors at S (including every finite format and chosen representatives under leg grouping/identification), choose intervals [ell_A,p(A)] with ell_A=lambda log|a_A| for a nonzero coordinate. They are nonempty by norm bound. Any finite list of constraints involves only finitely many tensors: extend its name list by target, nonzero operands and outputs and any needed nonzero intermediates; apply §4–5, then fill all unused coordinates arbitrarily in their intervals. The finite constraint family including P(T)=p(T) therefore has finite intersection property in the compact product. By Tychonoff there is one function on all formats satisfying all constraints, assigning zero tensor -infinity separately. It is admissible and maximizes T; any admissible function <=p by definition. The admissible set is closed, compact, nonempty. This reconstructs AH Lemma Aenvelope (not merely an upper bound). No need to assume a single differentiability point for infinitely many tensors or select an uncountable sequence; compactness is over finite relations. The near-target estimate gives a finite-list accuracy control, but not a constructive algorithm for arbitrary P.

For consistency, another route is suggested by 010's commuting normalized shifts on a positive function cone after exponentiating by exp(P/w). The mixed-gradient proof above covers both finite and infinite places directly and does not need that fixed-point route. In particular a finite-place proof using ultrametricity alone cannot stand in for this all-place result.

## 6. An explicit archimedean diagonal envelope, and exact tests

New bounded example on two sites separated by W=lambda/2, at a real or complex archimedean place, with positive rational diagonal matrix D=diag(a_1,...,a_k). On two sites ordinary H(T)=W log(rank T) by rank normal form and wire rule. Then
    c(T)=lambda log(sqrt(rank T) F(T)).
For any matrix T, its nuclear norm N(T)=sum singular values satisfies N(T)<=sqrt(rank T) F(T) by Cauchy-Schwarz. Triangle inequality for N follows directly from its dual description max_(||B||_op<=1) |tr(B^*T)|: singular value decomposition gives the upper bound by unit diagonal entries in the singular-vector basis and attains it with the partial isometry. Thus, with lambda/w=2/3, for any decomposition exp(r(T)/w)>=N(T)^(2/3) using the triangle inequality and subadditivity of the power 2/3 as in §2. Nuclear norm multiplies on Kronecker powers because singular values multiply, so p(D)>=lambda log(sum a_i). (This lower bound even holds for arbitrary complex matrices; decompositions over K are a subset.) Conversely split D^n into type blocks of like diagonal entries, M=multinomial(n;alpha) nonzero entries of common value a^alpha=prod a_i^alpha_i. Rank=M and Frobenius=sqrt(M)*a^alpha, so c(block)=lambda log(M a^alpha)<=lambda n log(sum a_i) by the multinomial theorem. There are binom(n+k-1,k-1)<= (n+1)^k types. Hence
    0<=r(D^n)/n-lambda log(sum a_i)<= w k log(n+1)/n
and p(D)=lambda log(sum a_i). No transcendental arithmetic is needed to check the type inequalities. In particular diag(1,3) gives exp(2 c(D)/lambda)=20 while exp(2 p(D)/lambda)=16, a strict example: replacing p by c can lose budget even at a simple archimedean place. This uses no modular plane existence beyond the known two-site rank functional, and is a local example, not BSD evidence. All formulas apply over Q with usual absolute value using positive square magnitudes; no cryptographic targets.

Executed exact tests below: type sums and rank/Frobenius square identities for positive integer diagonals, binomial probability inequality, a synthetic subadditive lattice model for moving-ray/coordinate increments, and the explicit non-differentiability toy warning. The synthetic model is not a tensor functional. No Lean kernel run.

```python
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod, isqrt
# For diagonal T with positive integral entries at one archimedean place,
# W=lambda/2, c(type)/lambda is log(multinomial*product entries).
def types(n,k):
    if k==1:
        yield (n,); return
    for j in range(n+1):
        for tail in types(n-j,k-1): yield (j,)+tail
tn=0; groups=0; strict=0
for k in (2,3):
    for a in product(range(1,5),repeat=k):
        strict+=(sum(a)**2<k*sum(x*x for x in a))
        for n in range(1,9):
            count=0; total=0; biggest=0
            for m in types(n,k):
                M=factorial(n)//prod(factorial(x) for x in m)
                v=prod(x**j for x,j in zip(a,m))
                frob2=M*v*v
                # exp(2c/lambda) = rank * Frob^2
                assert M*frob2==(M*v)**2
                b=M*v; total+=b; biggest=max(biggest,b)
                assert b<=sum(a)**n
                count+=1; groups+=1
            assert total==sum(a)**n
            assert count==comb(n+k-1,k-1)
            assert biggest*count>=total
            tn+=1
# Binomial entropy bound C(N,j)*(j/N)^j*(1-j/N)^(N-j)<=1
ent=0
for N in range(1,81):
    for j in range(N+1):
        assert comb(N,j)*Q(j,N)**j*Q(N-j,N)**(N-j)<=1
        ent+=1
# Subgradient warning: exponentiated midpoint costs (2,2,5)
# although both endpoint triples obey ordinary sums.
assert 5==1+4==4+1 and 5>2+2
# Synthetic log-envelope on Z_+^2: r(k)=max(3k1+k2,k1+4k2)+ceil_sqrt(k1+k2).
# Exactly subadditive; moving-ray defect in integer quotes <= ceil_sqrt(total).
def ceil_sqrt(x): 
    z=isqrt(x); return z+(z*z!=x)
def p(k): return max(3*k[0]+k[1],k[0]+4*k[1])
def r(k): return p(k)+ceil_sqrt(sum(k))
vec=list(product(range(8),repeat=2)); sub=0; steps=0
for a,b in product(vec,repeat=2):
    assert r(tuple(x+y for x,y in zip(a,b)))<=r(a)+r(b)
    sub+=1
for a in vec:
    for i in (0,1):
        b=tuple(x+(j==i) for j,x in enumerate(a))
        assert 0<=r(b)-r(a)<=5
        steps+=1
print('diagonal powers',tn,'type groups',groups,'strict examples',strict,
      'entropy checks',ent,'subadditivity',sub,'coordinate increments',steps)

```
Output: diagonal powers 640; type groups 11200; strict examples 72; entropy checks 3320; subadditivity 4096; coordinate increments 128. All assertions passed, zero rounding. 72 counts nonconstant tuples of entries satisfying strict Cauchy, not 72 distinct power sequences.

## 7. Status and next obligation

The all-place exponent-envelope, width/ambient independence of p, inheritance, mixed-product differentiability and maximum attainment on finite sites are independently reconstructed conditional on H; 107's A8 product-bound and shared-bit step now have this input in addition to 128's code identity. The Aheight chain still relies on the actual minimal modular planar H and AR accelerator, with other quantitative premises retained (108–112, 126–128). No proof of that existence. Next audit A8 1786–1838 and A9 1840–1906 simultaneous selection, sharp width normalization, completion and extension of laws across *arbitrary finite placements*; compare 106–107 and 127 to avoid duplicate reductions, in particular distinguish fixed ambient w from intrinsic width of support after normalization. Then return to BSD's analytic restriction-family bridge. AH, SA, ERH and BSD remain independently unestablished. No decisive global gap proved. No professor decision required.
