# 014 — Exact spectral extensions, limit stability, and modular insertion
2026-12-21 (Central); continuation of audit 013.

## Scope and provenance
This is a reconstruction of candidate dependencies, not a BSD result. Preserve audits 001–003 and the dated pre-2026-12-19 historical baseline unchanged. The candidate manuscripts are not treated as established literature merely because their filenames predate the cutoff.

- [ET] *Euclidean geometry in the asymptotic spectrum of tensors*, `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex`, revision 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 408773173318cb2dc09b5d288d021c969b7fed76; lines 1–165 (normalization/limits), 285–407 (extension), 409–607 (convexity/geodesics).
- [AR] *Arithmetic tensor geometry*, `preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex`, same revision, blob 0a77d073455e0aad605714aed0fc009598b633a6; lines 922–1098 (dyadic preorder/comparison), 1144–1217 (segment insertion). Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
- Baseline dependency: Wigderson–Zuiddam, *Asymptotic spectra: theory, applications and extensions* (2025), definitions 2.4, 3.1, theorem 3.22, [author-hosted PDF](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf), checked in audit 010 and revisited here. Use the asymptotic comparison with subexponential multiplicity, not a stronger bounded multiplicity assertion. Fritz, *A generalization of Strassen's Positivstellensatz for preordered semirings* (2021), [publisher](https://link.springer.com/article/10.1007/s11083-021-09570-7), is context, not an additional theorem assumed. Compactness and ultrafilter extension are classical; see University of Toronto [Tychonoff notes](https://www.math.utoronto.ca/ivan/mat327/docs/notes/17-tychonoff.pdf), finite-intersection/ultrafilter construction. All external dependencies here are historical, separate from the candidate proof chain.

## 1. Restriction to subsets and limits
The ordinary spectrum on a fixed finite party set J is a closed subset of the product of compact intervals [0,rank(T)] indexed by coordinate tensors (a set even for an uncountable field); equations for each operation and order inequality involve only finitely many coordinates. Nonzero values lie in [1,rank(T)]. Ordinary spectra exist (flattening ranks); modular spectra are closed by their additional fixed-pair order inequalities and nonempty by audit 010's flattening-rank result. Thus the finite-intersection argument works in both spaces.

Let G denote evaluation by inserting trivial legs outside a nonempty subset S. Integer diagonals obey G(Delta_S(q))=q^e, e=log_2 G(Delta_S(2)), by comparing powers of q to consecutive powers of 2. If e=0 the ordinary rank bound on S forces every nonzero evaluation to be 1. Otherwise let A=G(U)^(1/e), B=G(V)^(1/e) for nonzero U,V. In the n-fold power of the direct sum on S, the blocks grouped by number j of U-factors have G-values
    b_j = G(U)^j G(V)^(n-j) binom(n,j)^e.
Each block restricts from the large tensor; their ordinary sum is the large tensor (after inclusions). Subadditivity in the ambient J gives max b_j <= G(U+_S V)^n <= (n+1) max b_j. The binomial theorem bounds max b_j^(1/e) between (A+B)^n/(n+1) and (A+B)^n. Consequently G(U+_S V)^(1/e)/(A+B) lies between (n+1)^(-1/n) and (n+1)^(1/(en)), for every n. The exact limiting equality is additivity. Zero tensors are handled by identity for direct sum. All other spectrum axioms survive the positive power, and modular monotonicity on S holds by adjoining trivial parties (audit 010). Grouping labels at coincident sites preserves the direct sum up to zero padding and local inclusion/projection.

For any finite placement of a nonzero fixed coefficient tensor with index dimensions q_i, each move from x_i to y_i is realized by contracting one end of a q_i-wire with the original index, so the absolute price change is <= sum_i d(x_i,y_i) log_2 q_i. This proves identification at zero distance, where the grouped one-site nonzero price is zero. The same joining operation proves the triangle inequality for binary wires. A diagonal restricts to every pair-wire, and a tree of pair-wires supplies the diagonal by equating all incident labels at each vertex. Thus diameter(S) <= delta(S) <= total tree length, where delta is the binary common-label price. These arguments apply to modular evaluations as well (ordinary restrictions).

