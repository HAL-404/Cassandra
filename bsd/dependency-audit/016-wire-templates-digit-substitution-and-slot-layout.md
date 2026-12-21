# 016 — Wire templates, two-error substitution, selector coding and common slot layout
Date 2026-12-21 (Central). Continuation of audit 015; pure mathematics only.

## Sources and scope
Read charter, log and audit 015 before proceeding. Rechecked uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. The previous historical baseline is unchanged. Candidate sources pinned at revision 25d68c071b4859f800ddbe07a3d51f37830104d2:
- [AR] Arithmetic tensor geometry, Dec 11, 2026, main.tex blob 0a77d073455e0aad605714aed0fc009598b633a6, lines 923–1097 (modular order/comparison), 1333–1440 (wire templates and products), **2776–2856** (digit substitution; correct line range, earlier next-task range 2867 onward actually begins compression), 3011–3153 (energy substitution and selectors), 3154–3226 (six-point steps).
- [ET] Euclidean geometry in the asymptotic spectrum of tensors, Nov 24, 2026, compressor.tex blob a5368884147dca2dac0442f715ac8727ed60bd29 lines 267–447 and recovered [compressor-appendix.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor-appendix.tex), blob b620f6fd0aa309d4bb79ee3386833265c99819ed, packing and placement lemma. The appendix is directly input from compressor.tex. Use the appendix's actual equations rather than infer numbered old sections.
- Historical source rechecked separately: Wigderson–Zuiddam, *Asymptotic spectra: theory, applications and extensions* (2025), [author-hosted PDF](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf), definitions 2.4, 3.1 and Theorem 3.22 (p. 39), asymptotic preorder duality for Strassen preorders. It gives inequalities equivalent to asymptotic comparison, not arbitrary finite exact restriction or automatic saturation of the modular comparison. Audit 010's modular semiring and saturation reconstruction is the specific conditional input here. No claim of a new historical theorem.

## 1. Wire template lemma: independent exponent and code-length bounds
Assume modular comparison duality (audit 010). On a fixed number of parties let X,Y_1,...,Y_t be products of binary equality wires, in their standard bases (entries 0 or 1), and assume phi(X)<=max_j phi(Y_j) for every modular spectral point. For a fixed positive ordinary selector rate delta<=1 and positive integer low/high rates c_L,c_H, we seek identities X^m=Z+G+L with the properties in [AR] 1344–1417 for all sufficiently large m. The critical issue is a structural exponent M independent of c_L,c_H and delta for the correction-code length.

Choose a fixed integer block size b with (1+log_2 t)/b<delta/2. By multiplicativity, additivity, and duality, X^b <=_M Q_b=bigoplus_j Y_j^b. Write m=bu+r, 0<=r<b. At power u use comparison copy rate one and integer precision C>=b(max(c_L,c_H)+2). This gives X^(bu)=P+G0+L0 with high divisible by 2^(Cu), low <=2^(-Cu) and at most 2^u copies of Q_b^u, all map heights O(u) for fixed b,C. For sufficiently large u, Cu >= (max(c_L,c_H)+1)m. Tensor with X^r; since its coefficients are 0 or 1, the high lattice and low precision remain, with no amplification. Expand X^r in its nonzero coordinate simple tensors, a fixed number bounded independent of m (r<b). On each of the <=2^u t^u block words restrict map columns to that word. The direct-sum product has no cross-word contributions. Thus the ordinary piece is a sum of restricted products of bu<=m alternatives and fixed simple tensor factors on the output. The latter can be included in each local output map by tensoring its output vector with the corresponding basis vector; no extra supply needed.

For each local dyadic map (fixed arity a) expand all entries in signed binary digits at their common range of binary exponents; a typical term chooses one binary plane at each party, retaining a ternary matrix there and extracting a single scalar 2^l. The height bound O(u) ensures O(m) possible planes per map; arity a fixed makes overhead polynomial in m. Together with the bounded remainder and copy/word count this is <=2^(delta m) for all sufficiently large m. The number of summed supply assignments in each unscaled integral term is <=2^(M_0 m), with M_0 the maximum total number of binary wires in one alternative (or a larger list-dependent constant); coefficients of ternary maps have modulus <=1. This M_0 has no dependence on target precision or ordinary selector rate.

