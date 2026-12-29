# Audit 172 — lookup rounding, orthogonal pulse and powered evaluation comparison
2026-12-29 Central. Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log (e47e220a61e5b934d9d497f5a46c29794bcf4f20), audit 171 (5bfa958204bd135b86a33a42d465bcfb415ce87c) at main 3c870e2f8ab92456f966b70fac093ae4b573434e. Rehashed uploaded On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q.pdf: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Continue Proposition 5.21 §§5.4.2.3–4, pp.348–352 and dependency order §5.4.3 p.352. Audit 169 already treats the different elliptic quotient/auxiliary-removal argument in §5.3.6; here the focus is the narrower evaluation and power normalization.

## 1. Full box and legal lookup
Let r be fixed active rank, symmetric C with spectrum in [1/W,W], h,v in [1/W,W], W>=1. Round each upper triangle entry to nearest 1/J and copy to lower; perturbation E has |E_ij|<=1/(2J). For any x, |x^T E x|<=(sum |x_i|)^2/(2J)<=r ||x||^2/(2J). Thus ||E||<=delta=r/(2J) and min/max eigenvalues of C+E lie between 1/W-delta and W+delta (min-max principle). If delta<=1/(2W), these give the required eigenvalue and reciprocal bound 2W. More explicitly, with epsilon=W delta<1, (1-epsilon)C<=C+E<=(1+epsilon)C; each generalized log eigenvalue is bounded in magnitude by -log(1-epsilon)<=epsilon/(1-epsilon). The marker metric from 4.75 with weight 1/2 is at most sqrt(r/2)*epsilon/(1-epsilon). For row clocks rounding log h,log v within 1/(2J), the Euclidean clock error is <=sqrt(2)/(2J). Thus W-negligible rounding needs epsilon and 1/J negligible at the required W-scale; mere o(1) gives only o(1) in distances. On a standard compact box replace W by the fixed reciprocal lower eigenvalue. For large J the rounded scalar row parameters are in [1/(2W),2W]. An upper bound on the number of requests is (2J log W+3)^2(2JW+3)^(r(r+1)/2); logarithmic size O_r(log J+log(W+1)), not the number itself. This is numerical legality budget only, not proof that the matching or emitted flags exist. Mesh requests with a true diagonal C stay diagonal under this rounding, though designating rounded diagonal indices can include near-diagonal original points. For prescribed independent sign changes in the orthogonal pulled marker columns, extend the sign action by a minus sign on a spare live orthogonal direction iff the number of negatives is odd; its determinant is exactly +1 and it fixes retired axes. Existence of enough spare live axes, matching permutation and pair law on the anchor remain prerequisites.

Historical comparator: N. Higham, Eigenvalue Inequalities for Hermitian Matrices (March 9, 2021), https://nhigham.com/2021/03/09/eigenvalue-inequalities-for-hermitian-matrices/ , Weyl inequalities (3)–(4). The above quadratic form bounds prove this particular case directly.

Horizontal leakage normalization: basic or pencil ratio of degree-two functions pulled back by [c_h] has section degree 2 c_h^2. At resolution r_h=kappa^2 d_h, normalized degree is 2 eta_h. Thus by good-axis quadratic estimate, if anchor pair-law transport and unit/cost hypotheses hold, leakage/(2 eta_h)<=h_rounded C_rounded[e_i](1+o(1))+epsilon_g. Vertical powered test of fixed positive standard k0 has degree 2 k0 c^2 and normalized degree 2 k0 eta, giving leakage/(2 k0 eta)<= actual mean energy+epsilon_g = v C[w]+o(1). Powers preserve unit evaluation, and commuting with insertion is required. For c'<c, normalized degree <=2 eta; unscaled leakage is m-negligible only with the stated scale and energy moderation. Catalyst length k'/k negligible at m needs the short Tilt estimate and actual folded action; no independent certification here. Pair-law transfer with rounded flags and uniform integrability require 4.75 and the anchor comparison; not implied by the matrix rounding estimate.