In completion, Cauchy placements define price limits by the movement estimate. In a pointed ultralimit (also for positively rescaled spaces), fix a representative of each site at bounded distance from the basepoint. Gathering all indices at the basepoint gives 0 <= H(T;x) <= sum_i d(x_i,base) log_2 q_i. Hence the price ultralimit exists, and the movement estimate gives independence of representatives and compatibility with grouping. For a finite limit subset of positive diameter its distinct representatives are distinct on an ultrafilter-large set, its delta converges by definition and is bounded above by a star tree and below by the limiting positive diameter. Divide prices by delta and exponentiate to recover a spectral point: every fixed finite equation (including preservation of 0,1, multiplication and direct sum) and every fixed order inequality passes to the limit by continuity. The modular comparisons of fixed tensors likewise pass. For a zero-diameter placement gather into a single site with zero transport cost in the limit. No hypothesis of countability of all tensors (or CAT(0), or prior geodesicity) is required.

## 2. Ordinary exact extension with simultaneous preservation of all old values
Let F be a normalized ordinary spectral point on J, a,b in J, d=log_2 F(E_ab(2)), and choose lambda_a+lambda_b=d with both nonnegative. Prescribe F on every embedded nonzero old tensor and values 2^lambda_a,2^lambda_b for the two new binary wires ap,bp. Call their formal product evaluation f. Do not assume it respects direct sums on the enlarged set.

A monomial with u,v copies of the respective wires and old factor T_0 has, after any covector at p, old value <= F(T_0) 2^(d min(u,v)) <= f(monomial): the covector supplies an arbitrary 2^u by 2^v matrix and its rank is at most the smaller dimension. If u=v, use the identity pairing to attain exactly the prescribed value. This holds jointly for arbitrary entangled covectors across copies, without a tensor-factorization restriction.

Suppose no enlargement matches all prescriptions. Compactness of the enlarged spectrum gives finitely many nonzero tests G_1,...,G_s, including the two wires exactly once, and sigma>0 such that every spectrum point psi violates some ratio in either direction by at least 1+sigma (take a finite subcover of open ratio neighborhoods). Choose integer e with (1+sigma)^e>8s. Let M=product G_i^e; variants M_i (2s of them) change one exponent to 0 or 2e. Choose positive integers L,L_i giving 1/(8s)<L_i f(M_i)/(L f(M))<1/(4s), possible by rational approximation with a shared sufficiently large denominator. Each psi has a variant with psi(M_i)/f(M_i)>8s psi(M)/f(M), hence psi(LM)<psi(bigoplus L_i M_i). The ordinary restriction semiring satisfies the Strassen hypotheses: usual integer order (a cut flattening), each nonzero tensor between unit and an integer rank, X<=X direct-sum Y, tensor/direct-sum monotonicity, and integer powers bounded naturally. Thus the cited asymptotic spectrum theorem gives
    (LM)^m <= K_m (bigoplus L_i M_i)^m,   log_2 K_m=o(m).
This suffices without strengthening it to a constant K.

Contract the target at p by the identity pairing on its equal wire bundles and all-ones on the L^m copy labels. This gives an old tensor of value (L f(M))^m; the copy factor becomes the full old diagonal. Pull the covector through the p-map on the comparison supply, and expand all direct-sum branches. Within a branch the old factor has trivial p leg; the pulled-back covector cannot affect it and the bound just proved for the two total wire multiplicities applies. The remaining local maps decrease value. Summing old tensors via ordinary subadditivity yields value <= K_m(sum_i L_i f(M_i))^m < K_m (L f(M)/2)^m, impossible for sufficiently large m. Hence all old prescribed coordinates are attained simultaneously, not just the tested ones.

The same separation proves the weighted-star assertion: replace the two new generators by S_w=product_i E_pi(2^{w_i}), w_i nonnegative integers. Prescribe 2^g, g=sup_{h>=1,T!=0} log_2 F(T)/h over dimensions 2^{h w_i}. Rank gives 0<=g<=sum_i w_i. Contracting u star copies at p realizes exactly arbitrary tensors of those local dimensions, so the upper bound is 2^{ug}; in an m-fold target, tensor floor(um/h) copies of any trial T and pad with nonzero simple vectors in remaining dimensions. This gives limiting mth-root lower bound F(T)^{u/h}; take the supremum. The same contradiction holds since one may choose contractions whose old target values have limit of mth roots L f(M) (when contraction yields zero discard it). Any extension's star price is at least g by the same upper bound. For all-zero weights choose any center. This is an exact variational statement, not a claim that the supremum over h is attained.