Choose integer M>max(M_0+3,log_2 D_X+2), where D_X is number of entries in X's standard format. If the phrase "list-dependent" is interpreted as independent even of the demand, then for products of binary wires, flattening across each singleton has rank 2^degree_X(v). It is a modular point, so degree_X(v)<=max_j degree_Y_j(v); hence log_2 D_X=sum_v degree_X(v) is bounded by the alternatives' fixed singleton degrees. Trivial dimension-one legs do not matter. This makes M uniform even in that interpretation, for wire products on a fixed party set.

Divert terms with l>=c_H m to G together with G0. Divert terms with l<-(c_L+M)m to L together with L0. All such high terms have integer entries divisible by 2^(c_H m); all low terms together have magnitude entrywise
  <=2^(-(c_L+1)m)+2^((delta+M_0-c_L-M)m) <= 2^(-c_L m).
The remaining Z consists of at most 2^(delta m) ordinary terms, each scalar in the prescribed window and unscaled integral term bounded by 2^(M_0 m). Therefore each entry |Z|<=2^((c_H+M_0+delta)m). The exact equality X^m-Z=G+L, |X^m|<=1 and the low bound imply |G|<=2^((c_H+M)m) for sufficiently large m. Moreover G integral and Z of denominator dividing 2^((c_L+M)m) imply L of denominator dividing the same power of two. This last deduction does not require a separate height bound on the supplied comparison errors.

Represent G and L **at the output**, not by counting the discarded local digit planes: each coordinate of G has signed binary places only in [c_H m,(c_H+M)m], each of L only in [-(c_L+M)m,-c_L m]. Expand each coordinate in its tensor product of local basis vectors, putting the sign in any one local vector. There are at most D_X^m(Mm+1)<=2^(Mm) simple terms in either list for large m. Thus the correction selectors use O(m) bits with structural coefficient M independently of both accuracy rates. The actual binary exponents may depend linearly on the rates; the large-m threshold and table contents can also depend on them. This does not give uniform finite-size thresholds. The all-large-m property uses b fixed before m and the all-large-u modular comparison, not a favorable subsequence.

## 2. Substitution at prescribed exponent: sum before estimating
Consider the setting-dependent integer contractions of [AR] 2776–2856 with cut wire blocks X_i^(m_i) (m_i>=1), total multiplicity n_w=sum_i m_i<=bU, U>=1, b>0. All other integer paths, summed in absolute weight over settings and both cut labels for each external coordinate, have bound 2^(bU). Old outer scalar per setting is 2^j. Demand and alternatives from a fixed finite collection; use common M, c_L,c_H. Prescribe integral 1<=z<=bU. First drop settings j>=z (integral before substituting, hence divisible by 2^z) and j< -z-(b+2)U (their combined absolute output <=2^(bU)2^(-z-(b+2)U)=2^(-z-2U)<=2^(-z-1)). Exact integrality of the *old* contraction here is essential.

In the scalar window, expand templates, counting high or low choices by positive fixed weights q_i m_i. Let q_max=max q_i. Discard the sum with low weight >delta U **first**, grouped by exact low-factor subset A. The factors outside A must be kept as Z_i+G_i=X_i^(m_i)-L_i, of coordinate magnitude <=2. Since total low multiplicity >delta U/q_max and number of subsets <=2^(bU), the discarded product sum in any cut coordinate has magnitude <=2^(2bU-c_L delta U/q_max). Multiplying by integer-path absolute weights and all scalars <2^z yields <=2^((3b-c_L delta/q_max)U+z). Choose c_L delta/q_max>=5b+1, then since z<=bU this is <=2^(-z-U)<=2^(-z-1). The high correction magnitudes never enter this estimate.

Now expand the remaining terms, and discard individual choices with high weight >delta U. Total high multiplicity >delta U/q_max. Nonhigh factors, including the ordinary terms after digit truncation, have denominators dividing 2^((c_L+M)m_i); integer paths cause no denominator loss. Even using bU as total denominator-bearing multiplicity, divisibility exponent before the outer scalar is at least ceil((c_H delta/q_max-(c_L+M)b)U). Choose c_H delta/q_max>=(c_L+M)b+3b+2. After the smallest permitted j, the remaining exponent is >=2bU-z>=z. Thus the retained output differs by H+L with H entrywise divisible by 2^z, |L|<=2^-z. Integer exponent ceilings only strengthen the inequalities. In each retained term the scalar exponent is the old window exponent plus one template exponent per block; hence its modulus <=z+(b+2)U+max(c_L+M,c_H+M)bU=O(U) for fixed rates and motifs.

