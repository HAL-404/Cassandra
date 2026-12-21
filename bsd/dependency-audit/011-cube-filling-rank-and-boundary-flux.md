# Checkpoint 011 — first-missing-dimension lower bounds, cube filling and box flux
Date: 2026-12-21 (America/Chicago). Continuation of checkpoint 010. Pure mathematics only.
Status: several finite/conditional components reproduced; dimension induction and BSD not established.

## Sources and chronology
Read RESEARCH_CHARTER.md, current Dec 21 log and audit 010 before work. Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.
[AR] December 11, 2026, Arithmetic tensor geometry, pinned source:
https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex
blob 0a77d073455e0aad605714aed0fc009598b633a6; 8157 lines. Theorem 5.8 is label modular:thm:flat at 1279–1281. Its proof spans the initial high-precision estimate 1438–1698, boundary flux 1700–1999, finite-error theorem 2000–2527 and the induction proper 2529 onward. See also the [36] dependency in audit 010, and the uploaded manuscript's BSD claim. Neither a pre-cutoff date nor public availability establishes these candidate claims.
[ET] (cited as OGeometry in [AR]), Euclidean geometry in the asymptotic spectrum of tensors, November 24, 2026, at the same revision, directory https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build ; main.tex blob 724e7c8cb2e5fa6f7045d4698225bab7dc5f214b, curvature.tex 9269654e26f361ff7b130ae3adcc8007db719a04, prices.tex 408773173318cb2dc09b5d288d021c969b7fed76, hilbert.tex 0eb6c62cecf2c2efd56adab4b84eb10b47a493ee. Recovered sections 2–4 and 7 sources; they too are candidate results.
Established pre-Dec-19-2026 baseline references checked 2026-12-21:
- Bridson–Haefliger, *Metric Spaces of Non-Positive Curvature* (1999), II.1 CN inequality, II.2.9 flat triangle, II.2.11 flat quadrilateral, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf (printed pp. 163, 180–181). The flat triangle assertion requires equality of actual and comparison angle, not merely arbitrary three pairwise distances.
- Alexander–Kapovitch–Petrunin, *Alexandrov geometry* (Gokova notes), Theorem 5.4, printed p. 10, https://www.math.toronto.edu/vtk/kiszbraun-gokova.pdf . For nonpositive curvature parameter kappa, a distance-nonincreasing map from an arbitrary subset of a complete CBB(kappa) space to a complete CAT(kappa) space extends to the whole source. In particular Euclidean source and complete CAT(0) target meet those hypotheses. This theorem does not establish that the proposed spectral space is CAT(0).
- Wigderson–Zuiddam (2025), asymptotic preorder duality as in audit 010. All logarithms below base 2 unless ln is written.

## 1. Finite rank obstruction, independent of spectral geometry
[AR] 457–518. Let Y be a product of shared-index diagonals with unit coefficients. Flatten across a cut. Every label straddling the cut contributes an identity of its alphabet size; every label contained on one side contributes a vector supported on equal indices. Permuting coordinates, deleting zero rows/columns shows the nonzero submatrix consists of disjoint copies of I_r, r the product of crossing alphabet sizes. Thus ||Y||_F^2 equals r times the number of identity blocks.

Assume Y=Z+G+E, Z entrywise in 2^(-b) Z, G entrywise in 2^q Z, b>=0, q>=1; relative Frobenius error <=epsilon<1. At least one identity block has squared error <=epsilon^2 r because these blocks use disjoint coordinates. Let B=Z_0+G_0=I_r-E_0, s=rank B. On ker B, E_0 is the identity, so ||E_0||_F^2>=r-s; hence s>=(1-epsilon^2)r>0. For a nonzero s-minor D of B, expand by rows. With R=rank of the entire flattening of Z, terms with >R rows from Z vanish, since these rows are necessarily linearly dependent even restricted to the selected columns. If R<=s, D belongs to 2^(q(s-R)-bR) Z and is nonzero. By AM–GM on squared singular values and the triangle inequality on that minor,
  2^(q(s-R)-bR)<=|D|<=(1+epsilon sqrt(r/s))^s.
