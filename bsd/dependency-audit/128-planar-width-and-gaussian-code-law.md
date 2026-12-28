# 128 — Planar mean-width normalization and the Gaussian subgroup-code law

2026-12-27 Central. Continuation of 127, initial main 91eedd48d078cc33e58debc02c57bb3bbe131eae. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), current log (4556478d69e1e31939e1cd683cf12544851456f3), audit 127 (b103a750ce473f9aa42cda12adbe5301d0239a6d) and comparators 014, 025, 107, 113, 126. Audit 107 proved the parity-network cut count conditional on the Gaussian law, not the law itself. Uploaded BSD PDF hash checked anew: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, pp.11–12 reference [66,67]. No changes to established historical baseline.

## 1. Dependencies and exact scope

All new candidate sources pinned at openai/math 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [ET] Euclidean geometry in the asymptotic spectrum of tensors, November 24 2026, [ew.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex), blob d01621a9ee40b50e75f67fb29fc972f6affb6eda, 12–36 homogenization, 47–115 Proposition 5.2 copying, 161–248 Theorem 5.3 width, 251–283 triangle-density lemma.
- [AR] Arithmetic tensor geometry, December 11 2026 repository version, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6, 639–791 ordinary axioms and readable label corollary, 793–885 flat diagonal law, 7023–7042 Theorem A.1 Gaussian cut formula, 7060–7180 extrusion, 7191–7368 digits, chambers, projection order and cut identity.
- [AH] Adelic comparison for tensors and Hodge filtrations, December 11 2026, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex), blob c9f3e651efefe398c041b98ee0825b394d040f81, Aplane 751–834, Aheight 846–858, A7 1503–1653, A8 1683–1754. A7 uses width-normalized ordinary sums; the explicit Gaussian subgroup-code invocation is A8 1724–1754, not A7. This audit does not reconstruct Aenvelope's gradient step.