This proves the stated two-error substitution bound conditional on the path count and the template comparison. It does not establish a path count for the later full task network. For any finite sequence of such substitutions on the same external coordinates where each step directly satisfies these exact hypotheses and is bounded at level z+r, summing differences preserves the high lattice at level z and low bound <=s 2^(-z-r) for s steps. Taking r>=ceil(log_2 s) suffices. It is not legitimate to apply later dyadic maps to the earlier high errors without a new precision argument.

Counterexample to a tempting invalid shortcut (not a counterexample to the lemma): take a wire coordinate X=1, G=2^H (unbounded H), L=2^-C, Z=1-G-L. Another factor with small correction 2^-C multiplies G to 2^(H-C), not a uniformly small real error. The product with Z+G instead is 2^-C(1-2^-C), small. One must either group by exact low subset *before* high pruning or account for the massive contribution in the high lattice with an additional argument. A separate pointwise bound on each Z or G independent of c_H would be false.

## 3. Selector identity and energy bound for a single occurrence
Assume the fixed rational grid of section 5 of audit 015. Let p,q be positive demand/supply masses and supply graph connected. Grid alternatives have q-norm<=lambda, with sqrt(J)<lambda<lambda'<sqrt(J') and metric support domination for every modular point. Fix common grid denominator d_grid and apply section 1 at template multiplicity m/d_grid with m an integer multiple of d_grid. The ordinary supply word concatenates at most m/d_grid alternatives, each with integral widths d_grid u and norm<=d_grid lambda. Minkowski gives q-norm<=lambda m, independent of selected word. Choose ordinary selector rate sufficiently small that selector length s (ceil log_2 of number of ordinary terms plus two reserved prefixes) obeys lambda+(s/m)||1||_q<=lambda' for all large fixed m, by the ordinary bound in section 1. Each correction chooses a high/low prefix and a fixed suffix of at most ceil(Mm/d_grid)+1 bits, padded canonically to common length; no supply payload is used. This extra length <=C m with structural C. Invalid codes reject and duplicate terms receive distinct numbers. Scalar exponent is stored per code, not reproduced once at each endpoint. This avoids any dependence of correction selector length on c_L,c_H.

For demand integer vector b with ||b||_p=B>0 round b/B upwards to grid v. Put u_b=ceil(B/m), concatenate u_b templates, so total demand width mu_b v >= b componentwise. Include at each end of each demand edge the exact pinning table: accept padded string precisely (original bits, all-zero extras). Contraction of padded equality equals original equality, with one lift per original label. For B=0 no templates needed. Ordinary assignments to unpadded labels are unchanged by this procedure; no factors from free unused bits.

A fine type is one numbered term (ordinary or one individual signed-coordinate correction). Fix a histogram of u_b types, including repeated types. Its counts give the total scalar exponent, per-edge concatenated supply payload length, total selector length, and high/low correction counts. Every supply edge transmits the same ordered sequence of selector codes, then its edge payload, with lengths determined by the histogram. At each vertex locally require all incident sequences identical, valid and matching the histogram; parse successive codes and associated fields. The code prefixes of fixed length identify ordinary or correction and determine whether the fixed suffix is present, so parsing is unambiguous. Connectedness implies that every accepted edge sequence is one common sequence at every vertex. Each ordered sequence of the specified histogram supplies exactly the corresponding term, with one copy of the sum over shared payload variables. Conversely each chosen ordered list and allowed payload yields one transmitted selector assignment. All local factors are signed ternary and pinning/check factors integral; sum over histograms produces exactly the admitted list of expansion terms, with scalar counted once in the outer sum. No extra combinatorial coefficient is required. The same argument on a disconnected supply would fail without separate synchronization. Fixed histogram means a fixed new wire format even though different histograms have different lengths. This proves the formal selector identity; computing arbitrary old table evaluations within later RAM bounds is a separate obligation.

Let f=m times total number of corrected templates (both types), so f<=mu_b<=B+m; weight d_grid converts m/d_grid to m in section 2. Supply width norm, including selector bits on every edge, is <=lambda' mu_b+C||1||_q f <=lambda' B+lambda' m+Cf||1||_q. With a=lambda' and slack D=J'-a^2>0, use 2a B y<=D B^2+(a^2/D)y^2 for y=a m+C||1||_q f. Hence
 ||w_sup||_q^2 <= J' B^2 + (1+a^2/D) 2 max(a^2,C^2||1||_q^2)(m^2+f^2).