Consequently R>=s(q-log(1+epsilon sqrt(r/s)))/(q+b). If the factor in
  R >= (1-epsilon^2) r [q-log(1+epsilon/sqrt(1-epsilon^2))]/(q+b)
is positive, substitute the lower bound on s in both factors; if not, R>=0 suffices. If R>s, the claimed bound is already weaker than R>=s. This recovers the finite rank theorem, with no magnitude hypothesis on G and no assumed modular flat.

For the dimension-one coordinate barrier (source 2556–2566), let J=2^E be the identity size, q=4E, b=B. Entrywise error <=2^(-4E) implies relative Frobenius error <=2^(-7E/2). Therefore uniformly in B>=0,
  R >= (1-O(2^(-7E/2))) J/(1+B/(4E)).
Since rank r matrices are equivalent under exact two-party restrictions to I_r, a functional of distance 2 gives 2 log R. Thus
  2 log R >= 2E-2 log(1+B/(4E))-O(2^(-7E/2)).
The dimension-one lower bound is independent even of the assumption of existence of a modular line (it is an ordinary matrix invariant). At B<=E^(1+o(1)) the loss is O(1)+o(log E). This is the k=1 barrier, not the k>1 multi-point theorem.

The denominator dependence cannot be deleted. As in [AR] 1506–1511, for J=2^m and L=2^(m^2) take A_ij=L^(i-j) (indices 0,...,J-1). Outer product gives rank 1 exactly. The diagonal matches I_J, the below-diagonal difference is a multiple of L, and the above-diagonal difference has absolute value <=1/L. The exact least clearing exponent in radix 2 is h=m^2(J-1), so log(2+h)=m+2 log m+O(1). Thus allowing exponentially large denominator exponents would falsely predict rank growth even with simultaneous superlinear precision. All 340 entries checked exactly for m=1,...,4 below. Not a counterexample to the stated theorem.

## 2. High-precision absolute-error blocking
[AR] 1483–1621; [ET] prices.tex 172–271. Suppose a modular k-flat exists. Define t_f=max_{P subset S, |P|>=2} log f(D_P(2))/Delta(P). It is positive because for P=S, f(D_S(2))=2. In a purported linear violation of the lower bound, choose a subsequence with normalized bit counts tending to rho_P, and choose a fixed block length h, target T with floor(h(rho_P-zeta)_+) bits on each P. Let y=sum rho_P Delta(P), choose s strictly between limsup c_m/m and y. Supply X is the direct sum of D_P(2^ceil(sh/Delta(P))) over P, with trivial other legs. Then H(X)<=sh+O_S(1), H(T)>=hy-O_S(h zeta+1), so choose zeta small and h large to get H(X)<H(T). For every ordinary spectral point f, the summand for the maximizing P gives log f(X)>=sh t_f. Projecting to the coordinates of the smaller shared-index alphabets gives T^n at n=floor(m/h), and the same projections act on A and its errors with no entrywise error inflation. Thus f(A)<f(X)^n for all f at large m.

Absolute-error lift: fix any selector rate eta>0 and precision C>0. Along the sequence choose n large with ||T^n-A||_infty<=2^(-lambda_n n), lambda_n tending to infinity. The spectral duality from audit 010 provides A^j as a restriction of K_j copies of X^(nj) with log K_j=o(j) for that fixed n. A single sufficiently long fixed batch, repeated by tensor products, realizes A^s with at most C_n 2^(eta n s/8) copies and entries of maps at most 2^O_n(s+1). A bounded remainder uses coordinate expansion of A from a unit coordinate of X. This avoids needing a uniform exact-copy comparison in j from [ET] as an additional premise.
Write (A+N)^b=T^(nb); retain words with <=delta b N factors. If c0 n controls the logarithm of the coordinate count in one block, choose c0 delta<eta/8. Retained words cost at most b+eta nb/4+O_n(1) selector bits (choose positions in at most 2^b ways), which is <eta nb/2 for n large. Discarded words are bounded in max-entry norm by
  2^b 2^(c1 n b) 2^(-lambda_n n delta b)
