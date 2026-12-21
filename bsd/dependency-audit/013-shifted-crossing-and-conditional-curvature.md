# Checkpoint 013 — shifted fermionic crossing, norm rigidity, conditional curvature
Date: 2026-12-21 (America/Chicago). Continuation of audit 012. Pure mathematics only.

## Provenance
Read repository charter, current Dec 21 log and audit 012 first. Uploaded BSD PDF SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
Candidate [ET], Euclidean geometry in the asymptotic spectrum of tensors (Nov 24 2026), pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build . Re-fetched curvature.tex (blob 9269654e26f361ff7b130ae3adcc8007db719a04), lines 21–38 theorem, 94–168 norm rigidity, 170–220 midpoint/curvature; crossing-appendix.tex (blob 188af506e2a3abde8732967a0a6f69ea22e77970), lines 1–175 entire shifted-crossing construction. References.bib blob 587442cc4a212325f9bdbf8f6fd123807522e683.
Recovered cited candidate Khoruzhii, Crossing Decomposition for Subquadratic Noncommutative Circuits, https://lemmata.iol.berlin/crossing-decomposition , v1 Nov 2 2026; public page now indicates last revision Nov 27 2026 (later than [ET]'s Nov 24 date). Section 3 is a finite exterior-algebra construction. Do not silently identify that version with the Nov 4 revision cited in [ET], or assume its unrelated complexity claims as premises. This audit reconstructs the pinned [ET] appendix itself.
Classical pre-Dec-19 baseline (retrieved 2026-12-21): Kac–Wang, Vertex operator superalgebras and their representations, 1994, pp. 161–191, preprint Dec 1993 https://arxiv.org/abs/hep-th/9312065 (free-fermion background, not a theorem about spectral geometry); Bridson–Haefliger, Metric Spaces of Non-Positive Curvature (1999), I.4.4, p.48, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf (Jordan–von Neumann parallelogram criterion) and II.1 midpoints as in audit 011. The Clifford identity, normal-order signs, Cauchy–Binet and the partition-function estimate below are reconstructed directly. All newer candidate statements, even those dated before the cutoff, remain separate from this established baseline.

## 1. The shifted-field identity (integral)
[ET] crossing-appendix.tex 6–95. Let exterior algebra over Z have generators indexed i>=0, ordered basis states finite sets I. Use c_i=left multiplication, a_i=signed deletion. As in audit 012, a_i c_j+c_j a_i=delta_ij I, other pairs anticommute. Give basis state energy h(I)=sum_(i in I)(i+1/2); finite number of states at each bounded energy. Define psi(z)=sum_(r>=0)(c_r z^r+a_r z^(-r-1)), psi_i=divided derivative of order i, Y_I=normal ordered product of psi_i in increasing i. Normal-ordering moves creations left with permutation sign, without contracting within the block. Divided derivative coefficient binom(b,i) is integral also for negative b, using binom(-r,i)=(-1)^i binom(r+i-1,i). Each monomial of Y_I with exponent b has energy shift b+h(I): a creation contributes +r+1/2, a deletion -r-1/2, and the corresponding powers after differentiation are r-i and -r-1-i respectively.

Fix nonempty I,J of equal cardinality m, h=h(I), h'=h(J), L=h+h'-1 a nonnegative integer. The scalar contribution when moving a deletion field of derivative order i past a creation field of order j is the w/z expansion of
  K_ij=(-1)^i binom(i+j,i)/(z-w)^(i+j+1).
This follows by applying the two divided derivatives to sum_(r>=0) z^(-r-1)w^r=1/(z-w) as a Laurent expansion; differentiating formally preserves the binomial identity. Repeated use of a c=delta-c a yields the partial matching expansion: for each crossing pair choose scalar contraction or signed interchange; unmatched fields finish in normal order. This can be justified by induction moving the next deletion across the creation list: contraction removes the two symbols, interchange retains both with a minus sign. Therefore only disjoint pairs occur and each matching appears once. Its sign equals the permutation listing the matched pairs first (first-block member before second-block member), then unmatched fields in original order; moving a completed pair past any other field has even parity. In reversed product, compare with this same order. Swapping blocks contributes (-1)^(m*m), reversing the two elements of each paired block contributes -1, and the kernel with reversed derivative orders/arguments is -K_ij because (-1)^j/(w-z)^(i+j+1)=(-1)^(i+1)/(z-w)^(i+j+1). These last two signs cancel. The two normally ordered unmatched products thus have the same coefficients and the rational kernels differ only by expansion convention.