This gives an explicit structural loss coefficient independent of template accuracy, m and later K,z. In particular all field widths are O(B+m) for fixed graph (square roots of edge masses are constants). If widths B<=h^C for fixed exponent, histogram count entries <=u_b are O(log h) bits each. Number of fine types is fixed **after** selecting rates and fixed scale m, possibly huge depending on rates; not uniform if rates or m vary with h. Given fixed tables and rational masses, integer count arithmetic and scalar totals use polylog(h) bit operations with constants depending on fixed template choices. This does not yet justify dictionary size and uniform work caps when templates vary between rounds.

## 4. Exact common slot layout and degree regularization
[ET] compressor-appendix.tex packing lemma; [AR] 3154–3226. Assume a finite directed multigraph of bases, no loops, d outgoing/incoming slots, d power of two. Every base arc matches lanes by a fixed XOR translation. Sufficient lanes available; all consumed coordinates below depend only on d. Greedy color the underlying undirected graph with 2d+1 colors (at most 2d neighbors). Split lane into (U,h,j,g), where U has one bit per color, h in d outgoing slots (binary), j in tags of power-of-two size J, g remaining lanes. Let K=2^(2d+1)d and Q=3K/4. A position is thick if its own color bit is 1, thin otherwise. For each arc and source tag j, remaining lane g, as U,h vary, the two endpoint color bits involve distinct independent U coordinates, translated by constants. Thus each endpoint type (thick/thick, thick/thin, thin/thick, thin/thin) occurs K/4 times. If h is fixed at either end the counts are K/(4d), since XOR is a bijection and slot coordinate independent of U.

Pack all thick positions at a given base/tag/remaining lane into one new position. If P old positions then P'=P/K (with each new position receiving K/2 thick positions). On each outgoing arc with these source j,g concatenate K/4 thick-thick wires into its one AB bundle, using source order at both ends. Every remaining arc has a thin endpoint: designate that endpoint C if unique, and otherwise choose its source C. Other endpoint D. Each thin position (x,U,h,j,g) is assigned a single bundle at source (x,j XOR phi_x,g), outgoing slot h for some tag offset phi_x. Use this assignment for all its C occurrences. In that bundle the outgoing arcs of C supply d*(K/(2d))=K/2 motifs, incoming arcs from thick points supply d*(K/(4d))=K/4, so exactly Q CD demands per AB bundle. Every old wire is included once. Designating C for each remaining wire does not require D to be thick.

Offsets enforce distinct new bases. For base x set L_x={0} union the outgoing arc tag translations, |L_x|<=d+1. For C at x,j and D at y,j XOR tau on their old arc (either orientation; translations are their own inverse), AB tags belong to j XOR phi_x XOR L_x. Thick D's new tag is j XOR tau; thin D's possible images in either layout have tags j XOR tau XOR phi_y XOR L_y. Impose for each incidence
 phi_x notin tau XOR L_x,
 phi_x XOR phi_y notin tau XOR L_x XOR L_y.
These are sufficient to separate the tags even if the underlying bases coincide after movement. Greedy in base order: forbid at most 2d(d+1) values from first constraints, at most 2d(d+1)^2 values from second involving already set neighbors; no self-neighbor. Choose power-of-two J larger than their sum. Constraints are symmetric in second form and all incidences checked. Thus A,B,D* (new image of D) have distinct bases; A,B already differ in old base. Greedy choices depend only on bounded incidence lists and tag translations, not lane data.

Layout 1 sends every thin point to A of its assigned bundle, layout 2 to B. Thick points stay packed. Thus each old point has one image in either layout, every C maps correctly, D* is determined even when D plays C elsewhere. At each new position d bundles start and d end, so A and B roles each occur dQ times. Thick D roles derive from mixed arcs in both directions, 2d*K/4=dK/2. Thin D roles derive exactly from thin-thin incoming arcs (D is old destination); before placement they total dK/4 per given base,tag,g and K/4 in each slot h. Layout 1 permutes tags on the same base, preserving count. Layout 2 sends each h slot along its base arc, with unique source tag/g for each destination, so d incoming arcs each carry K/4 such roles. Thus D* count dQ in both layouts. The remaining g translations commute with bundle assignment and placements; motif identity depends on width and maps but the combinatorial slot list does not.

For each motif use six-point supplies of audit 015 with G1=(AC,AM,CM,DN), G2=(BC,BN,CN,DM). Layout 1 places C,M at A, N at D*, so only edges G2 survive. Layout 2 places C,N at B, M at D*, only G1 survive. All three role bases distinct; no extra surviving loops. Select layout once globally after histograms/widths fixed (same expansion before choosing either), smaller total surviving energy <=half of full supply energy. This remains an equality of contracted terms because the wire expansion is an identity in the separate half-wire coordinates; relocating whole old vertex factors and summing internal labels does not replace any index equality except through that identity. Repositioning all occurrences of a given old tensor together is essential; previous reasoning without the common placement was insufficient.