for a constant c1 depending only on fixed T, because ||A||<=||T^n||+1. Choose n with lambda_n delta>C+c1+2. At fixed n, all map magnitudes, monomial counts and output dimensions are exponential in b; taking real parts for complex input maps multiplies the number of terms by at most 2^(number of parties), and dyadic rounding using a sufficiently large O_n(b) fractional precision gives a further arbitrarily small absolute error. Tensoring with bounded remainders of T gives all sufficiently large exponents, not just the sequence. Hence T is modularly supplied by X, contradicting H(X)<H(T). This proves the absolute-only part of the high-precision estimate assuming the modular flat and spectral bound. The positive-divisibility variant also needs the digit-history construction [AR] 1623–1693, in particular control of roundoff after regrouping terms with unbounded G; not certified here.

## 3. Cube filling and exclusion, conditional on CAT(0) spectral structure
[AR] 1144–1272; [ET] curvature.tex 170–242, prices.tex 153–164. The curvature conclusion itself depends on [ET]'s shifted crossing identity and norm rigidity, not merely on geodesic midpoint convexity.

In a CAT(0) space, any four points A,B,C,D with the six rectangle distances a,b,sqrt(a^2+b^2) in cyclic order, a,b>0, span a copy of the rectangle. Here is a reconstruction that needs no tensor properties. The squared midpoint inequality at midpoint m of AC gives d(B,m)^2,d(D,m)^2<= (a^2+b^2)/4; triangle inequality for BD forces equality, so m is also midpoint of BD. At m the comparison angles for mA,mB and mB,mC add to pi (the Euclidean diagonal configuration). The actual angles sum to at least pi by the triangle inequality on angles and mA,mC opposite, and each is no greater than the corresponding comparison angle. Thus both equal their comparison angles. The classical flat triangle lemma applies, including to the other pair by the same argument. In particular, for E_s=[A,B]_s and F_s=[D,C]_s, their distances to m equal the Euclidean values. The CAT(0) upper bound on d(E_s,C),d(E_s,D) from segment AB and the squared midpoint inequality on AC or BD give equal Euclidean lower bounds (subtract the known distance to A or B and use the known distance to m). Likewise for F_s to A,B.
The quadrilateral inequality d(A,C)^2+d(B,D)^2<=sum of four side squares follows by applying CN twice at the midpoint of AC and triangle/Cauchy–Schwarz for BD. Apply it to A,E_s,F_s,D: both diagonals now have square s^2 a^2+b^2, and three sides sa,sa,b, so d(E_s,F_s)>=b. CAT(0) geodesic convexity gives <=b. For 0<s<1, t -> d(E_s,F_t)^2-a^2(t-s)^2-b^2 is convex by the squared CAT(0) inequality; it vanishes at 0,s,1. Equality with the chord at an interior point forces a convex function to be affine on the entire interval (use the monotonicity of secant slopes). Thus all cross distances are Euclidean, with endpoints by continuity. Fill a d-cube by one coordinate at a time; any two parallel segments in each stage have either coincident endpoints or a Euclidean rectangle as their endpoint configuration. The preceding lemma preserves all distances. This proves the cube filling implication under CAT(0), without an ordinary-flat existence assumption.