For a matching of k pairs, total pole order is sum matched(i+j+1). It is <=h+h'-(m-k), since each unmatched field contributes i+1/2>=1/2. If k<m, the order is <=L; multiplication by (z-w)^L makes the two rational expansions identical polynomials. For complete matchings pole order is L+1 exactly; the interleaving sign is (-1)^(m(m-1)/2), summing permutations produces the determinant, and derivative signs multiply to (-1)^sum I. The two formal expansions of 1/(z-w) have difference sum_(s in Z) z^(-s-1)w^s, since the reverse expansion is -sum_(r>=0) w^(-r-1)z^r. Hence the identity is
  (z-w)^L [Y_I(z)Y_J(w)-(-1)^(m*m)Y_J(w)Y_I(z)]
   = C_IJ sum_(s in Z) z^(-s-1)w^s Id,
  C_IJ=(-1)^[m(m-1)/2+sum I] det[binom(i+j,i)].
This derivation is over Z; characteristic two simply reduces signs and coefficients, no division by a factorial in the coefficient ring. Equal cardinality is used; no claim for arbitrary unequal blocks.

Formal-series justification, not an unrestricted product of infinite long series: for a fixed input beta, output alpha, and monomial z^b w^b', the intermediate state in the first product has exactly h(beta)+b'+h', in reverse h(beta)+b+h. Only finitely many states at those energies (empty if negative). Each normally ordered word from a fixed input to a fixed output can delete only input modes and create only output modes, so each such matrix coefficient uses a finite Laurent polynomial even with two variables. For partial matchings, first kernel expansions are bounded coefficientwise by the prescribed w-power after subtracting one of these finitely many unmatched monomials: a nonzero differentiated creation term has r-j>=0, so each contracted r is bounded by that prescribed total plus the fixed derivative order. Reverse expansion uses the analogous z-power. Thus cutoff beyond these finitely many modes yields identical coefficients, and multiplying the fixed polynomial changes only a finite set of monomials. No interchange of divergent numerical sums. Code below independently verifies selected coefficients by finite normal-ordered operator application, not by inserting the closed-form identity.

## 2. Energy-bounded factorizations and a unimodular Gram block
[ET] appendix 97–141. For all nonempty I,J of energy <=H, fixed cardinality and energies h,h', and alpha,beta of energy <=E, extract [z^(-s-1)w^s] after multipliers z^(L-a)w^a. First product applies Y_J coefficient s-a to beta reaching energy <=E+h'+s-a<=E+H+s. Reverse product applies Y_I coefficient -s-1-L+a reaching energy <=E-s-h'+a<=E+H-s. Each scalar coefficient of resulting product is a sum over a=0,...,L and intermediate state of an integer left factor times integer right factor. In the first case the row sites are (I,alpha) and column (J,beta); in reverse (I,beta) and (J,alpha). Multiplier coefficients (-1)^a binom(L,a) and block sign can be absorbed into one factor. Thus factorization sizes are at most (L+1)D(E+H±s) for this block, with D(K)=# basis states energy<=K and D(K)=0 for K<0. Both orders have the same total energy shift zero for target coefficient, but rank factorization is across different cuts; do not mistake a bound on one cut for a bound on the other.