Mass and rounding: old p=1/(Pd). Concatenate K/4 thick-thick wires of total width w into AB bundle, then split evenly into Q integer pieces of mass p/3. Since Q/3=K/4, their ideal total energy w^2/(Qp/3) <= old energy by Cauchy–Schwarz. For n integer pieces differing by at most one whose mean is w/n, the sum of squares exceeds w^2/n by n theta(1-theta)<=n/4 (theta fractional part). Thus rounding costs <=3Q/(4p) per bundle. P'd bundles, all remaining wires keep mass p, so total demand energy <=Y^2+O_d(P^2). For each motif section 3 scales by 1/p when relative masses are multiplied by p; with O_d(P) motifs the full supply energy <=J'_s Y^2+O(P^2 m^2+P sum f^2) (absorb the previous rounding since m>=1). Select half as above.

New degree d' a large fixed power of two, p'=1/(P'd')=p Kd/d'. For each surviving type e with relative mass q_e use r_e=floor(p q_e/p') slots, choose d' large enough r_e p'>=(1-delta_0)p q_e>0. Orient each type consistently by role. Since each of A,B,D* occurs dQ times per position, the outgoing and incoming count both equal dQ sum_{e in surviving group} r_e <=dQ p*(4/3)/p'=d'. Pad deficits by zero-width arcs to next tag at same old base and remaining lane; next tag is a permutation of tag bases and J>=2 so no loops. Split payload evenly; rounded energy <=w_e^2/(r_e p')+r_e/(4p'), multiplicative loss <=1/(1-delta_0) and O(P^2) total extra rounding at fixed degrees. The exact field decomposition and local contraction preserves term value. New unweighted slots can be listed by motif's CD-arc identifier, type and subdivision, sorting incoming and outgoing lists separately relative to lane zero (displacements transport by g translations). Padding has prescribed order. All per-position list lengths depend only on fixed degrees, not actual lane widths. Tag cyclic successor acts on the new base index rather than remaining XOR lanes. Thus after regularization the new graph is again of the required form. Combining gives
 Y_new^2 <=rho Y^2+O(P^2 m^2+P sum f^2),  rho=J'_s/[2(1-delta_0)]<1.
This certifies the local shrink in the presence of correction-width charges, conditionally on the template comparator. The sum of correction doses and correction energy are not yet controlled by this estimate alone.

