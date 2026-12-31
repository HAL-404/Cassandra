# Audit 221 — crossing length, short bars, and substitution on common quotients
Date: 2026-12-31 (continuation of audit 220). Read charter, current log and audit 220 before proceeding. Candidate: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, December 19, 2026 manuscript, printed/PDF pp.496–498 (§7.7, (7.14)–(7.19), Prop.7.52); dependencies pp.115–117 (Lemma 3.87, Def.3.89), pp.421–423 (Prop.7.7), pp.432–433 (Thm.7.12 and Def.7.14). Uploaded PDF SHA-256 recomputed: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Next §7.8.1–2, not a new start.

## 1. A local ring lemma for the length product in Lemma 3.87
The manuscript uses station bases f=p-[u], g=p-[v] with valuation of u strictly greater than that of v>0, in a Witt/Teichmüller model. We independently prove the regularity and filtration calculation in the following ordinary model, without assuming Noetherianity.

Let V be a perfect characteristic-p valuation domain, with a rank-one valuation v_V written additively, and A=W(V). Assume u,v nonzero nonunits with v_V(u)>v_V(v). Thus u=vw, w in the maximal ideal. Historical Witt vector properties: A is p-torsion-free, p-adically complete and separated, A/p=V, and Teichmüller lifts are multiplicative. An element whose image mod p is nonzero is a nonzerodivisor: if az=0, reduction gives z divisible by p; cancel p and repeat, then separatedness gives z=0. In particular f,g,[v] are nonzerodivisors.

The difference f-g=[v](1-[w]), the second factor a unit since 1-w is a unit in V and A is p-adically complete. Moreover [v] is a nonzerodivisor in A/(f): if [v]a=f b, reduce mod p to get a+[w]b=0 mod p, hence a+[w]b=pc. Multiplying by [v] and using the original equality gives p[v]c=pb, so b=[v]c, a=fc. For A/(g) take w=1 in this last argument. It follows that g mod f and f mod g are nonzerodivisors (each equals ±[v] times a unit). The simple quotient is A/(f,g)=A/(p,[v])=V/(v). For a digit restriction g=p use instead g mod f regular: pa=fb implies b=pc by reduction, then a=fc; f mod p regular because V is a domain. Simple quotient then V/(u).

For a,b positive integers, these mutual regularities imply a filtration of A/(f^a,g^b) with ab successive factors isomorphic as A-modules to A/(f,g). Indeed g acts injectively mod f^a by induction: gx in (f^a) implies x=fy by reduction mod f and then gy in (f^(a-1)) by cancellation. The g-power filtration of A/(f^a,g^b) therefore has b layers isomorphic to A/(f^a,g); cancel powers of g in A/(f^a) to verify each isomorphism. The f-power filtration of each layer similarly gives a simple factors. This proves the module filtration outright, and the valuation-length identity ab*v_V(v) conditional only on the specified additive valuation length assigning v_V(v) to V/(v). Ordinary module length of the latter may be infinite for nondiscrete V; do not replace valuation length by composition length. The local generalized category in [34] still has to identify these module layers with the manuscript's legal reduction lengths. Regularity is essential: in k[[x]], f=g=x gives length min(a,b), not ab.

There is a separate exact ring identity: (f-g)^(a+b-1) belongs to (f^a,g^b) by expanding (each term either has f-power >=a or g-power >=b). Hence [v]^(a+b-1) vanishes on the station quotient; for digits [u]^(a+b-1) vanishes. This even improves the manuscript's a+b bound by one, but the larger bound avoids edge/rounding issues. Sharp in general: in k[x,y]/(x^a,y^b) the power (x-y)^(a+b-2) need not vanish (in characteristic zero its unique surviving term is nonzero). This is not a counterexample to the candidate.