There are at most (floor(2H)+1)^3 possible triples (m,2h,2h'), and L+1<=2H. Sum their zero-extended terms by concatenating factor indices (all integer); use zero target blocks for unequal m. This gives target C⊗I_D(E) and the two respective size bounds <=(floor(2H)+1)^4 D(E+H±s).
For fixed m let E_m be the increasing m-subsets of nonnegative modes with energy<=H. The univariate lower-triangular Pascal matrix P_ij=binom(i,j) has PP^T entry binom(i+j,i) by Vandermonde. Its minor on row I and column K vanishes unless K_r<=I_r componentwise: otherwise the first r rows have only r-1 columns with possible nonzero entries, so every determinant permutation includes a zero. The energy downset E_m contains any such K when I in E_m. Cauchy–Binet thus restricts without losing terms, giving unsigned C_m=P^[m](P^[m])^T. Lexicographic order on E_m makes P^[m] lower unit triangular: componentwise domination implies lexicographic domination and identical sets yield triangular determinant one. Hence det unsigned C_m=1; row signs only change determinant sign, so det signed C_m=±1. Invert each block over Z (e.g. adjugate); together remove C at I terminal without increasing either factorization rank. This is exactly an identity wire of dimension D(H)-1, tensor a wire of dimension D(E). Code checks 25 small unsigned Gram determinants by Bareiss elimination, independent of the full asymptotic theorem.

## 3. State-count growth with explicit remainder
[ET] appendix 143–174. Natural log in this section. Let A=integral_0^infty ln(1+exp(-x)) dx>0. The sum of absolute integrals of the power series terms is sum 1/j^2<infty, giving A=sum (-1)^(j-1)/j^2=pi^2/12, though the numerical value cancels in the construction. For lambda>0, partition Z(lambda)=prod_(i>=0)(1+exp(-lambda(i+1/2))) converges. If f is integrable with integrable derivative, comparison of lambda f(lambda(i+1/2)) with its integral on each interval yields absolute error <=lambda integral |f'|. Apply to ln(1+exp(-x)), monotone with total variation ln 2, to obtain ln Z=A/lambda+O(1). The probability measure on finite subsets with weights exp(-lambda h)/Z is the independent Bernoulli occupation measure, since sum of occupation probabilities is finite. Its mean energy equals lambda^-1 sum f1(lambda(i+1/2)), f1=x/(exp x+1); integral f1=A by integration by parts, and f1 has bounded variation. Mean=A/lambda^2+O(lambda^-1). Variance <=sum (i+1/2)^2 exp(-lambda(i+1/2))=O(lambda^-3), by the same Riemann bound or geometric series.
Upper bound D(H)<=exp(lambda H) Z, take lambda=sqrt(A/H) to yield ln D(H)<=2 sqrt(AH)+O(1). For lower bound take epsilon=H^(-1/8) (H sufficiently large) and lambda=sqrt(A/((1-epsilon)H)). Mean differs from (1-epsilon)H by O(sqrt H), much less than epsilon H. Chebyshev gives probability 1-O(H^(-1/4)) on [(1-2epsilon)H,H] since variance O(H^(3/2)) and squared half-width order H^(7/4). Each state there has probability <=exp[-lambda(1-2epsilon)H]/Z, so D(H)>=(1-O(H^(-1/4)))Z exp(lambda(1-2epsilon)H). Combining bounds yields
  ln D(H)=2 sqrt(AH)+O(H^(3/8)),
or log_2 D(H)=c sqrt H+O(H^(3/8)), c=2 sqrt A/ln2. This is an explicit subleading bound using only elementary integration and concentration, not a sharp partition asymptotic. D(H)-1 has same logarithmic estimate.
For fixed t,u>0, -S<delta<S where S=t²+u², take H=(nt/c)^2, E=(nu/c)^2, s=floor(delta n²/c²). Then each E+H±s=(S±delta)n²/c²+O(1)>0 eventually. The two exact integer factorization sizes are <=2^[n sqrt(S±delta)+O(n^(3/4)+log n)]; log2 d_X=nt+O(n^(3/4)), log2 d_Y=nu+O(n^(3/4)). Rounding s causes O(1/n) in the square-root term for fixed strict delta. Constants may depend on t,u,delta, no uniform bound at S±delta=0. Thus reconstruct the shifted-crossing theorem with a quantitative o(n) error, working over Z before any base-field reduction. This is a standalone finite/asymptotic tensor identity, not a complexity or security claim.

## 4. Norm rigidity conditional on spectral wire realizations
[ET] curvature.tex 94–168. Let the normed plane have each finite subset of some nonempty open set realizable, up to a positive common scale, by the spectral metric with multiplicative/restriction-monotone ordinary spectral point F and F(E_ab(q))=q^d(a,b), and ordinary sum bounded by sum of F-values (fold a direct sum at each party). Translation/dilation moves each finite test into the open set, so arbitrary finite configurations are realizable up to scale. No modular spectrum or existence in all dimensions is assumed here.
Let x,y be smooth unit vectors of the norm; f,g their derivatives/norming functionals of dual norm one. If A_+²+A_-²>2S for A_±=||tf±ug||_* and S=t²+u² then both A_± positive since each <=t+u<=sqrt(2S). Choose delta in the nonempty interval (S-A_-²,A_+²-S) contained in [-S,S], strictly inside. Let z_± be dual maximizing unit vectors, so (tf±ug)(z_±)=A_±. Simultaneously realize four terminal locations ±x,±y and both pairs of auxiliary sites ±epsilon z_±. The two cut factorizations from sections 1–3 give a local restriction of four outer wires and one internal wire, hence after dividing log2 F by 2n times the common metric scale, upper bounds
  t||x-epsilon z_+||+u||y-epsilon z_+||+epsilon sqrt(S+delta)+o(1),
  t||x-epsilon z_-||+u||-y-epsilon z_-||+epsilon sqrt(S-delta)+o(1).
Different placements of the two centers are allowed within the *same* realization. Smoothness gives t+u-epsilon[A_±-sqrt(S±delta)]+o(epsilon); each loss strictly positive. Fix epsilon before large n, then spectral realization independent of n. Original two wires have limiting normalized log t+u. The ordinary sum rule adds at most log2 2 before normalization, tending to zero. Contradiction proves ||tf+ug||_*²+||tf-ug||_*²<=2S.
Extend to all dual unit-ball elements: norm is differentiable on a dense subset by convexity/Lipschitz differentiability in finite dimensions; smooth vectors can be radially normalized. For any unit v, smooth v_j->v gives derivative f_j(v)>=1-||v_j-v||, tending to one; all derivatives in dual ball, so their closed convex hull has support function exactly that of ball and is equal to it (finite-dimensional separation). The left side is jointly convex/continuous in f,g, thus inequality extends to all such pairs. Put t=||a||_*, u=||b||_* and rescale a,b (zero vector case immediate) to get parallelogram <=. Substitution (a+b,a-b) yields reverse inequality by homogeneity. Jordan–von Neumann then gives inner-product dual norm; in finite dimensions primal duality gives inner-product norm. This proves the norm-rigidity implication under stated spectral premises.

Example showing why Busemann convexity alone is not sufficient: the strictly convex norm ||(x,y)||_4 has unique linear geodesics with convex distances, yet for e1,e2 the sum of squared diagonal lengths is 2 sqrt(2), not 4. Thus no conclusion of Hilbert structure follows from geodesic convexity without an additional condition such as the proved crossing restriction. Not a counterexample to the spectral theorem.

## 5. Conditional metric upgrade
[ET] curvature.tex 186–220. Under the stated ordinary spectral extension/limit hypotheses (geodesic convexity, uniqueness and stability under rescaling/pointed ultralimits with tensor values) one can reconstruct the metric part without any modular-flats hypothesis.
Suppose a(r),b(r) geodesics from o satisfy d(a(r),b(r))=cr for all r in their common interval. Define H(u,v) as the point on [a(u+v),b(u+v)] at fraction v/(u+v), H(0,0)=o. If w interpolates two image points, Busemann convexity against a and b bounds its distances from corresponding a(u+v),b(u+v) by cv and cu. Their sum equals geodesic endpoint distance, so equality and uniqueness put w at H(u,v), with affine parametrization. When c=0 this reduces to one ray. For interior points p,q, choose s in (0,1) close to one so q=(1-s)p+sz with z inside the convex parameter region. For small h, q+hv=(1-s)(p+hv/(1-s))+sz. Busemann convexity bounds the geodesic speed at q in direction v by that at p. Swap p,q to obtain equality. The common speed is homogeneous and subadditive by the triangle inequality on small affine segments. Consequently H distances are given by a seminorm on the parameter plane; continuity extends to boundary. In rank two, norm rigidity applies to finite subsets of its open interior (each sits in spectral space); rank zero or one is a Euclidean seminorm already. Thus the sectors have Euclidean distances.
For midpoint m of [x,y], let A=d(m,x)=d(m,y), B=d(m,z). Take a pointed ultralimit at m after scaling by integers j and rescaling geodesic parameters. For any two rays the ratio d(a(r),b(r))/r is nondecreasing by Busemann convexity and bounded by sum of speeds, so it has finite limit as r decreases to zero. In tangent limit the separation at equal parameters equals c r, hence the sectors are Euclidean by above. x,y tangent rays lie oppositely on one geodesic. Denote tangent cosines between x,z and y,z by u,v. Triangle inequality through z at parameter one gives, for T>0,
  2TA<=sqrt(T²A²+B²-2TABu)+sqrt(T²A²+B²-2TABv).
For A>0 use rationalization (each square root minus TA tends to -Bu or -Bv), giving u+v<=0 if B>0. Original distances d(x,z),d(y,z) dominate their tangent equal-parameter distances by the monotonic ratio, so their squared sum >=2(A²+B²)-2AB(u+v)>=2(A²+B²). This is CN squared midpoint bound. If A=0 or B=0 it holds by equality. If equality and A,B>0 then both monotonic comparisons must be equalities and tangent u+v=0; the original ratios equal their limits at zero and are thus constant, yielding the two actual Euclidean sectors. Dyadic iteration gives
  d(z,[x,y]_s)^2 <= (1-s)d(z,x)^2+s d(z,y)^2-s(1-s)d(x,y)^2
for real s by continuity (the quadratic correction subtracts exactly under midpoint iteration). This is the classical CAT(0) characterization of geodesic spaces as cited in audit 011. The curvature implication from these premises is now reconstructed. The premise that ordinary spectral spaces carry this geodesic/ultralimit structure and that the modular insertion preserves all evaluations still requires separate verification; no inference of modular-flat existence has been made.

## 6. Exact reproducible checks
For finite normal-ordered coefficient tests use doubled energy (integer), mode truncation determined by the exact input/output energy. Tests range over all nonempty equal-cardinality I,J of doubled energy <=9 (up to cardinality 3), input states of doubled energy <=6, shifts s=-3,...,3, comparing every nonzero output coefficient with the claimed diagonal. No floating point. Gram tests use energy downsets of doubled energy <=12. These tests validate selected finite identities, not the asymptotic proof on their own.
```python
from itertools import combinations, product
from math import comb
from functools import lru_cache
from collections import defaultdict

def energy(S): return sum(2*i+1 for i in S)
def states(K):
    return [S for m in range(K+1) for S in combinations(range(K),m)
            if energy(S)<=K] if K<=12 else None
def choose(n,k):
    return comb(n,k) if n>=k else (0 if n>=0 else (-1)**k*comb(-n+k-1,k))
def act(S,i,delete):
    if (i in S)!=delete: return 0,()
    sign=(-1)**sum(j<i for j in S)
    return sign,tuple(j for j in S if j!=i) if delete else tuple(sorted(S+(i,)))
@lru_cache(None)
def field(I,b,S):
    E=energy(S)+2*b+energy(I)
    if E<0:return {}
    # A normal ordered term can delete only original S and create
    # only modes present in the final state, hence 2i+1 <= E.
    opts=[(0,i) for i in range((E+1)//2)]+[(1,i) for i in S]
    out=defaultdict(int)
    for word in product(opts,repeat=len(I)):
        exps=[(-i-1 if delete else i) for delete,i in word]
        if sum(exps)-sum(I)!=b:continue
        c=1
        for q,j in zip(exps,I):c*=choose(q,j)
        if not c:continue
        c*=(-1)**sum(word[i][0]>word[j][0] for i in range(len(word)) for j in range(i+1,len(word)))
        T=S
        for delete,i in reversed(sorted(word,key=lambda x:x[0])):
            k,T=act(T,i,delete);c*=k
            if not c:break
        if c:out[T]+=c
    return {T:c for T,c in out.items() if c}
def det(A):
    if not A:return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]))
def check(I,J,S,s):
    m=len(I);L=(energy(I)+energy(J))//2-1
    tgt=(-1)**(m*(m-1)//2+sum(I))*det([[comb(i+j,i) for j in J] for i in I])
    out=defaultdict(int)
    for a in range(L+1):
        b=-s-1-L+a;bp=s-a;u=(-1)**a*comb(L,a)
        for T,x in field(J,bp,S).items():
            for V,y in field(I,b,T).items():out[V]+=u*x*y
        for T,x in field(I,b,S).items():
            for V,y in field(J,bp,T).items():out[V]-=(-1)**(m*m)*u*x*y
    assert {V:x for V,x in out.items() if x}==({S:tgt} if tgt else {})

n=0
for I,J in product(states(9),repeat=2):
    if not I or len(I)!=len(J):continue
    for S in states(6):
        for s in range(-3,4):
            check(I,J,S,s);n+=1
print("shifted field coefficient checks",n)

# Energy-downset Gram determinant, using fraction-free Bareiss.
def bareiss(A):
    A=[r[:] for r in A];n=len(A);d=1
    if not n:return 1
    for i in range(n-1):
        p=A[i][i]
        assert p!=0
        for j in range(i+1,n):
            for k in range(i+1,n):
                q=A[j][k]*p-A[j][i]*A[i][k]
                assert q%d==0
                A[j][k]=q//d
        for j in range(i+1,n):A[j][i]=0
        d=p
    return A[-1][-1]
n=0
for K in range(1,13):
    sets=states(K)
    for m in range(1,K+1):
        S=sorted(I for I in sets if len(I)==m)
        if not S:continue
        C=[[det([[comb(i+j,i) for j in J] for i in I]) for J in S] for I in S]
        assert bareiss(C)==1
        n+=1
print("unimodular Gram blocks",n)
```
Python 3 output:
```
shifted field coefficient checks 1764
unimodular Gram blocks 25
```

## Next and open
- Verify ordinary spectral geodesic extension and limit stability in [ET] prices.tex (particularly extension/preservation of all old tensor values); independently check modular segment insertion [AR] 1144–1217, and then first cube-exclusion compression consequence around 2867 onward. The crossing decomposition, norm-rigidity implication and conditional curvature argument now have explicit independent reconstructions, but cannot be used to assume these unproved geometric premises.
- Modular-flat dimension induction, general [36] Theorems 3.10–3.11, packet law (4.108) and the downstream BSD proof remain unverified. No decisive global gap established; no professor decision required.