For exclusion, assume the complete geodesic CAT(0) modular spectral extensions exist as in [AR] 1235–1257. If their distance arrays on the 2^(k+1) corners approach the unit cube array, a pointed ultralimit has exact corner distances and is geodesic (take representative segments). Transport, [AR] 667–669, bounds change in H by sum of moved distances times log of leg dimensions; gathering at the basepoint bounds each fixed tensor value on bounded sets. Thus limits define simultaneous values on every fixed tensor, independent of representative. For finite sets of positive diameter the scale Delta is bounded below by the diameter and above by spanning-tree length; division and limits preserve the normalized axioms, including modular monotonicity, as the underlying tensor comparison is independent of positions. Complete if necessary. Fill the unit cube, then dilate about its center by unbounded factors and take a further pointed ultralimit; every fixed Euclidean point eventually lies in the dilated cube so the entire flat embeds isometrically, retaining modular values. Contrapositively the absence of the next modular flat forces a positive uniform corner-array separation. No explicit numerical separation follows. The conditional argument does not prove that spectral spaces are CAT(0), nor the step turning the separation into a tensor compression. Segment insertion [AR] 1144–1217 also needs its modular comparison and error propagation; we have not independently reconstructed that full construction.

Kirszbraun dependency: [AR] 1722–1729 uses a distance-nonincreasing extension into a complete ordinary spectral space. With the curvature premise, the checked AKP 5.4 supplies exactly this extension from a finite set in Euclidean space to all interior points, so uniform bounds on factors add under local contractions. Without curvature the application is unjustified.

## 4. Box sweep, exact count, and flux
[AR] 2141–2224. Consider a label on s>=2 points among r distinct locations, with alphabet Z/qZ, q>=2 arbitrary (need not be prime). Put tiles at O=[R]^r and check sites C=union_{x in P}(O+e_x). Checks enforce sum of their s ports =0 modulo q; tile labels are all equal. Internal ports connect y to tile y-e_x, missing ports external. At any separating direction g choose x_* maximizing x.g on the label. Every check determines the maximizing port from the other s-1 ports by subtraction. Feed that port to tile y-e_x_* and copy its value to its other ports. If nonmaximizing x is internal, its tile y-e_x has strictly larger projected center than y-e_x_*. Equivalently sorting check sites by decreasing g.pi(y) puts every check needed to determine a nonmaximizing input before its consumer. Thus the directed network is acyclic; each incoming external word yields exactly one internal completion and full boundary word. Conversely any boundary word in support has the unique completion of its incoming restriction. Independent signed permutation relabelings on each leg preserve solvability (each local symbol transformation is bijective) and the unique completion; signs multiply to +/-1. The resulting boundary tensor has coefficients 0,+/-1, without multiplicity.

Exact count (new explicit formula): C within [R]^r consists of points having at least one selected coordinate >=2, so cardinality R^r-R^(r-s). Outside the box, exactly one selected coordinate is R+1 and all others in [R], giving s disjoint faces of R^(r-1) sites. Hence
  M=|C|=R^r-R^(r-s)+s R^(r-1).
There are s(M-R^r) external ports, (s-1)(M-R^r) incoming ports regardless of the maximizing location. For several independent labels the incoming bit count is sum (s_nu-1)(M_nu-R^r)log q_nu, times the number t of parallel copies. It is O(tR^(r-1)) for fixed formats. The exact count holds for R=1 and for overlapping supports; labels have separate check ports even if positions coincide.

Put N=tR^(r-1), positions pi(y)/R. Sum projected coordinates of all incoming ports before deleting internal ones: the number at each check is s-1 independent of g, hence the integral of this sum over symmetric directions is zero. For every tile o, subtract its supplied nonmaximizing ports at pi(o+e_x)/R. Their negative sum times log q equals log q/R times [max x.g - sum x.g -(s-1)pi(o).g]. The last two terms integrate to zero; by normalized Gaussian polar measure, the first integrates to Delta(P). Summing tR^r tiles gives exactly N Delta(P)log q. Add labels to obtain total Nw. Neither the count nor this flux identity presupposes the boundary-flux lower bound.

Small reproducible checks: enumerated all incoming words when q^incoming<=256; otherwise used 32 deterministic pseudorandom words per format. Tested s=2,3, R=1,2, q=2,3,4, with r=s and distinct generic directional scores. Recovered the same boundary and tile word from every choice of maximizing point. 557 words and 1563 all-direction reconstructions, all passing. This is a finite test of the unique-completion argument, not a test of a cryptographic system or of the induction construction.