## 2. Crossing integral and truncation depth (Lemma 3.87, pp.115–116)
Fix a standard prime p, two strictly ordered disjoint positive frequency bands with log lengths <log p; write s_i=p^j r, s_j=p^(j+k) r, 1<r<p, k>=1 on a common open piece. Each band has at most one shell lift for each r. Put g_i=p^(-j)log p, g_j=p^(-j-k)log p, so g_i>g_j and g_j/r=log p/s_j. For integer exponents a=nt_i, b=nt_j, the local identity above under the valuation model gives n^2 t_i t_j g_j per coefficient. Given the manuscript's normalization dr/(n^2 r^2) and cancellation of N0[K:Q] coefficient count, integrating yields t_i t_j log p integral d log(s_i)/s_j. Since d log s_i=d log s_j on a crossing, with t_i=epsilon w_i, t_j=epsilon w_j the formula is (7.15):
 m_e=epsilon^2 w_i w_j log p (1/s_high,left - 1/s_high,right).
For rounded t_i=epsilon w_i+delta_i, t_j=epsilon w_j+delta_j, absolute error is <= log p * integral d log(s_high)/s_high * [epsilon(w_i|delta_j|+w_j|delta_i|)+|delta_i delta_j|]. For positive fixed weights and delta_i=o(epsilon) in the innermost limits, the relative error tends to zero. Degenerate interval has zero mass and is dropped. The frequency law normalized from the length density is indeed proportional to d log s_high/s_high, independent of the two fixed thicknesses. For instance p=11,k=2, low (1,3/2), t_i=t_j=1 yields log(11)/363 (Example 3.88). Exact and conditional on stated measure normalization, not evidence of the global evaluation/degree theorem.

For a bar truncating by an element of valuation nh*rho, rho>=r (rounded up), the binomial identity gives sufficient depth nh*rho >= (a+b)g_j (for two stations), as elements with at least that depth are multiples of the corresponding Teichmüller power if truncation is realized as stipulated. A convenient sufficient h is (t_i+t_j)log p/inf I_low, exactly the coarser bound in Lemma 3.87. Thus for fixed layout and prime a rational bar depth b_e <= K_e epsilon can be chosen, using slack and the inner rounding limits. K_e depends on weights, frequencies and log p; no uniformity in varying p/layout asserted. If a single bar per prime is required, the maximum of these constants over the fixed finite crossing list works, assuming availability at working precision. The local model alone does not establish Theorem 3.80's transition/specialization or relative legal quotient identification. At a fixed prime the usual decomposition of a number field into completions gives sum_{v|p}[K_v:Q_p]=[K:Q], so the place weights sum to one; this holds without requiring every residue field degree equal. Branch-label identification afterward uses the unramified Frobenius hypothesis.

## 3. Scalar invariance of references (Prop.7.52, p.497)
In a commutative local ring with residue field size q>2, any element a is a sum of two units: choose residue c avoiding 0 and residue(a), and lift; then both c and a-c are units. If q=2 and a is a unit, this is false (both units reduce to 1). For a nonunit in any local ring, a=1+(a-1) suffices. Given a balanced mask invariant under admissible simultaneous unit actions, the image of aC with a=u+v is inside uC+vC. In additive length the leakage of that sum outside C is <= the sum of the individual leakages, by the quotient dimension formula. Thus zero normalized unit leakages imply zero normalized scalar leakage. This needs the decomposition to be simultaneously legal across the local components, with admissible cost and weights; separate choices in infinitely many components do not by themselves establish legality. The proof invokes Prop.7.7 for equivariance, joins and comparable horizontal length. More explicitly, if the horizontal leakage of C∨aC outside C is h_err and frequencies on slot bounded above by s_max, its ordinary leakage <=s_max*h_err. For nonsingular a preserving length, reverse leakage equals forward leakage, so equality follows in strictification if h_err=0. Apply to numerator and denominator of admissible scalar quotient. This proves the implication conditional on legal unit actions, cost, and Prop.7.7; balance alone is not a proof of these properties.