For an arbitrary spectral space, take finite subsets containing the specified sites, normalized by their nonsingular diagonal scale and rescale the resulting price systems back. One-point and zero-distance cases are trivial, handled by same site; for a star of positive total weight choose a positive-weight site as basepoint. Choose an ultrafilter on the directed finite subsets containing every tail (finite intersection property). Every old finite placement is eventually included and all its prices fixed; off its tail use the basepoint representative. The new site's distance to the chosen endpoint (or bounded weighted-star sum) is bounded. Section 1 therefore gives an extension retaining all old prices. This argument works for a set of arbitrary cardinality.

## 3. Joint convexity and completion of the ordinary geodesic extension
The one-index inequality and exterior identity in [ET] 409–499 follow from the integer ordered-subset identity D_j L_i+L_i D_j=delta_ij I. For Q=q^n and 1<=l<=Q-1, set R=binom(Q,l), R_+=binom(Q,l+1), R_-=binom(Q,l-1). The ratios (Q-l)/(l+1), l/(Q-l+1) give log_Q(R_+/R)->s and log_Q(R_-/R)->-s for any fixed s in [-1,1], taking l=floor(Q^(1-s)) for s>0, complementary for negative, middle for zero. (At s=1 use l=1.) This argument is valid in every field, including characteristic two, because the equality is integral.

With new index on a segment point z at fraction t, the two operator terms route l+1 and l-1 exterior labels respectively between z and an endpoint. The first uses T_B^n and wires of dimensions R from A to z, R_+ from z to B; the second uses T_A^n and R_- from A to z, R from z to B. Their ordinary sum equals T_z^n times the R-wire on AB. Cancel its exact nonzero price. With normalized F, distance d=d(A,B)>0, the bound is
    F(T_z)^n <= F(T_B)^n (R_+/R)^((1-t)d)
              + F(T_A)^n (R_-/R)^(td).
Choose s=log_q(F(T_A)/F(T_B))/d in [-1,1] by movement, so both terms' nth-root limits equal F(T_A)^(1-t) F(T_B)^t. Degenerate q=1,d=0,t=0,1 follow from transport. Thus log prices are separately convex; exact cancellation of catalysts does not require border restriction. Independent endpoint relocation follows by applying this inequality repeatedly.

For a coupling of several endpoint moves, independent relocation is not sufficient. Here is the finite table argument. Normalize on the finite set of all endpoint and intermediate sites with positive diameter. Let N be a table of bounds for the price/n of a branch of T^n, with prices/n of accumulated catalysts subtracted. Initially N is the original endpoint price table. For a specified mark i, use another exterior identity on its dimension Q=q_i^n, now on its endpoint wire A,B. When the new marked factor is at A the first term can use the old factor either at A with the R-wire, or at B with the R_+-wire; the second term at B can use its old factor at B with the R-wire or at A with the R_--wire. At a common endpoint the old and new operators are local; the opposite-end implementation transmits the intermediate exterior basis label. Consequently, writing N_0,N_1 for the two slices and choosing ratio s=c/(d_i log q_i), the two child upper tables, after subtracting the new catalyst, are
    (min(N_0,N_1+c), N_1),  (N_0, min(N_1,N_0-c)).
There is a uniform o(1) perturbation for each of finitely many such choices as n->infinity, from the binomial ratios. Zero terms need not be assigned finite prices; omit them, still retaining these valid upper bounds for nonzero terms.

Let D=N_0-N_1; choose c midway between its minimum and maximum. Initially all differences lie in [-d_i log q_i,d_i log q_i]. Each split changes D to min(D,c) or max(D,c), halving its oscillation (max minus min). For any other coordinate j, if all its differences lie in [l_j,r_j], they remain in that interval: entrywise minimum of two functions with the same bounds preserves those bounds, by translation monotonicity of the minimum. Thus oscillations from previously treated coordinates cannot increase. Choose splits using the ideal, unperturbed tables; accumulated uniform error at finite depth is o(1) because min is 1-Lipschitz in sup norm. After finitely many cycles, each coordinate's difference oscillation is <=epsilon. Telescoping from one corner shows each leaf table differs from an additive function of the endpoint choices by <=r epsilon for r marks: use at the corner each directional increment and compare it with the increment at the point of the telescoping path. The means of an additive function under any two couplings with identical marginals agree. Independent relocation thus bounds each leaf's interior price, net of catalysts, by its given coupling's mean table +2r epsilon+o(1). Each table entry only decreased relative to its parent. At each split the ordinary sum bound for two terms costs <=1/n in normalized log and the new catalyst's price cancels; the total error is at most depth/n plus the uniform finite-depth o(1). Let n->infinity before epsilon->0 to get the joint convexity inequality. Same normalized argument for modular evaluations: only ordinary restrictions, addition, tensor product, and exact cancellation were used.