## 5. Two-error tail and entropy calculation (conditional finite-error reduction)
[AR] 2230–2353. For each fixed local matrix V, random independent signed permutations on all incoming legs give E[tilde V* tilde V]=||V||_F^2/d_in I: sign averaging kills off-diagonal pairs, permutation averaging makes each diagonal equal to the trace divided by dimension. Outgoing signed permutations are isometries and do not affect this calculation. In a fixed acyclic sweep, the next local map is independent of previous maps. Conditional expectation therefore multiplies the squared norm bound by precisely this scalar (tensor with identity on untouched indices). An ideal local check has one nonzero +/-1 completion per input, so factor one; perturbed Y-L and L have root factors <=1+epsilon and epsilon respectively. Starting from identity on 2^A inputs yields the RMS bound 2^(A/2)(1+epsilon)^(n-j)epsilon^j for an expansion term with j small-error tiles. Correlations among different expansion terms do not invalidate the triangle inequality in L2. For l>log(1+3epsilon), the discarded sum has RMS <=2^(A/2) [(1+3epsilon)2^(-l)]^n, since insert factor 2^(j-ln)>=1 for j>ln and then sum the binomial expansion. Some realization meets this bound; with A=O(N), n=RN and fixed strict l-alpha>0, its max-entry error is <=2^(-N[(l-alpha)R-O(1)]), i.e. superlinear accuracy. In lattice case all denominators divide D^(Bn). Only after removing the L-heavy terms, expand Z+G. Any term with j_G>u n has valuation >=j_G Q-(n-j_G)B > n(uQ-(1-u)B), which grows linearly in n for u>beta. Its remaining denominator is cleared and the large-error contribution may have unbounded norm. The small-error denominator clearing exponent is Bn with log(2+Bn)=O(log N) for fixed B, R growing, t=R^3. This confirms why removing the small error first matters.

For the entropy step write z=1-l-u>0, h(z,l,u)=-sum p log p, K_L,K_G>=0. Direct differentiation gives z^2 d(h/z)/dl=-(1-u)log l-u log u>=0, and similarly in u; limits at zeros follow continuity of x log x. The terms (l K_L+u K_G)/z are likewise monotone. The retained count-vector argument can therefore use the largest l,u with a strict gap and take l down to alpha, u down to beta. The total number of count vectors is <=(t+1)^(3R^r), and its log/N=O(log R/R^2), since t=R^3. This is a conditional error/entropy check, not proof that the retained tensor has the required uniform spectral bound or that boundary flux yields a spectral lower bound.

For the opposite-coordinate corollary [AR] 2500–2526, assume the multi-point finite-error theorem (not yet verified). Each wire has length 2, and transferring both ends to origin costs exactly 2 per bit; chi=0, so K_L=K_G=0. E binary wires have epsilon<=2^(-7E/2). Set t0=1-beta=1/(1+B/(4E)), alpha=O(2^(-7E/2)); log(B+1)=o(E) implies alpha/t0 is exponentially small and theta=t0-alpha=(1+o(1))t0. Then h/theta equals log(1/theta) + (alpha/theta) log(1/alpha) + (beta/theta)log(1/beta). Middle term o(1) by exponential decay, last <=t0/(theta ln 2) by -beta ln beta<=1-beta (continuously at beta=0). Consequently loss <=Delta(S)[log(1+B/(4E))+O(1)] with Delta(S)=O_k(1). This reconstructs the explicit logarithmic dependence conditional on the finite-error theorem; in dimension one section 1 gives the unconditional rank bound. Merely using h<=log 3 loses this stronger logarithmic result when B/E is large.