## 4. Short-bar contraction lemma: additive-length proof (p.498)
For finite flags, use common score thresholds and define directed distance dplus(F,G) as integral of len(F[s]/(F[s] intersect G[s]))/ambient length. The equality with E(F-G)_+ follows from the two-flag intersection law (Def.3.89; no triple joint law). Suppose the reduction to a bar of depth b has ambient length b*mu_i and nested increment lengths scale by b, with order/image compatibility; suppose q is a quotient of length m_e>0. For cuts C,D, reduced C intersect D maps into qC intersect qD (we require only inclusion, not equality). Thus
 len(qC/(qC intersect qD)) <= len(reduced C / reduced(C intersect D)) = b len(C/(C intersect D)).
Integrate, swap C,D, and add, using unnormalized lengths. Then
 m_e d1(qF,qI) <= b mu_i d1(F,I) <= b mu_i rho(F,I).
The last inequality is Cauchy–Schwarz for the probability pair law. Mixture of places preserves the directed inequalities after weighting. If nested-increment scaling is only approximate, an integrated defect E adds to the right; it must be o(epsilon^3) after projection to a crossing to preserve the end result. A bound only using ambient slot length mu=O(epsilon) would yield o(epsilon^2) for rho=o(epsilon), insufficient after scaling by epsilon^-3.

For a fixed quotient, dplus(A,C)<=dplus(A,B)+dplus(B,C): quotient leakage of each upper cut is subadditive (len(A/(A intersect C)) <= len(A/(A intersect B))+len(B/(B intersect C)), using A intersect B intersect C, and injection (A intersect B)/(A intersect B intersect C) -> B/(B intersect C)). Integrate. Applying in both directions gives
 |dplus(F,T)-dplus(I,T)| <= d1(F,I)
and similarly for the second argument; the sharper bound is max(dplus(F,I),dplus(I,F)). A shared scalar shift of both compared arguments preserves d1. No joint law of three flags assumed. More generally the projection inequality holds for a measurable score partition by the same threshold integration (within the fixed cap and legal layer assumptions).