Apply joint convexity to a wire whose two endpoints move with the same Bernoulli choice at common fraction t. This yields d([a,b]_t,[c,e]_t)<=(1-t)d(a,c)+t d(b,e). In particular interval points are unique whenever present. For a space with arbitrary starting set, well-order its pairs, insert one midpoint at a time using section 2 (infinite-space version) and take unions at limit ordinals. Each union preserves finite placements. Repeat for countably many rounds so every pair in the union has a midpoint. The midpoint estimate extends this operation continuously to the metric completion by section 1 (pairs of convergent sequences have Cauchy midpoints). Repeated midpoint insertion defines dyadic interpolation; adjacent dyadic distances sum to the original endpoint distance, so by the triangle inequality every dyadic pair distance must equal the appropriate fraction of the endpoint distance. Completeness extends it to real t. Uniqueness, synchronized convexity, and continuity follow from the same estimates. This closes the ordinary complete geodesic extension/limit-stability premise in audit 013; its conditional curvature implication can now be combined with these ordinary premises within its stated norm-rigidity assumptions. No modular flat dimension induction follows automatically.

## 4. Modular segment insertion: explicit elimination of the new party
Assumptions: modular preorder is the all-large-n dyadic comparison in [AR] lines 922–952 (every epsilon>0,c positive integer; height O(n) for fixed epsilon,c); its semiring/saturation and flattening prerequisites and weak spectral comparison are as reconstructed in audit 010. Work in old normalized scale one, so d<=1 because the pair wire restricts from the full binary diagonal. Use integral representatives for tests, which preserves all values under nonzero rational scaling. Suppose the two new wire prescriptions 2^(rho d),2^((1-rho)d) fail to coexist with all old values. Use exactly the compactness separation and multiplicity choices in section 2, now in the closed modular spectrum. This yields LM <=_M bigoplus L_i M_i without a separate comparison factor, conditional on that established comparator.

In a monomial with u,v wire copies replace both bundles by r(u,v)=ceil(rho u+(1-rho)v) copies of E_ab(2); denote the replaced monomial by a prime. Target u=v=e, so M' has exactly e ab-wires. At the n-th power, the contraction K on the new p-leg selects equality of its ap and bp bundle labels in each target copy and sums the copy labels, entrywise 0 or 1. It gives exactly (LM')^n. Write D_p<=2^(kappa n) for the fixed target p-dimension, choosing a constant kappa independent of c and epsilon.