## 5. Exact bounded tests
Python 3 standard library, no cryptography or external targets. Test common layouts on cyclic regular directed bases with fixed-seed full lane translations, d=1,2. Count all bundles, actual CD motifs, role distinctness checks for both layouts, role multiplicities and remaining-lane equivariance. Test two-error truncation by independently expanding all 3^3 scalar terms of each template product, including old settings at both ends of the exponent window. Synthetic scalar factors X in {0,1}, high lattice of very large integers and dyadic low coordinates; verification is of grouping/truncation only, not spectral comparison or efficiency.
```python

from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
from math import floor

rng=Random(16021)
def slots(d):
    B=2*d+1; K=2**B*d; Q=3*K//4
    J=1
    while J<=2*d*((d+1)+(d+1)**2): J*=2
    arcs=[(x,h,(x+h+1)%B,rng.randrange(K),rng.randrange(J),rng.randrange(2))
          for x in range(B) for h in range(d)]
    out={(x,h):(y,a,b,c) for x,h,y,a,b,c in arcs}
    # Incident arcs, with XOR displacement identical in the reverse direction.
    inc=[[] for x in range(B)]
    for x,h,y,a,b,c in arcs:
        inc[x].append((y,b)); inc[y].append((x,b))
    L=[{0}|{out[x,h][2] for h in range(d)} for x in range(B)]
    phi={}
    for x in range(B):
        bad={t^s for y,t in inc[x] for s in L[x]}
        bad|={phi[y]^t^s^v for y,t in inc[x] if y in phi for s in L[x] for v in L[y]}
        phi[x]=next(v for v in range(J) if v not in bad)
    def thick(x,u): return ((u//d)>>x)&1
    def pack(p): x,u,j,g=p; return x,j,g
    def bundle(p):
        x,u,j,g=p
        return x,u%d,j^phi[x],g
    def endpoints(key):
        x,h,j,g=key; y,a,b,c=out[x,h]
        return (x,j,g),(y,j^b,g^c)
    def place(p,layout):
        return pack(p) if thick(p[0],p[1]) else endpoints(bundle(p))[layout]
    tt=Counter(); other=Counter(); cnt=[Counter(),Counter()]
    n=0
    for x,h,y,a,b,c in arcs:
        for u,j,g in product(range(K),range(J),range(2)):
            p=(x,u,j,g); q=(y,u^a,j^b,g^c)
            t,s=thick(x,u),thick(y,u^a)
            if t and s: tt[x,h,j,g]+=1; continue
            C,D=(q,p) if t else (p,q)
            key=bundle(C); other[key]+=1
            A,Bb=endpoints(key)
            for layout in (0,1):
                Dp=place(D,layout)
                assert len({A[:2],Bb[:2],Dp[:2]})==3
                assert place(C,layout)==(A,Bb)[layout]
                for name,v in zip(('A','B','D'),(A,Bb,Dp)):
                    cnt[layout][name,v]+=1
                # Translation in remaining lane commutes with placement.
                flip=lambda v:(*v[:-1],v[-1]^1)
                assert place(flip(D),layout)==flip(Dp)
            n+=1
    keys=set(product(range(B),range(d),range(J),range(2)))
    assert set(tt)==set(other)==keys
    assert set(tt.values())=={K//4} and set(other.values())=={Q}
    positions=set(product(range(B),range(J),range(2)))
    for c in cnt:
        assert set(c)==set(product(('A','B','D'),positions))
        assert set(c.values())=={d*Q}
    return len(keys),n,2*n

# Source digit truncation, with explicit cancellation of arbitrarily
# large high components before bounding the excessive-low sum.
def p2(e): return F(2)**e
def mul(xs):
    r=F(1)
    for x in xs:r*=x
    return r
ms=(1,1,2); weights=(1,2,1); U=4;b=1;z=3;delta=F(1,2)
cL=24; M=3;cH=160
assert cL*delta/max(weights)>=5*b+1
assert cH*delta/max(weights)>=(cL+M)*b+3*b+2
def digits_trial():
    H=F(0); L=F(0); kept=F(0); original=F(0)
    for j in (-20,-5,0,3):
        X=[F(rng.randrange(2)) for m in ms]
        G=[p2(cH*m)*rng.randrange(-8,9) for m in ms]
        l=[p2(-cL*m)*rng.choice((-1,0,1)) for m in ms]
        Z=[x-g-a for x,g,a in zip(X,G,l)]
        sign=rng.choice((-1,1)); scalar=sign*p2(j)
        original+=scalar*mul(X)
        if j>=z:H+=scalar*mul(X);continue
        if j<-z-(b+2)*U:L+=scalar*mul(X);continue
        for types in product(range(3),repeat=len(ms)):
            term=scalar*mul((Z,G,l)[t][i] for i,t in enumerate(types))
            if sum(m*q for m,q,t in zip(ms,weights,types) if t==2)>delta*U:L+=term
            elif sum(m*q for m,q,t in zip(ms,weights,types) if t==1)>delta*U:H+=term
            else:kept+=term
    assert original-kept==H+L
    assert (H/p2(z)).denominator==1
    assert abs(L)<=p2(-z)
    return 1
print("slot layouts (bundles, motifs, role-distinctness checks)",[slots(d) for d in (1,2)])
print("two-error grouped scalar identities",sum(digits_trial() for _ in range(60)))
```
Output:
```
slot layouts (bundles, motifs, role-distinctness checks) [(96, 576, 1152), (1280, 61440, 122880)]
two-error grouped scalar identities 60
```
Total 1,376 bundles, 62,016 CD motifs, 124,032 role-distinctness checks. All other assertions passed. Scale remains small enough for reproducibility in seconds.

## Next / remaining
Next read [AR] 3227 onward, specifically degree restoration with correction terms, dose bounds, repacking while preserving open intervals and the round-wise path-count/precision ledger. Audit 015 already proved the port-graph metric estimate; the concrete slot assignments and two-error selectors above now give the shrink's conditional local energy bound. Must prove the required cutoff budget, control concentrated f^2 and all intermediate widths/work, and then the complete acceleration theorem. No modular-flat dimension induction, general [36] comparisons, field-extension descent, packet law (4.108) or BSD solution is asserted. No decisive global gap or professor decision required.