Independent historical references checked: F.A. Behrend, *On sets of integers which contain no three terms in arithmetical progression*, PNAS 32 (1946), 331–332, [original PDF](https://pmc.ncbi.nlm.nih.gov/articles/instance/1078964/pdf/pnas01693-0039.pdf), gives progression-free sets of size N exp(-O(sqrt(log N))) used for the three-wire restriction. F. Bach, *Learning with Submodular Functions*, Foundations and Trends in Machine Learning 6 (2013), 145–373, Definition 3.1 equations (3.1–3.3), [publisher DOI](https://doi.org/10.1561/2200000039), [public manuscript](https://www.cse.iitb.ac.in/~cs709/notes/readingAssignment/learningWithSubmodularFunctions.pdf); threshold integral identity rederived below. G.D. Forney Jr. and M.D. Trott, IEEE Trans. IT 50 (2004), [arXiv:cs/0408038](https://arxiv.org/abs/cs/0408038), Thms 5.1–5.2 and preceding state quotient, finite projection identity directly derived below. These historical tools do not imply candidate spectral existence.

Assume an ordinary compatible spectral system H over an arbitrary field F on a **whole Euclidean plane (or line)**, wire lengths equal Euclidean distances, restriction monotonicity, log-product additivity and normalized direct sums on each finite set. Use binary logarithms, delta(S)=H(D_S(2)); the direct-sum rule and continuity from 014, joint convexity of placement (014 conditional), extension to an algebraic closure preserving finitely many evaluations (113 ordinary comparison) and homogeneous limit stability (126). No modular comparison on algebraic closures is presumed. These are prerequisites, not a construction of the plane; AH's modular plane comes conditionally from AR Thm 5.8 and Acomparison. We reconstruct mean width, including an alternative planar derivation avoiding triangle-support density, then the subgroup-code law on that plane. Neither general d-dimensional density nor arbitrary non-code cut formulas are needed by AH.

## 2. Incremental copy lemma with finite overhead

Let a tensor carry a common q-valued basis label h at r existing sites I; append h at z, giving T'. q=1 is trivial; r=1 uses a wire. For r>=2 work over the algebraic closure at the finite placement, preserving prices on ground-field tensors as in 113. Set h,g,v_1,...,v_r in {0,...,q-1}. From a common label of length L=2r(q-1)+1 shared at I union {z}, generate independent v_j at each old site and g at z with polynomial weights
    e_1=q-1-h+(r-1)v_1,
    e_j=q-1-v_j (2<=j<=r), e_z=g.
All exponents nonnegative, total degree <=2r(q-1). Take coefficient r(q-1) by L distinct field evaluations and the interpolating weights, one common evaluation index at every site. This restriction selects g=h+sum_(j>=2)v_j-(r-1)v_1 exactly as an integer equality, independent of field characteristic. Coefficients are exactly one on the selected support and zero otherwise.

On that support the sum of local integer exponents
    g^2-h^2+2(r-1)hv_1-2h sum_(j>=2)v_j
is (g-h)^2. Multiply locally by the corresponding Laurent powers of a parameter, specialize at zero; this retains g=h. Then the sum of local exponents sum_(j>=2)v_j^2-(r-1)v_1^2 equals sum_(j>=2)(v_j-v_1)^2, retaining all v_j equal. Coefficients are polynomial in the parameter on the surviving support at each stage; negative exponents on individual maps do not invalidate the limit. Explicit justification of specialization: for a polynomial tensor U(t) of degree b, if H(U(t))<=M for every nonzero t, then U(0)^n is the constant coefficient of U(t)^n, a linear combination of bn+1 nonzero evaluations. Ordinary sum bound gives H(U(0))<=M+delta(S)log(bn+1)/n; send n to infinity at fixed degree b and finite S. All intermediate tensors are over the extension; the final tensor T' times D_I(q) is over F. The output has each allowed v assignment once, independent of original h and other legs, hence
    H(T')+delta(I)log q <= H(T)+delta(I union {z})log L.
Applying the same construction to the m-fold product with q^m labels and dividing by m gives exact copy bound
    H(T')-H(T) <= (delta(I union {z})-delta(I)) log q.
Finite m error bounded by delta(I union {z})log(2r)/m, since 2r(q^m-1)+1<=2r q^m. The polynomial specialization limit is taken for each fixed m first; no uniform degree claim. For multiple new sites telescope. Applying to a binary diagonal on A whose readable subset is A intersect B gives intersecting-set submodularity delta(A union B)+delta(A intersect B)<=delta(A)+delta(B). This reproduces ET 5.2 rather than assuming its conclusion.

## 3. Exact planar width, alternative to triangle-density

Convexity with one added leg and the reverse local projection show that adding sites inside the convex hull of a finite set does not change delta. Hence write delta(K) for a polytope. Common translation invariance follows by joint convexity and a translation-independent transport upper bound (126). First work with a homogeneous system (can obtain it by rescaled limit as below). For vertex pairs (a_i,b_j), a binary diagonal with one leg per pair at a_i has value delta(K), at b_j value delta(L), and midpoint value delta((K+L)/2). Joint convexity gives Minkowski subadditivity delta(K+L)<=delta(K)+delta(L).

For S vertices of K, adjoin S+jv in sequence j=1,...,m; intersecting submodularity with the preceding adjacent pair gives
    m||v|| <= delta(K+[0,mv]) <= delta(K)+m(delta(K+[0,v])-delta(K)).
The lower bound uses two copies of a fixed point. Divide by m and use Minkowski subadditivity: segment addition increases delta by exactly ||v||. Degenerate triangles follow. For nondegenerate triangle T, three dimension-n wires supply a shared diagonal of size >=floor(n/3)|B|, B a progression-free subset of [1,floor(n/3)] of size n^(1-o(1)). To check: retain local pairs (i,j),(j,k),(i,k) with j-i in B, k-j in B, k-i in 2B; progression-freeness forces equal differences. A pair determines the entire valid triple and the retained triples are distinct basis labels; at least floor(n/3)|B| arise by taking initial index <=floor(n/3). Thus 2 delta(T)<=perimeter(T), by ordinary monotonicity, division by log n and Behrend's asymptotic. No field division; restriction uses coordinate filters.

Let W(K)=sqrt(2pi) E h_K(g). It is additive under Minkowski sums and equals half the boundary length for planar polygons: each projected boundary has variation twice the range, the oriented edges give absolute projected contributions and E|g·e|=sqrt(2/pi)||e||. T+(-T) is the zonotope sum of its three oriented edge segments, because the subset sums are zero and the six pairwise vertex differences; their convex hull is the difference body. Therefore
    delta(K)+2W(T)=delta(K+T+(-T))
       <=delta(K+T)+W(T)<=delta(K)+2W(T).
This gives exact triangle addition and in particular delta(T)=W(T).

New planar alternative (no density theorem): triangulate a convex polygon P with a fan from one vertex, triangles T_i and internal segments D_j. If a polygon is split into two convex polygons A,B along a common segment D, then h_A+h_B=h_(A union B)+h_D pointwise. For any direction, choose maximizing points in A and B; their joining segment crosses D, and its intersection has projection at least min(h_A,h_B); the opposite inequality follows by containment. Hence the fan triangulation implies the exact Minkowski identity
    P+sum_j D_j = sum_i T_i
by equality of support functions. Segment and triangle addition now give
    delta(P)+sum_j length(D_j)=sum_i W(T_i).
The same identity for W implies delta(P)=W(P). All lower-dimensional cases are a point or segment. This avoids the ET triangle-density and Hausdorff limiting argument in the required planar setting.

For a nonhomogeneous original compatible system on the whole plane, rescale placements by t and divide prices by t. For any fixed tensor the quotient is nondecreasing in t by convexity from the collapsed placement and uniformly bounded by wire transport. Both endpoint limits t down to 0 and t up to infinity exist and are homogeneous by substitution; for every nontrivial finite placement the rescaled diagonal stays between diameter and tree length, so normalization gives a compatible spectral system in both limits (same proof as 126, with the other endpoint treated by monotonicity). Thus delta(tP)/t has W(P) at both endpoint limits and at t=1. Consequently *every* compatible ordinary planar system (including the ordinary part of AH's hypothesized modular plane) has exactly this normalization, not just some homogeneous replacement. For q dimensions compare powers of q to powers of two: H(D_S(q))=delta(S) log q. Natural-log prices used in AH are obtained by multiplying binary H by ln 2.

## 4. Code extrusion on a whole plane

Assume C<=prod_j A_j is a subgroup of a finite product of abelian groups, with tensor T_C=sum_(c in C) tensor_j e_(c_j), all coefficients one. Let x_j the placements, V a finite set of displacements; T_C^V denotes a code with each c_j copied at x_j+V. All labels kept distinct at coincident sites. Put m=|C|; m=1 has zero price and is trivial. Show for any v
    H(T_C^{ {0,v} }(x))=H_C(x)+||v|| log m.
For the upper bound use convexity and translation: a placement X+Y is the convex combination of nX/(n-1) and nY with weights (n-1)/n,1/n; continuity at X bounds H(X+Y)<=H(X)+limsup H(nY)/n. Here X has both copies at each x_j (local duplication), Y places two full codewords at 0,v (a wire of dimension m). v=0 trivial.

For reverse bound chain N independently labeled copies of the extruded tensor shifted by iv (0<=i<N). At each interior matching site take the symbolwise difference d_i=c_i-c_(i-1); gather first and last codeword at 0,Nv by wires of total cost at most 2 sum_j ||x_j|| log|A_j|. Restrict the gathered word to its C basis with local inverse. The map from C^N to (c_0,d_1,...,d_(N-1)) in C^N is bijective, so no multiplicity appears. End matrix conditional on all differences is translation P_(sum d_i), whose matrices commute and are invertible. Over the algebraic closure commuting matrices are simultaneously triangularizable: choose a common eigenvector by recursively taking invariant eigenspaces for the finite family, then induct on the common invariant quotient. Conjugate upper-triangular matrices by diagonal(t^(m-1),...,1); the (i,j) entry gets t^(j-i), and specialization retains exactly the diagonal. This is an ordinary local basis change and polynomial degeneration as in §2, not a modular map. Diagonal entries are nonzero and multiply as group characters because P_a P_b=P_(a+b). Character repetitions in positive characteristic are harmless (triangularization, not diagonalization, is used).

The end labels now share ell in a set of m indices and the coefficient is prod_i chi_ell(d_i). To remove it, copy this label from {0,Nv} to all interior symbol sites; the hull is contained in [0,Nv]+conv({0} union {x_j}), so the incremental cost <=W(conv({0} union {x_j}))*log m, independent of N. Each character on C extends to the ambient finite abelian group: when adjoining an element a of order h modulo the subgroup, choose an h-th root of chi(ha) in the algebraically closed field's multiplicative group and define the extension; the relation ensures well-definedness. Iterate over generators; factor the resulting character by the ambient coordinate groups. Multiplying by inverse factors locally and discarding the temporary label registers removes all phases; no zero coefficient and no multiplicity. Output is a size-m wire across Nv times N-1 independent original code tensors on their translated placements. Return to F on these ground-field tensors. Hence
    N||v||log m+(N-1)H_C(x) <= N H(T_C^{ {0,v} }) + B,
    B=2 sum_j ||x_j||log|A_j|+W(conv({0} union {x_j}))log m.
Dividing gives a finite error (B+H_C(x))/N and the lower bound in the limit. Repeated segment extrusion applies to duplicated-code subgroups still of size m. For zonotope Z=sum_i[0,v_i], after duplication at all endpoint sums, remove redundant copies and restore them from the vertices at zero cost by §2 and equal convex hulls. Thus H(T_C^{V(Z)})=H_C(x)+W(Z)log m. Translation of Z does not change prices.

## 5. Projection order and explicit planar chamber error

Fix an order of symbols. Let f(S)=log|pi_S C|. After a feasible prefix S, possible symbols at j are a coset of K_j=pi_j ker(pi_S|_C). Cosets are disjoint or equal, all with size m_j=|pi_(S union j) C|/|pi_S C|. Choose a bijection from each coset to a fixed alphabet of size m_j, independent of prefix; the symbol itself determines its label in its own coset. This digit is thus readable from a single site and the prefix digits uniquely decode the prefix symbols. All digit strings occur exactly once by extension of each feasible prefix. For a Gaussian g order coordinates by decreasing u_j=g·x_j, use fixed tie-breaking and let a_j(g)=log m_j; sum a_j=f(J).

Form a centrally symmetric zonotope Z=sum_l[-n_l,n_l] with nonzero normals to hyperplanes u_i=u_j for distinct positions plus coordinate normals; choose one per distinct hyperplane. Chambers have distinct vertices v obtained by choosing maximizing endpoints: on the interior of a chamber any other sign pattern gives a strict support loss. Dilate the zonotope (equivalently normals) to ensure h_Z(g)>max_j|u_j| for g!=0. For a label available at p+tV and sent to (t+1)v+Q (Q a finite nonempty set), the copy increment per bit is bounded by
    D_(v,t)=sqrt(2pi) E [t(g·v-h_Z(g))+g·(v-p)+h_Q(g)]_+.
On chamber Gamma_v it equals sqrt(2pi) times the indicated expected positive residual restricted to that chamber; outside it tends to zero. Here is a quantitative planar bound rather than relying only on dominated convergence. Put L=max_(q in Q)||v-p+q||, b_l=||n_l||>0. On another chamber there exists an oppositely signed segment l, so h_Z(g)-g·v>=2|g·n_l|. If the positive part survives, writing g=R u with unit u gives |u·n_l|<=L/(2t). The probability for a uniform direction u is (2/pi)arcsin(min(1,L/(2t b_l)))<=min(1,L/(2t b_l)); use independence of R and E R=sqrt(pi/2). Thus the nonnegative remainder after subtracting the on-chamber integral is at most
    pi L sum_l min(1,L/(2t b_l)).
This is O(1/t) for each fixed configuration, not a uniform rate over unbounded placements or vanishing normals. If L=0 the remainder is zero. Chamber walls have Gaussian measure zero (coincident original sites use fixed order and no hyperplane).

Gather: start with T_C copied at tV, price H_C(x)+tW(Z)f(J). For each vertex and order there, create the appropriate digits separately at each source using single-symbol maps, copy them to (t+1)v and decode the word. Erase all temporary registers: the output is a shared C-label on (t+1)V, each word once, hence
    (t+1)W(Z)f(J) <= H_C(x)+tW(Z)f(J)+sum_(v,j) a_j^v D_(v,t)(x_j,{0}).
The source labels remain available while copying other digits. In the chamber limit the residual is h_Z(g)-u_j>=0; cancellation of width terms gives H_C(x)>=sqrt(2pi) E sum_j a_j(g)u_j.

Distribute: start with the shared C-label on tV. For each v, compute digits in that order, send digit j to all subsequent positions including j, Q_(v,j)={x_j and later positions}. Each target receives its prefix, hence decodes its required symbol. Local maps handle coincident positions with independent registers; removing scratch gives T_C on (t+1)V with each word once. Now
    H_C(x)+(t+1)W(Z)f(J) <= tW(Z)f(J)+sum_(v,j) a_j^v D_(v,t)(0,Q_(v,j)).
In that chamber h_Q(g)=u_j; width cancels and gives H_C(x)<=sqrt(2pi) E sum_j a_j(g)u_j. The explicit finite-t errors on both sides are bounded by summing the above remainder times a_j^v; no directional interchange of unbounded signed integrals. This reconstructs the projection-order formula for the needed plane.

For fixed g, let S_s={j:u_j>s}. Summation of the step function with levels f(S_s) gives
    sum_j a_j u_j = f(J)min_j u_j + integral_(min u)^(max u) f(S_s) ds.
Apply to -g and change s to -s, using symmetry; away from the finitely many projected levels the opposite cut is complementary. The two endpoint contributions combine into -f(J) times interval length. Hence the Gaussian law
    H_C(x)=sqrt(2pi)/2 E integral_R [f(S_s)+f(J\S_s)-f(J)] ds.
Tied heights have zero intervals, so fixed tie ordering changes no term. For each cut, rows indexed by pi_S C have column supports cosets of pi_(J\S) ker(pi_S|_C), all disjoint or equal and all of size |C|/|pi_S C|. Distinct rows partition into identical-or-disjoint nonzero all-ones blocks, which each have rank one over every field. Number of blocks equals |pi_S C| |pi_(J\S) C|/|C|, precisely making the integrand log rank. Affine translation permutes coordinate bases. This establishes the planar instance of AR Theorem A.1 conditional only on the whole ordinary spectral system and explicit axioms/convexity/field-extension inputs above, not arbitrary tensor formulas.

## 6. Downstream boundary, tests and next task

AH A8 1724–1754 uses exactly this planar subgroup-code identity on its parity-check network (107 proves rank count). Its natural-log prefactor sqrt(pi/2) equals sqrt(2pi)/2; Gaussian integration of the copies straddling a cut equals W(S) per bit. Hence the geometric-value preservation step in 107 no longer requires the Gaussian law as a separate unexplained theorem, conditional on an actual compatible planar system. The geometric normalization required in A7 also follows. No implication here constructs the modular plane, proves the uniform accelerator, establishes Aheight outright, or supplies the A7 joint local maximizer.

Small exact checks performed below. Only toy integer polynomials, convex hulls and finite abelian groups; no cryptographic targets, no kernel certification. The finite tests corroborate the identities, not arbitrary spectral system existence. The fan test uses fixed PRNG seed for integer configurations, no floating point. Nonbinary tests cover distinct subgroups of (Z/4)^3 generated by at most two elements; do not confuse this alphabet with a coefficient field.

```python
from itertools import product, permutations
from collections import defaultdict
# polynomial coefficient filter and two integer quadratic filters
n=0
for r in (2,3,4):
    for q in (2,3,4):
        for h,g in product(range(q),repeat=2):
            mult=0
            for v in product(range(q),repeat=r):
                exponent=q-1-h+(r-1)*v[0]+sum(q-1-a for a in v[1:])+g
                if exponent != r*(q-1): continue
                cross=g*g+h*h-2*h*h+2*h*(r-1)*v[0]-2*h*sum(v[1:])
                second=sum(a*a for a in v[1:])-(r-1)*v[0]*v[0]
                assert cross==(g-h)**2
                if cross==0:
                    assert second==sum((a-v[0])**2 for a in v[1:])
                    if second==0: mult+=1
                n+=1
            assert mult==(q if g==h else 0)
# convex hull and exact fan triangulation support identities
def hull(pts):
    pts=sorted(set(pts))
    def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def half(pts):
        h=[]
        for p in pts:
            while len(h)>1 and cross(h[-2],h[-1],p)<=0: h.pop()
            h.append(p)
        return h
    return half(pts)[:-1]+half(pts[::-1])[:-1]
def h(P,g): return max(sum(a*b for a,b in zip(p,g)) for p in P)
from random import Random
rng=Random(128); geom=0
for _ in range(150):
    P=hull([(rng.randrange(-6,7),rng.randrange(-6,7)) for _ in range(12)])
    if len(P)<3: continue
    T=[(P[0],P[i],P[i+1]) for i in range(1,len(P)-1)]
    D=[(P[0],P[i]) for i in range(2,len(P)-1)]
    for g in product(range(-4,5),repeat=2):
        assert h(P,g)+sum(h(d,g) for d in D)==sum(h(t,g) for t in T)
        geom+=1
# Nonbinary and non-field alphabet: all distinct two-generator subgroups of Z/4^3.
A=list(product(range(4),repeat=3)); codes=set()
for a,b in product(A,repeat=2):
    codes.add(frozenset(tuple((i*x+j*y)%4 for x,y in zip(a,b)) for i,j in product(range(4),repeat=2)))
digits=0; cuts=0; layer=0
for C in codes:
    def proj(S): return {tuple(c[j] for j in S) for c in C}
    for order in permutations(range(3)):
        functions=[]; alph=[]
        for k,j in enumerate(order):
            rows=defaultdict(set)
            for c in C: rows[tuple(c[l] for l in order[:k])].add(c[j])
            distinct=set(map(frozenset,rows.values()))
            m=len(next(iter(distinct)))
            assert all(len(s)==m for s in distinct)
            assert sum(map(len,distinct))==len(set().union(*distinct))
            lab={a:i for s in distinct for i,a in enumerate(sorted(s))}
            functions.append(lab); alph.append(range(m))
        assert {tuple(f[c[j]] for f,j in zip(functions,order)) for c in C}==set(product(*alph))
        digits+=1
    for mask in range(8):
        S=[j for j in range(3) if mask>>j&1]; R=[j for j in range(3) if j not in S]
        rows=defaultdict(set)
        for c in C: rows[tuple(c[j] for j in S)].add(tuple(c[j] for j in R))
        distinct=set(map(frozenset,rows.values()))
        assert sum(map(len,distinct))==len(proj(R))
        assert len(distinct)*len(C)==len(proj(S))*len(proj(R))
        cuts+=1
    # finite integer chain/difference bijection (n=2)
    assert len({(a,tuple((y-x)%4 for x,y in zip(a,b))) for a,b in product(C,repeat=2)})==len(C)**2
    layer+=1
print('quadratic support cases',n,'fan support checks',geom,'codes',len(codes),'digit bijections',digits,'cut identities',cuts,'chain checks',layer)

```
Output: quadratic support cases 667; fan support checks 12150; codes 113; digit bijections 678; cut identities 904; chain checks 113. All assertions passed, zero rounding. The local multiplicity test also checks q outputs for each g=h and zero for g!=h.

Next: AH A7 1503–1653, prove the all-place envelope's short-decomposition and mixed-product gradient lemma, including fixed width w, scaling of r(T^n) along varying rational rays, Lipschitz lower projection bound, differentiability and compact maximizing extension; compare 010 and 107 before revisiting A8/A9. AR seed existence, AH A.1, SA, ERH and BSD independently unestablished. No decisive global gap proved; no professor decision needed.
