# 087 — Iwahori-stable Taylor profiles: sharper arithmetic criterion

Date 2026-12-26 (America/Chicago). Continuation of audit 086. **Independent finite-module lemmas and conditional extension to the candidate**; no BSD proof claim. Historical baseline through 2026-12-18 unchanged.

## Source ledger and scope

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log 2026-12-25 (1abdd98de6cb559d69e63964ce790c8a14967ab9), audit 086 (59a3aa4f60767ae2daffe176e007d717b879e199). Uploaded BSD manuscript SHA-256 still 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; text extraction confirms Taylor-coefficient arguments (e.g. early discussion of functionals concentrated at points). They are not automatically the same as the following auxiliary proof; no transfer assumed.

Candidate pinned at [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/ModP/SpectralMeasure/OsculatingCurve.lean blob 378b1366e39632d3d6cd2a9eafffdce7f5b2276f, 215–498 (Taylor flag, chart, Iwahori stabilization, scaling and orbit comparison), 128–142 (interlacing).
- src/Lib/Polynomial/ProjectiveLine/JetFamily.lean a2b898700a6e4c5b7546cb03be4a2b82e49bc25f, 74–94, 105–146 (transpose, representation and charts); JetMatrix.lean eb5b51a1a7687137cfc0ea2551ab97ae84364, 135–167 (composition, coefficient formula and divisibility); Expansion.lean 8eafadd9b1280e536c5d777d602f200779bcbf67, 25–35 (general coefficient divisibility).
- src/New/ModP/SpectralMeasure/Orbit/Scalars.lean 5f1b22d6ae2daa18555ebad7aa3920e9d0fc3386, 202–217, 240–268 (Witt module stability and matrix law); src/New/ModP/DigitProfile/Integral.lean edf5ef17cf4bec98a32853856f97c02a4da4e71a, introductory boundedness and integrability.
- Downstream src/New/Lift/DigitPoint/ParabolicDegree.lean 1bef72fd8412b3ef633d58d91629e6caba88a1a1, introduction, 63–85, theorem names 169 and 225, application at 201; next audit, not verified yet.

Historical literature independently checked: Dvir, Kopparty, Saraf, Sudan, *Extensions to the method of multiplicities, with applications to Kakeya sets and mergers*, 2009 version, §2.1 Definition 2.1 ([author-hosted text](https://people.csail.mit.edu/madhu/papers/2009/merger-eccc.pdf), [MIT record](https://dspace.mit.edu/entities/publication/c8c8322c-3385-4b4c-8cab-2caf96f3c8d3)): Hasse derivative is defined by coefficient extraction from P(X+Z) over a field, with binomial coefficients; no factorial division in positive characteristic. Our ring-level identity below follows directly from binomial expansion, not a field-only extension assumed without proof. Iwahori terminology checked against Stefano Morra's [author-hosted collected papers](https://www.math.univ-paris13.fr/~morra/Incollamenti.pdf), pp. 58 and following, and [GL2 lecture notes](https://mat.uab.cat/~masdeu/research/notes/modpLanglands.pdf), chapter 3, p. 26: upper triangular mod p convention, with triangular-diagonal factorization; here the conjugate lower triangular convention fixes 0. Lecture notes substantiate the Iwahori example only, not a general compact subgroup factorization. The precise date/version of the live PDFs is not established; keep them as contextual links, not new date-pinned baseline claims. Proof below is elementary and does not rely on their other assertions.

## 1. Coefficient-level reconstruction (independent)

Let R=Z/p^n Z, p prime, n≥1 (the same divisibility proof works over a commutative ring and a principal ideal). Write g=[[a,b],[c,d]]. Define S(g)_(l,m)=[X^l](b+aX)^m(d+cX)^(r−m) for 0≤l,m≤r. This is the coefficient matrix of substitution on degree-r homogeneous binary forms, dehomogenized at Y=1; no factorial denominators. The character action is C(g)=S(g)^T, so the row is m, column l. Composition of substitutions reverses order, thus C(gh)=C(g)C(h); invertible g gives invertible C(g). This matches JetMatrix 135 and JetFamily 75. This transpose matters: the ordinary coefficient action would have opposite divisibility directions.

If b∈pR, every term of [X^l] has at least max(m−l,0) factors b, because at most l factors aX can occur from the first m factors. Thus C(g)_(m,l) is divisible by p^max(m−l,0). The argument works without assumptions on binomial coefficients mod p, and also proves the general Expansion 25 coefficient lemma by counting constant factors in c(X)^m (other factor only contributes nonnegative powers). For the finite chart translation T(s)=[[1,s],[0,1]], the original action has c=0,d=1, S(T(s))_(l,m)=binom(m,l)s^(m−l) for l≤m, zero otherwise. T(s)T(t)=T(s+t). Inversion exchanges orders l and r−l. In particular reducing the Taylor coefficients commutes with every unital ring reduction, including at infinity, by the integral polynomial formula.

For profiles A_l(j) with zero tail, the interlacing chain implies A_l(j+max(m−l,0))≤A_m(j): if m≤l use row monotonicity; otherwise repeat the adjacent digit-shift inequality m−l times. Candidate Scalars 249–268 then yields Iwahori invariance conditionally on the represented-module/Witt action. This is the exact algebraic step used in OsculatingCurve 322–341, not a norm approximation.

## 2. Exact sharper criterion on finite diagonal modules

New lemma. Let I={g∈GL2(R): b∈pR}. For integer vector L=(L_0,...,L_r), 0≤L_m≤n, define the coordinatewise submodule Z_L=⊕_m p^(n−L_m) R e_m (length L_m). Truncate all valuations at n, so v_p(0)=n for coefficients in R. Define nonnegative edge costs w_(m,l) from l to m:
    w_(m,m)=0;
    w_(m,l)=min(n,m−l+v_p(binom(m,l)))   if m>l;
    w_(m,l)=min(n,v_p(binom(r−m,l−m)))   if m<l.
Then C(g) Z_L=Z_L for all g∈I **iff** L_l−L_m≤w_(m,l) for every m,l.

Proof. Entry h sends p^(n−L_l)R into p^(n−L_m)R iff L_l−L_m≤v_p(h), including the zero-entry case. Since det g unit and b∈pR, a and d are units. Factor
    g=[[1,0],[c/a,1]] diag(a,d−cb/a) [[1,b/a],[0,1]].
Both diagonal entries unit; the upper parameter belongs to pR. Diagonal actions preserve every Z_L. For U(z)=[[1,z],[0,1]], C_(m,l)=binom(m,l)z^(m−l) if m≥l and zero otherwise. For L(z)=[[1,0],[z,1]], C_(m,l)=binom(r−m,l−m)z^(l−m) if l≥m and zero otherwise. Taking z=p and z=1, respectively, gives the smallest possible valuations in the two families (truncated at n), hence necessity and sufficiency of the stated inequalities for the generators. Their inverses have parameters −z, and the factorization plus representation property gives equality for the whole I. No classification theorem required.

If rows of nonnegative finite profiles are antitone in j, set length L_l(λ)=#{j:A_l(j)≥λ} for λ>0. Interlacing is equivalent to 0≤L_l(λ)−L_(l+1)(λ)≤1 for all λ. In this situation L_l−L_m≤max(m−l,0), which implies the exact criterion. If r<p, all relevant binomial coefficients are p-units, and conversely the criterion forces those adjacent inequalities. For r≥p, interlacing can be strictly stronger than needed. Example p=2,n=1,r=2, L=(0,1,0) is I-stable yet noninterlaced: the potentially troublesome lower-shear coefficient for m=0,l=1 is 2, hence zero. This is a counterexample to *necessity* of interlacing in the finite representation, not to the candidate's sufficient condition. Without any condition the assertion fails: r=1,n=1,L=(0,1) fails under lower shear 1; r=1,n=2,L=(2,0) fails under upper shear p.

Conditional strengthening of the candidate: if A_l(j+w_(m,l))≤A_m(j) for all j,μ, then the same factorization over W(K) (units detected modulo p) and Scalars 249 apply to each triangular generator; entries with w=n act trivially by the p^n annihilation. Diagonal units preserve each coordinate family by Scalars 208. Thus the stabilizer and residue-orbit conclusion extend to this potentially larger class, provided the candidate's module and matrix interface holds. Necessity proved only for the explicit finite diagonal modules above. Also the later degree bound uses interlacing to get nonnegative gaps; weakening interlacing *only* for stabilizer does not establish the final osculating-degree theorem for this larger class.

## 3. Least diagonal enlargement and greatest diagonal restriction

New constructive lemma. Define D_(m,l) as the shortest directed path cost from l to m using w, with zero identity path. Costs are nonnegative integers, so a minimizing path can be chosen simple (length at most r edges), and D≤w. The exact stability inequalities for w are equivalent to those for D (sum along each path).

For any L in [0,n]^(r+1), put
    L^+_m=max_l(L_l−D_(m,l)),
    L^-_m=min_l(L_l+D_(l,m)).
These are respectively the least stable diagonal length vector above L and greatest stable one below L. Indeed the zero path ensures L^-≤L≤L^+ and every component stays in [0,n] (nonnegative costs). The triangle inequality D_(m,l)≤D_(m,k)+D_(k,l) proves L^+_k−L^+_m≤D_(m,k); D_(l,k)≤D_(l,m)+D_(m,k) likewise gives L^-_k−L^-_m≤D_(m,k). Every stable E≥L satisfies E_m≥E_l−D_(m,l)≥L_l−D_(m,l) for all l; the dual argument yields E≤L^- for stable E≤L. This gives exact finite correction costs: log_p|Z_(L^+)/Z_L|=Σ(L^+−L) and log_p|Z_L/Z_(L^-)|=Σ(L−L^-), no approximation. Shortest paths can be computed by Floyd-Warshall in O((r+1)^3) integer operations; this is a bound on diagonal closure, not all possible (nondiagonal) invariant modules.

## 4. Residue orbit and chart transformation (conditional vs elementary)

If g,g' in GL2(W(K)) send 0 to the same residue projective point, u=g'^{-1}g fixes 0 modulo p; its (0,1) entry vanishes mod p since invertibility excludes a zero second column. Hence u∈I. From C(u)Z=Z (inverse gives reverse inclusion), C(g)Z=C(g')Z. This elementary group implication plus candidate's represented stabilizer establishes the exact chart independence, not merely equality of norms. For ordinary finite diagonal modules it is unconditional over R, with projective points over F_p.

For a Teichmüller unit q=[t], D(q)=diag(q,1) acts diagonally by q^l and fixes the digit subspace Z. Matrix identity D(q)T(1)=T(q)D(q) gives C(D(q))C(T(1))Z=C(T(q))Z, matching OsculatingCurve 306–313. If F is an integral lift of the finite Taylor chart (translation or inversion), and its residue sends t to t', then F T([t]) and T([t']) send 0 to the same residue point. Stabilizer argument gives equality of their images. This handles inversion at 1 as well; the candidate only needs t,t' nonzero finite for the stated orbit comparison. Family covariance (277–280) and the scalar orbit representation (Scalars 202) give the HN orbit identity in 454–470 **conditionally**; reduction of the chart matrix itself needs no geometry. Exact equality is stronger than an estimate, but no assertion that arbitrary modules admit the requisite action.

Explicit scale: bounded nonnegative profile A with common bound M and window 1<hμ≤p (h>0) has δ=hμ/p^n>1/p^n on the window. If M>0, c=min(1,1/(p^n M))>0 gives cA≤δ; if M=0 take c=1. Outside the window A=0. This proves the numerical rescaling part of 403–414 under boundedness, which the candidate's DigitProfile.Integral introduction states. Merely square-integrable support in that window would not suffice: e.g. A(μ)=(μ−1/h)^(-1/4) there is L²(dμ/μ) but unbounded at the left endpoint. Boundedness is essential for this particular uniform scaling, not just finite measure.

Finally, for rising weights a, triangular Taylor translation and inverse preserve the corresponding profile (241–246, conditional family matrix law and isometry), so <x_1(A),ζa>=<ζA,ζa>. The inversion fixes the point 1, and thus x_1(A); applying the same isometry exchanges d and d∘rev. Add the two inner products, then apply the cone's superadditive pairing with ζ(a+d∘rev), using additive flat profile representation, to obtain the inequality at 477–491. This reconstructs the chart/inner comparison as a logical chain. Earlier audit 086 traced the subsequent local and global HN-degree inequalities; the full cone and Witt-action construction still require verification.

## 5. Reproducibility evidence

Exact finite test (no real cryptographic target): p,n pairs (2,1),(2,2),(2,3),(3,1),(3,2),(5,1); r=0..4. Exhaust all I matrices and all diagonal length patterns. Compute minimum observed valuation at each entry over the entire group, which checks the exact elementwise ideal criterion without looping all vectors in each submodule. Compare with two-shear criterion; compare extrema with every stable length vector. Python 3.12.16; no extras, no roundoff. Output:
    matrix checks, diagonal patterns, extremum checks, stable patterns, noninterlaced stable: [8050, 2276, 2276, 370, 145]
Counts aggregate over different rings/degrees and are not independent statistical trials.

```python
from itertools import product
from math import comb
def vp(x,p,n):
    if x==0:return n
    v=0
    while x%p==0 and v<n:x//=p;v+=1
    return v
def mat(g,r,q):
    a,b,c,d=g
    return [[sum(comb(m,i)*a**i*b**(m-i)*comb(r-m,l-i)*c**(l-i)*d**(r-m-l+i)
                 for i in range(max(0,l-r+m),min(m,l)+1))%q
             for l in range(r+1)] for m in range(r+1)]
def weights(p,n,r):
    return [[min(n,(m-l)+vp(comb(m,l),p,n)) if m>l else
             vp(comb(r-m,l-m),p,n) if l>m else 0
             for l in range(r+1)] for m in range(r+1)]
def stable(d,w):
    return all(d[l]-d[m]<=w[m][l] for m,l in product(range(len(d)),repeat=2))
def interlaced(d):
    return all(0<=a-b<=1 for a,b in zip(d,d[1:]))
counts=[0,0,0,0,0]
for p,n in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
    q=p**n
    G=[g for g in product(range(q),repeat=4) if g[1]%p==0 and (g[0]*g[3]-g[1]*g[2])%p]
    for r in range(5):
        w=weights(p,n,r)
        observed=[[n]*(r+1) for _ in range(r+1)]
        for g in G:
            M=mat(g,r,q)
            for m,l in product(range(r+1),repeat=2):
                observed[m][l]=min(observed[m][l],vp(M[m][l],p,n))
            counts[0]+=1
        # Direct group condition tests all diagonal submodules using minimum valuation per entry.
        ds=list(product(range(n+1),repeat=r+1))
        good=[d for d in ds if stable(d,w)]
        for d in ds:
            assert stable(d,w)==stable(d,observed)
            if interlaced(d):assert stable(d,w)
            if r<p:assert stable(d,w)==interlaced(d)
            counts[1]+=1
        D=[row[:] for row in w]
        for k,m,l in product(range(r+1),repeat=3):
            D[m][l]=min(D[m][l],D[m][k]+D[k][l])
        for d in ds:
            hi=tuple(max(d[l]-D[m][l] for l in range(r+1)) for m in range(r+1))
            lo=tuple(min(d[l]+D[l][m] for l in range(r+1)) for m in range(r+1))
            assert stable(hi,w) and stable(lo,w)
            assert all(a<=b<=c for a,b,c in zip(lo,d,hi))
            for e in good:
                if all(a<=b for a,b in zip(d,e)):assert all(a<=b for a,b in zip(hi,e))
                if all(a<=b for a,b in zip(e,d)):assert all(a<=b for a,b in zip(e,lo))
            counts[2]+=1
        counts[3]+=len(good)
        counts[4]+=sum(not interlaced(d) for d in good)
assert stable((0,1,0),weights(2,1,2))
assert not interlaced((0,1,0))
assert not stable((0,1),weights(2,1,1))
assert not stable((2,0),weights(2,2,1))
print("matrix checks, diagonal patterns, extremum checks, stable patterns, noninterlaced stable:",counts)
```

## Next

Audit New/Lift/DigitPoint/ParabolicDegree.lean 86–225: precise local absorption/error conditions, existence of simultaneous comparison profiles, application of the finite-prime HN-fibre bound, and whether the limit/error uniformity needed for the number-field lift is justified. No Lean/lake executable was available; no kernel-level verification. Candidate non-tree seed, ERH and BSD remain independently unestablished. No decisive global gap or counterexample to BSD found. 