## 5. Crossing substitution with explicit scale constants (7.16)–(7.19)
Read Thm.7.12 p.432: references chosen before sublist, probabilities, tests; cap 10A, A-moderate degree, O(epsilon/b') RMS. Tests cap 12A with literal half-radius inclusion on both coordinates; target cap 4A and deep balanced lifts, equal ordinary and comparison means within o(epsilon); Y must be o(epsilon^2)-optimal for the *perturbed* global objective among cap 20A competitors in the inner limits for almost every stabilizer in outer filter. Keep these as prerequisites. The (7.18) penalty psi_r(d)=(d^2-(|d|-r)_+^2)/2 is H_r, not twice H_r. For one slot the original theorem does not require either stability hypothesis.

For fixed selected directed edge e:i->j, crossing integrand is dplus(Y_ie,F_je+u_j)-dplus(F_ie-r_i,F_je+u_j). Substituting ideal targets I changes the first term by at most d1(F_je,I_je), second by at most d1(F_ie,I_ie)+d1(F_je,I_je). These estimates are uniform in offsets, also with the source shift -r_i. Put delta_i=rho(F_i,I_i)/epsilon and B_ei=b_ei*mu_i/epsilon^2, similarly for j. Using epsilon^-2*kappa_i=p_i/(2D_i epsilon^3) and the short-bar bound, a finite-error estimate is
 |X(F)-X(I)| <= sum_{e:i->j} p_i/(2D_i) [B_ei delta_i + 2 B_ej delta_j].
Here each term may further be multiplied by the conditional probability of edge selection given i active; ignoring it is an upper bound. For p_i=0 define its contribution as zero; no conditioning on a null event needed. Count each open piece once, consistent with Thm.7.12; require unchanged choice of crossing under test substitution (depends on other activations, not realized flag). In fixed layout B_ei=O(1) because b_ei=O(epsilon), mu_i=O(epsilon); D_i fixed positive. Thus delta_i=o(1) in full iterated limit implies the claimed o(1). Quantitative generalization: if bar depth scales epsilon^a, slot mass epsilon^b, target gap epsilon^c, and coefficient epsilon^-3, sufficient power condition a+b+c>3, with little-o replacing equality. In source a=b=1,c=1 with little-o. Merely O(epsilon) proximity permits a bounded nonvanishing error, not negligible: for constant flags on a scalar quotient take F=epsilon, I=0, comparator T=0, normalized dplus difference epsilon, m_e=epsilon^2, coefficient epsilon^-3. The product is exactly one. This is a counterexample to weakening the proximity hypothesis, not to Prop.7.52.

Keeping L on actual outputs, insert the substitution in (7.4) and use nonnegative interpolation defect. This gives 0<=lambda(x_a-y_a)/epsilon^2-L+HV-X(I)+O(J0)+o(1), with original slot degree bound for O(J0). One-slot (7.17) is direct from Thm.7.12 without stability. We have not verified Thm.7.12, Prop.7.7 or the target constructions independently. The short-bar lemma resolves the elementary scaling issue conditional on length compatibility; the actual generalized integration/strictification remains an open dependency.

## 6. Sources and status
- Historical: Jacob Lurie, *Lecture 3: Untilting* (2018 course notes), Notation 4,6 and Remark 7, https://people.math.harvard.edu/~lurie/205notes/Lecture3-Untilting.pdf#page=2 . Checked the strict p-ring properties and Teichmüller lift; algebra above independently derived. Bhargav Bhatt, *Lecture notes for a class on perfectoid spaces* (2017), Cor.6.1.5 discussion p.44, https://public.websites.umich.edu/~bhattb/teaching/mat679w17/lectures.pdf#page=44 corroborates strict p-ring characterization.
- Stacks Project, Lemma 10.52.3 (tag 00IV), https://stacks.math.columbia.edu/tag/00IV, exact-sequence length additivity; Lemma 10.68.4 (00LJ), https://stacks.math.columbia.edu/tag/00LJ, regular sequence permutation for a finite module over a local Noetherian ring. Checked both statements. The latter cannot simply be applied to non-Noetherian W(V); the direct cancellation proof above avoids it. Ordinary length additivity is classical; it does not certify candidate's generalized valuation length.
- Candidate [34], *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, December 19 2026; source Sections 15.1.5, 16.1, 16.3 and 7.5 cited by Lemma 3.87 and Prop.7.7. Public author source located at https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026 ; attempted pinned raw PDF at https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf returned inaccessible via public search tool. Author README is not independent verification. No inference from conjectural general finiteness to BSD here. Historical baseline through December 18 unchanged.

## 7. Exact finite reproducibility
Python 3 standard library; no cryptographic targets. First test works in a finite polynomial model of the local algebra, not actual Witt vectors: after x=z-t^(m+k), the other station base is x+t^(m+k)-t^m; truncate by x^a and t^(m*(a+b-1)) using the local binomial/unit argument. The rank of multiplication by other base^b gives the dimension of its quotient. Then F2^3 tests all three-score flags and all seven nonzero linear maps to F2, checking projection leakage and two directed perturbations against each of the three one-dimensional flags. Remaining cases check two-unit residue counts and rational reciprocal-frequency rescaling. All exact; no floating-point computation.

```python
from itertools import product
from fractions import Fraction as Q
from math import comb

# Finite polynomial analog of the two-station quotient; char 3.
def rank3(rows):
    piv={}
    for row in rows:
        v=[x%3 for x in row]
        for j in range(len(v)):
            if not v[j]: continue
            if j in piv:
                c=v[j]; v=[(x-c*y)%3 for x,y in zip(v,piv[j])]
            else:
                c=v[j]; piv[j]=[(c*x)%3 for x in v]; break
    return len(piv)
n=0
for m,k,a,b in product(range(1,4),range(1,4),range(1,5),range(1,5)):
    # x = z-t^(m+k); second base x + t^(m+k)-t^m.
    # In the local completion 1-t^k is a unit.
    # t^(m*(a+b-1)) is killed by the sum of the defining ideals.
    T=m*(a+b-1)
    mon=list(product(range(a),range(T))); idx={v:i for i,v in enumerate(mon)}
    coeff={}
    for j in range(b+1): # x^j (t^(m+k)-t^m)^(b-j)
        for h in range(b-j+1):
            term=(j,m*(b-j)+k*h)
            coeff[term]=coeff.get(term,0)+comb(b,j)*comb(b-j,h)*(-1)**(b-j-h)
    rows=[]
    for i,l in mon:
        row=[0]*len(mon)
        for (j,t),c in coeff.items():
            if (i+j,l+t) in idx: row[idx[i+j,l+t]]+=c
        rows.append(row)
    assert len(mon)-rank3(rows)==a*b*m
    n+=1
print('two-station polynomial quotient cases:',n)

# All subspaces of F2^3 and 3-score flags.
V=frozenset(range(8)); O=frozenset((0,))
spaces=[]
for mask in range(1,256,2):
    s=frozenset(i for i in V if mask>>i&1)
    if all(x^y in s for x,y in product(s,repeat=2)): spaces.append(s)
dim=lambda s: len(s).bit_length()-1
flags=[(V,A,B,O) for A in spaces for B in spaces if B<=A]
def leak(f,g): return sum(dim(a)-dim(a&b) for a,b in zip(f,g))
def d1(f,g): return leak(f,g)+leak(g,f)
def parity(x): return x.bit_count()%2
def image(f,k):
    return tuple(frozenset(parity(k&x) for x in a) for a in f)
n=0
for k,f,g in product(range(1,8),flags,flags):
    pf,pg=image(f,k),image(g,k)
    assert leak(pf,pg)<=leak(f,g)
    assert d1(pf,pg)<=d1(f,g)
    # For any 1D test flag q, perturb either hinge argument.
    for q in ((frozenset((0,1)),)*j+(O,)*(4-j) for j in (1,2,3)):
        assert abs(leak(pf,q)-leak(pg,q))<=d1(pf,pg)
        assert abs(leak(q,pf)-leak(q,pg))<=d1(pf,pg)
    n+=1
print('F2^3 flags:',len(flags),'projection pairs:',n)

# Discrete exact finite-field analogue of the two-unit decomposition.
n=0
for p in (3,5,7,11):
    for a in range(p):
        choices=[u for u in range(1,p) if (a-u)%p]
        assert len(choices)==(p-1 if a==0 else p-2)
        n+=1
print('residue two-unit cases:',n)

# Integrals of reciprocal frequency under p^k scaling (factor log p omitted).
n=0
for p,k,a,b,wi,wj in product((2,3,5),(1,2,3),(1,2,3),(4,5),(1,2),(2,3)):
    q=p**k
    lo=Q(wi*wj,q)*(Q(1,a)-Q(1,b))
    hi=wi*wj*(Q(1,q*a)-Q(1,q*b))
    assert lo==hi
    n+=1
print('crossing integral rescaling cases:',n)
```

Observed output:
```
two-station polynomial quotient cases: 144
F2^3 flags: 66 projection pairs: 30492
residue two-unit cases: 26
crossing integral rescaling cases: 216
```
Total 30,878 cases (not individual assertions), all passed.

## 8. Next
Continue §7.8.1–7.8.2 pp.498–501: common gain array, (7.20)–(7.25), anchor jitter/insertion second moment, finiteness and row lower bound, Gaussian clipping and explicit parameter exponents. No decisive global gap established by this bounded audit. All-dimensional modular seed, AR/AH/SA, ERH, generalized category realization and final BSD rank remain independently unestablished. No public publication or cryptographic testing.