For each comparison at input accuracy c'=c+ceil(kappa)+1, applying K to the output high error leaves entries divisible by 2^(c'n) and thus by 2^(cn). The new low error is at most D_p 2^(-c'n)<=2^(-cn). In particular the cap on original map heights is not used to control this error; it is the *integer* target contraction that preserves the lattice. Do not interchange a rational pullback and the high error.

For the supply, consider one word w in the n-fold product of the direct sums, including copy indices. The total bundle multiplicities U_*=sum u_i, V_*=sum v_i yield dimensions U=2^U_*, V=2^V_*. All original old factors have trivial p legs. Restrict columns of the p-map to this word and pull K back. The result is an arbitrary dyadic matrix M_st (s in [U],t in [V]); if original maps have height h n, common denominator divides 2^ceil(h n) and magnitude <=2^((h+kappa)n). The word in the primed supply has r_*=sum ceil(rho u_i+(1-rho)v_i)>=min(U_*,V_*). Hence its extra ab-wire has at least min(U,V) labels. Let A[x,i,s],B[y,j,t] be the original old-party maps at a,b, with i,j the other old local coordinates. If U<=V, define
    A'[x,i,k]=A[x,i,k],
    B'[y,j,k]=sum_t B[y,j,t] M_kt
for k in [U], with zero for other wire labels. If V<U instead define
    A'[x,i,k]=sum_s A[x,i,s] M_sk,
    B'[y,j,k]=B[y,j,k]
for k in [V], zero otherwise. The old tensor on this word supplies the same contraction: summing the shared k recovers sum_{s,t} A[x,i,s] B[y,j,t] M_st termwise. All other maps remain unchanged on word columns. This remains valid with extra old parties and arbitrary old tensor coefficients, and summing words via the direct-sum maps (including all comparison-copy blocks) reproduces the exact contracted comparator P_n. There is no additional outer copy inflation: each original comparison copy is replaced by one primed comparison copy, with word-block-specific local maps.

New heights are O(n) at fixed input rate: dyadic denominators are products of at most two original common denominators, each sum contains <=2^O(n) terms, and each magnitude <=2^O(n). Output precision was already checked via K. Therefore LM' <=_M bigoplus L_i M_i' at every prescribed rate and copy exponent, not merely along a subsequence. On the old spectrum F(M')=f(M); each supply F(M_i')<=2^d f(M_i)<=2 f(M_i) since at most one extra ab-wire is rounded up before taking powers. Then sum_i L_i F(M_i')< L f(M), contradicting old monotonicity and additivity. Modular insertion thus holds, conditional on the modular preorder/comparator already audited, including rho=0,1 (coincident sites identified by transport).

This explicit factorization also explains why naively replacing each covector entry independently with a separate direct-sum block would be insufficient: exponentially many added copies could violate the arbitrary-epsilon constraint. The shared smaller index avoids that loss. The infinite-space midpoint and limit arguments above apply to modular systems using this modular insertion and modular limit stability. Joint convexity applies without changing the comparison order. This does not prove their flat dimension, cube spectral rank obstruction, or downstream arithmetic bounds.

## 5. Exact bounded reproducibility check
The following Python 3 standard-library code, independently run here, compares the contracted original matrix with its shared-wire implementation for both orderings of bundle dimensions and five rational fractions. It includes a fixed finite check of the high/low error contraction bounds. No numerical floating point arithmetic, cryptography, or external target.
```python
from fractions import Fraction as Q
from itertools import product
from math import ceil
from random import Random

rng = Random(14021)
def q():
    return Q(rng.randint(-5, 5), 2**rng.randrange(4))

cases = entries = 0
for u, v, rho in product(range(4), range(4), map(Q, ('0','1/4','1/2','3/4','1'))):
    U, V = 2**u, 2**v
    R = 2**ceil(rho*u+(1-rho)*v)
    assert R >= min(U,V)
    O = [[q() for j in range(2)] for i in range(2)]
    A = [[[q() for s in range(U)] for i in range(2)] for x in range(2)]
    B = [[[q() for t in range(V)] for j in range(2)] for y in range(2)]
    C = [[[q() for t in range(V)] for s in range(U)] for z in range(4)]
    K = (1,0,1,1)
    M = [[sum(K[z]*C[z][s][t] for z in range(4))
          for t in range(V)] for s in range(U)]
    def ap(x,i,k):
        if U <= V: return A[x][i][k] if k < U else 0
        return sum(A[x][i][s]*M[s][k] for s in range(U)) if k < V else 0
    def bp(y,j,k):
        if V < U: return B[y][j][k] if k < V else 0
        return sum(B[y][j][t]*M[k][t] for t in range(V)) if k < U else 0
    for x,y in product(range(2), repeat=2):
        direct = sum(O[i][j]*A[x][i][s]*B[y][j][t]*M[s][t]
                     for i,j,s,t in product(range(2),range(2),range(U),range(V)))
        primed = sum(O[i][j]*ap(x,i,k)*bp(y,j,k)
                     for i,j,k in product(range(2),range(2),range(R)))
        assert direct == primed
        entries += 1
    cases += 1
for n,c in product(range(1,5), range(1,5)):
    b = (c+2)*n
    G = [2**b*rng.randint(-8,8) for i in range(2**(2*n))]
    L = [Q(rng.choice((-1,1)),2**b) for i in G]
    K = [rng.randrange(2) for i in G]
    assert sum(k*g for k,g in zip(K,G)) % 2**(c*n) == 0
    assert abs(sum(k*l for k,l in zip(K,L))) <= Q(1,2**(c*n))
print(f'{cases} bundle cases, {entries} exact output identities, 16 error-lattice cases passed')
```
Output:
```
80 bundle cases, 320 exact output identities, 16 error-lattice cases passed
```
These finite checks corroborate the local factorization and error bound, not the asymptotic comparator or the BSD claim; the general implications rest on the arguments above.

## Next and open
- Next uncompleted obligation: [AR] cube-exclusion compression consequence around line 2867 onward, deriving the precise uniform obstruction from the earlier cube separation and now checked insertion/limit premises. Check scaling and quantifier order; then the modular-flat dimension induction.
- Field-extension descent in [ET] 239–271 is not audited here and should not be assumed if needed subsequently. General [36] Theorems 3.10–3.11, packet law (4.108), downstream BSD and any newer proof claims remain unverified; no decisive global gap or independent BSD solution established. No professor decision is needed.