Newer claim source [34], December 19 2026 edition, Finiteness of Tate–Shafarevich groups of abelian varieties over number fields, pinned TeX https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex , blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, freshly checked lines 38780–39090 (packing graphs, intersections, flags and coarser scale). Section 17.1 permits rectangular packing in stages by lifting the entire array jointly at the old scale; uniqueness at the smaller scale does not follow from local tree equations when depth is out of range. The invariant block required for catalyst copies must be provided by this joint array and comparable units. Distinguish these conditional source rules from ordinary finite direct sums and the pre-Dec19 baseline.

## 2. Explicit pulse form and finite scale checks
Let C0=diag(A,1) on active space plus one unit axis, w=(l,t) with l nonzero and standard t nonzero. In the original coordinates (not the basis y+u w) the form proposed p.349 is
    C=[[ A, -A l/t ], [ -l^T A/t, 1+2 l^T A l/t^2 ]].
Indeed for x=(y',s), write x=(y'-s l/t,0)+(s/t)w. Then C[x]=A[y'-s l/t]+(s/t)^2 C0[w]. Expansion gives the displayed block matrix, Schur complement 1+A[l]/t^2>0, C[w]=A[l]+t^2=C0[w], and C(w,y)=0 for every active y. It is the unique symmetric form with these properties and given active block. More generally replace the last unit by s0>0 (bottom diagonal s0+2 A[l]/t^2, Schur s0+A[l]/t^2). Given Gram data, map the active columns of a^T to iota sqrt(A) and a^T w to sqrt(C0[w]) times the next retired unit axis; the extended lists have equal positive Gram matrices, so orthogonal completion realizes this simultaneously on the live space, adjusting determinant in a spare direction as in audit171. This does not prove a legal lift or matching. The family cannot be uniformly bounded as t->0 at fixed l and A: the bottom diagonal diverges like 2A[l]/t^2. First fix standard t≠0 and use compact bounds dependent on t, then standard part, then take t->0 only with independently uniform conclusions as audit169 did. At t=0 the orthogonality constraint is impossible since w=l active and C[l]>0.

4.75 pp.209–210 requires stationary level for all prefixes up to W^5, clocks in the specified windows, live determinant-one extension and fixed standard block; axial formula b=v C[w] at actual v. The scalar expression min_z(b exp(-z)+z²/(6 tau)) has a unique minimizer (second derivative b exp(-z)+1/(3tau)>0 and coercivity), nonnegative z if b>=0. If b>0 its derivative vanishes at z exp(z)=3tau b. The minimum is 1-Lipschitz in b>=0 (evaluate at either minimizer, exp(-z)<=1). The standard-part formula has only o(1) accuracy; 4.75 separately asserts actual register pulse near-minimal with W-negligible objective error for the aligned vertical axis, coefficient rho=b tau through W. Rounding rho within 1/(2J) requires W-negligibility of that mesh change. Do not substitute the o(1) asymptotic formula for the stronger actual near-optimality needed after multiplying by 1+D.

## 3. Narrower energy and local degree-two padding
Source 4.25 p.132 states its comparison at scale g when the smaller evaluation scale exceeds every standard power of g and states are good, inputs stable with positive coefficient. Application p.350 at m to P'=Q(1.07) therefore requires the theorem's full hypotheses to be valid with the accuracy scale reinterpreted as m (not automatic from replacing a symbol). 4.101 pp.254–255 explicitly requires emitted stable inputs framewise, common law/multipliers, Assumption 4.98 convexity on sector 4.99, and packing of minimizers; these are needed to transfer the proximal minimum. Legal representatives alone do not make min of a mean equal mean of min: need independent rectangular choice of frame decisions or joint attainment. Example two frames share variable x in {0,1}; f1=x, f2=1-x, mean of minima zero and minimum of mean 1/2. This is a necessity example, not a contradiction to the manuscript, which uses separate frame minimization and 4.101. Under rectangular choices and nonnegative common weights, sum of objectives >= sum of component minima and equality by choosing component minimizers jointly. The sector membership test for the pool minimizer uses 5.16 commuting displacement contraction, with center invariant under the same repeat matrices; no larger leakage of the minimizer under such an automorphism follows only if it commutes with the powered action. Need actual sector definition and faithful zero-distance specialization.

For d0 dyadic chosen P' r0<=d0²<4P'r0, put a=M/(d0 c), eta=r0 c²/M². Then 1/(eta a²)=d0²/r0 exactly. If all quantities defining a are dyadic and a>1 by ratio 1/eta >> P', it is a positive integer, and a^-2=eta d0²/r0 in [eta P',4eta P'). Thus a^-2 tends to zero at the required accuracy only under their hierarchy (source compares 1/eta with Q(1.10)). Preserve same coset difference and Fourier position indexing across frames; factor R(cx,ad0 t) has degree c² only once the normalized Poincare trivialization identity is justified. Cancellation of the variable twist on cross multiplying leaves sections of a common degree a²+1 line, unit on grid, conditional on §4.10 actual reading rule. These are retained algebraic geometry inputs, not implied by the degree count.

Independent padding lemma: smooth proper genus-one curve over finite field k of q elements, origin rational. For any degree-two line bundle L, Riemann–Roch and trivial canonical bundle give dim H^0(L)=2 and for any rational point P, dim H^0(L(-P))=1. Thus each forbidden rational point gives one proper line in the 2D section space. In general d-dimensional section space, union of N proper hyperplanes has at most 1+N(q^(d-1)-1) elements (all contain 0), strictly less than q^d if N<=q and d>=2. In d=2 this is sharp: all q+1 lines cover. Hence if forbidden grid cardinality <=q, there is a section nonzero on every grid point; for geometric non-rational points the vanishing kernel is still proper over k by geometric global generation and descent. This confirms p.351 under q>M², good reduction and actual degree-two difference line. Classical genus-one RR comparator: Silverman, The Arithmetic of Elliptic Curves, 2nd ed., 2009, III §3 and Cor. III.3.5, prior audit169; also source for coherent base change Stacks https://stacks.math.columbia.edu/tag/0A1G (Cohomology and base change VI, searched, but direct argument follows). For a proper flat elliptic curve over a Noetherian DVR R and line bundle extending L, the multiplication-by-uniformizer exact sequence gives H^1(total,L)/pi H^1(total,L) injects into H^1(special,L_k)=0. Proper coherent finiteness and Nakayama give H^1(total,L)=0 and H^0(total,L) surjects onto H^0(special,L_k). So choose one avoiding section on special fiber, lift it, and its evaluations at all specified integral sections are units in their local trivializations. No need for arbitrary nonintegral lifts. The pole line after multiplication must actually be isomorphic to O((a²+3)O_translated). For short Weierstrass form at good characteristic not 2 or 3, the monomials 1,x^i,x^j y (weights 2i,2j+3) with weights <=d form a basis of L(d O) for d>=1: pole orders distinct and all 0,2,...,d occur, exactly d monomials. Over DVR this is a basis if equation has good integral model and translated pole section, by reduction and Nakayama plus torsion freedom. Shift x by fixed scalar retains weight bound. Grid misses poles/ordinate zeros only under auxiliary-order hypotheses.

## 4. Powered quotient: exact one-span estimate and normalization
In an ordinary finite vector space let all polynomial factors commute, T1 invertible, T=T1^k0. Let j=floor((a²+3)/(2k0)). Weighted polynomials P,Q in T1,Y (Y ordinate, weight 3; exponent <=1), coefficients C_alpha commuting with both, and Q invertible. Divide each exponent by k0; resulting monomials have form T^b R, b<=j, R=T1^i Y^e with 0<=i<k0,e=0 or 1. For a cut U put j_U(B)=dim(U+BU)-dim U. Form V as intersection of kernels on U of all maps R mod U and all maps C_alpha R mod U for coefficients actually used. Since first trim gives R V subset U, second trim loses at most sum of individual coefficient defects counted with multiplicity (ranks of restricted quotient maps). Thus r=dim U-dim V <= sum_R j_U(R)+sum_(alpha,R) j_U(C_alpha). Coefficient counts must be legally summable with total leakage zero through P. Both PV,QV lie in the *same* span U+TU+...+T^j U; each step adds <=j_U(T) because T is invertible. Restoring full U adds <=2r. Transport by Q gives exactly j_U(P Q^-1)=dim(PU+QU)-dim U, so
    j_U(P Q^-1) <= j j_U(T)+2r.
No invertibility of numerator needed for this finite defect formula; to interpret as half d1 displacement require numerator invertible too. Without commutation cannot use this proof. Integrate over cuts with common normalized length. For fixed k0, center bounds j(T1),j(Y)=O(eta) imply sum of remainder leakages O_k0(eta) by product triangle; all these operators commute with T, so via 5.16 the same bounds hold at the displacement minimizer. With legal zero coefficient leakage, and adding the twist-cancelling factor of leakage O(eta), we obtain
    L_eval <= [(a²+3)/(2k0)] L + O_k0(eta)
           <= a² L/(2k0)+O_k0(eta)
where L=leakage of T at minimizer, bounded O_k0(eta) from center and commutation. Last absorption needs that bound; the term 3L/(2k0) cannot be discarded for arbitrary competitors. This is the specific powered extension of audit169's single-span technique, and exactly supplies the factor 1/(2k0) instead of separately bounding numerator and denominator (which would double the leading term). Multiply by d0²/r0 gives
    (d0²/r0) L_eval <= L/(2k0 eta)+O_k0(a^-2).
Since L=d1/2, L/(2k0 eta)=d1/(4k0 eta), correct normalization. Averaging over legal packed evaluations retains the error only if uniform block bounds and common representatives exist. At the pool minimizer the sector objective has identical squared distance term, hence H_sector<=H_pool+O_k0(a^-2); if |H_register-H_sector|<=e_transfer then H_pool>=H_register-e_transfer-O_k0(a^-2). The pulse competitor gives H_pool<=H(pulse)<=H_register+e_pulse, so excess <=e_transfer+O_k0(a^-2)+e_pulse. For D=O(W^1.958), weighted excess tends to zero if each error is o(W^-1.958), in particular W-negligible. An unquantified standard o(1) is not enough. This is a conditional comparison, not a proof that the F-cuts, transfers and every local rational function exist.

## 5. Exact controls
Executed Python 3 standard library using rational operations, no floating rounding. 1,184 symmetric matrix rounding cases, 216 explicit pulse forms, 4,545 subsets of small genus-one curves' rational points for degree-two section avoidance (q=5,7,11, y²=x³-x+1 nonsingular at these primes), and 1,920 powered quotient inequalities on ordinary F5^3 subspaces; 7,865 total. All passed. The tests use no cryptographic curves or targets. Initial slow brute span enumeration was replaced by skipping vectors already in span; optimized exact script completed, no numerical failures. The section avoidance model O(2O) is illustrative, not test of general local Poincare twists. Code:

```python
from fractions import Fraction as F
from itertools import product, combinations
def spd(a,b,c):return a>0 and a*c-b*b>0
def rnd(x,J):return F((2*x*J+1)//2,J)
# W=4, J=20, r=2 => delta=1/20, epsilon=1/5
n=0
for a,b,c in product([F(i,13) for i in range(4,40,3)],[F(i,13) for i in range(-15,16,3)],[F(i,13) for i in range(4,40,3)]):
    if not (spd(a-F(1,4),b,c-F(1,4)) and spd(4-a,b,4-c)):continue
    A,B,C=(rnd(x,20) for x in (a,b,c))
    assert max(abs(A-a),abs(B-b),abs(C-c))<=F(1,40)
    assert spd(A-F(1,5),B,C-F(1,5)) and spd(F(21,5)-A,B,F(21,5)-C)
    assert spd(A-F(4,5)*a,B-F(4,5)*b,C-F(4,5)*c)
    assert spd(F(6,5)*a-A,F(6,5)*b-B,F(6,5)*c-C)
    n+=1
print('rounding',n)
n=0
for A,s,l,t in product([F(1,3),F(1),F(3)], [F(1,2),F(2)], [F(-2),F(1),F(3)], [F(i,j) for i in [-2,-1,1,2] for j in [1,3,10]]):
    b=-A*l/t;c=s+2*A*l*l/t**2
    assert spd(A,b,c) and A*l+b*t==0
    assert A*l*l+2*b*l*t+c*t*t==A*l*l+s*t*t
    assert A*c-b*b==A*(A*l*l+s*t*t)/t**2
    n+=1
print('pulse forms',n)
# Degree-two section space: a+b*x for O(2O), evaluate at O by b.
n=0
for q in (5,7,11):
    points=[None]+[(x,y) for x,y in product(range(q), repeat=2) if (y*y-x*x*x+x-1)%q==0]
    # nonzero projective sections, represented by (1,0) or (a,1)
    sec=[(1,0)]+[(a,1) for a in range(q)]
    def unit(s,P):return (s[1] if P is None else s[0]+s[1]*P[0])%q!=0
    for k in range(min(q,len(points))+1):
        for S in combinations(points,k):
            assert any(all(unit(s,P) for P in S) for s in sec)
            n+=1
print('grid avoidance',n)
# Ordinary finite powered-polynomial ratio bound on F5^3
q=5
def span(v):
    S={(0,0,0)}
    for w in v:
        if w not in S:S={tuple((a+i*b)%q for a,b in zip(x,w)) for x in S for i in range(q)}
    return frozenset(S)
def dim(S):
    k=0;m=len(S)
    while m>1:m//=q;k+=1
    return k
def image(A,U):return frozenset(tuple(a*x%q for a,x in zip(A,v)) for v in U)
def defect(A,U):return dim(span(list(U)+list(image(A,U))))-dim(U)
spaces={span([v]) for v in product(range(q),repeat=3)}
spaces|={frozenset(v for v in product(range(q),repeat=3) if sum(x*y for x,y in zip(v,w))%q==0) for w in product(range(q),repeat=3)}
n=0
for T1 in [(1,2,3),(2,3,4),(1,1,2)]:
 for Y in [(0,1,2),(1,3,4)]:
  for k,D in product([1,2,3],[4,7,10]):
   T=tuple(pow(x,k,q) for x in T1);j=D//(2*k)
   # all allowed remainder monomials, including Y, trim common U
   R=[tuple(pow(x,i,q)*pow(y,e,q)%q for x,y in zip(T1,Y)) for i,e in product(range(k),range(2))]
   P=tuple((pow(x,D//2,q)+y*pow(x,(D-3)//2,q))%q for x,y in zip(T1,Y))
   Q=tuple((1+pow(x,(D-2)//2,q))%q for x in T1)
   if 0 in Q:continue
   ratio=tuple(x*pow(y,-1,q)%q for x,y in zip(P,Q))
   for U in spaces:
    V=frozenset(v for v in U if all(tuple(x*y%q for x,y in zip(r,v)) in U for r in R))
    loss=dim(U)-dim(V)
    assert loss<=sum(defect(r,U) for r in R)
    assert defect(ratio,U)<=j*defect(T,U)+2*loss
    n+=1
print('powered quotient',n)
```

## 6. Status and next step
Partial conditional reconstruction of the final Proposition 5.21 estimates, with explicit scale, finite-field avoidance, pulse form and normalization lemmas. Actual source assumptions listed above remain open, including degree/trivialization cancellation, precise m-scale applicability of 4.25, genuine joint packing and legal minimizer transfer. §5.4.3 p.352 orders pool/Pi/D construction before return choice and invokes 5.21 then 5.20; no new independent realization proved, so Theorem 4.16 remains conditional. Next §6.1.1 pp.353–354 Theorem 6.2 Sato–Tate auxiliary primes, ordinary/thin slot law and subsequent joint quotient obligations. Check CM version and dyadic interval weighted prime count separately from later claims. All-dimensional modular seed, actual legal model, AR/AH/SA, ERH and BSD independently unestablished; no decisive global gap. No Lean run, other repositories, public disclosure, or paid services. Historical baseline through Dec18 unchanged.