## Reproducible exact code
```python
from itertools import product
from random import Random
from fractions import Fraction as F

def shift(o,j,d):
    p=list(o); p[j]+=d; return tuple(p)

# One label shared on s distinct ports; abstract lattice has r=s.
def setup(s,R):
    O=set(product(range(1,R+1),repeat=s))
    C={shift(o,j,1) for o in O for j in range(s)}
    ext={(y,j) for y in C for j in range(s) if shift(y,j,-1) not in O}
    assert len(C)==R**s-R**0+s*R**(s-1)
    assert len(ext)==s*(len(C)-len(O))
    return O,C,ext

def sweep(s,R,q,g,known):
    O,C,ext=setup(s,R)
    j=max(range(s),key=lambda i:g[i])
    inc={p for p in ext if p[1]!=j}
    assert set(known)==inc
    assert len(inc)==(s-1)*(len(C)-len(O))
    vals=dict(known)
    tile={}
    # check order is strictly decreasing along a dependent tile
    # because g[j]-g[i]>0 for every nonmaximizing i
    for y in sorted(C,key=lambda y:sum(a*b for a,b in zip(y,g)),reverse=True):
        for i in range(s):
            if i==j: continue
            o=shift(y,i,-1)
            if o in O:
                vals[y,i]=tile[o]
        v=(-sum(vals[y,i] for i in range(s) if i!=j))%q
        vals[y,j]=v
        o=shift(y,j,-1)
        if o in O: tile[o]=v
    assert len(tile)==len(O)
    for y in C:
        assert sum(vals[y,i] for i in range(s))%q==0
        for i in range(s):
            o=shift(y,i,-1)
            if o in O: assert vals[y,i]==tile[o]
    return {p:vals[p] for p in ext},tile

rng=Random(20261221)
cnt=0; recovered=0
for s,R,q in product((2,3),(1,2),(2,3,4)):
    O,C,ext=setup(s,R)
    g=tuple(range(s))
    j=s-1
    incoming=sorted(p for p in ext if p[1]!=j)
    words=(product(range(q),repeat=len(incoming))
           if q**len(incoming)<=256
           else ([rng.randrange(q) for _ in incoming] for _ in range(32)))
    for word in words:
        boundary,tile=sweep(s,R,q,g,dict(zip(incoming,word)))
        cnt+=1
        for a in range(s):
            direction=tuple(10 if i==a else i for i in range(s))
            observed={p:v for p,v in boundary.items() if p[1]!=a}
            assert sweep(s,R,q,direction,observed)==(boundary,tile)
            recovered+=1
print("box words",cnt,"all-direction reconstructions",recovered)

# Rank-one two-error example with rational entries and exact common grid.
n=0
for m in range(1,5):
    J=2**m; L=2**(m*m); h=m*m*(J-1)
    for i,j in product(range(J),repeat=2):
        a=F(L)**(i-j)
        assert a==F(L)**i * F(L)**(-j)  # outer product
        e=F(int(i==j))-a
        if i>j: assert e.denominator==1 and e.numerator%L==0
        elif i<j: assert abs(e)<=F(1,L) and (e*2**h).denominator==1
        else: assert e==0
        n+=1
    assert (F(1,L)**(J-1)).denominator==2**h
print("two-error entries",n)
```
Run Python 3; output:
```
box words 557 all-direction reconstructions 1563
two-error entries 340
```

## Open and next
- First unverified implications isolated: high-precision two-error lift ([AR] 1623–1693), the boundary-flux lemma ([AR] 1741–1999, especially integral interpolation/catalyst constructions) and curvature hypothesis [ET] curvature.tex 21–169. The box count, acyclicity, flux formula and entropy tail do not establish the boundary-flux lower bound. [AR] uses that lower bound to prove the general finite-error theorem, so do not accept it as an axiom.
- Next reconstruct the exterior-algebra interpolation in [AR] 1789–1860 and the simultaneous label-copy extension in the remainder of the boundary-flux proof; audit the quantitative catalyst overhead and error amplification. Alternatively investigate whether the rank barrier alone can give a stronger multi-point obstruction; a cut average is not automatically a single spectral point with the Euclidean width/direct-sum rule. The compression consequence of cube exclusion, [AR] 2867 onward, is still unverified. The general [36] Theorems 3.10–3.11 and (4.108) packet law remain open.
- No decisive global gap or complete BSD verification. No professor decision needed.
