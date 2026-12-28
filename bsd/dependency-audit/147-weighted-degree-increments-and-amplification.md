# Audit 147 — mesh degree increments and amplified intervals

Date: 2026-12-28 (Central). Continuation of audit 146; post-cutoff claims are audited, not accepted. No changes to the pre-2026-12-19 baseline.

## Sources and scope

- Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, PDF pp. 70–71 (§3.5.3, Definition 3.46, transition to §3.6), SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Re-extracted with pdftotext.
- [34], *Finiteness of Tate-Shafarevich groups of abelian varieties over number fields*, Dec. 19, 2026, public openai/math, pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, TeX blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52: [source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex#L40145). Lines 40185–40286 mesh/Prop.18.3; 40290–40806 proof; 32195–32273 interval witness/joint selection; 33461–33540 individual interval; 35574–35603 optimization; 40844–40921 start of simultaneous interval proof. Line references are to this pinned TeX.
- Historical comparator only (not proof of the new model): Percy Liang, Stanford CS221, Autumn 2018, [Games II, slides 54–56](https://web.stanford.edu/class/archive/cs/cs221/cs221.1192/lectures/games2-6pp.pdf#page=10), finite zero-sum minimax over mixed strategies using LP duality, attributed to von Neumann (1928). Verified statement and finite assumptions. Applying it internally requires the transferred finite real matrix setting; no claim that standard minimax establishes legal products.

## A. Proved scalar mesh and denominator estimates

Write B=B0, m=number of slots, Q the probability denominator. Assume B≥2, nonempty mesh, log endpoints x,y in B^-1 Z∩[-log B,log B], λ=y−x∈(0,.56], a=exp(x), b=exp(y), t=k/B (1≤k≤B²). The number of slots is at most (2 floor(B log B)+1) floor(.56 B) B². Right-endpoint eligibility can only decrease the count. Thus m=O(B⁴ log B). Precisely, the menu has binomial(Q+m−1,m−1) entries because uniform averaging is injective on the grid. Its log is ≤m log(Q+1). For e_j=exp((log d)^j), B∼e_.48 and Q∼e_.5 up to factor two, log m=O((log d)^.48) and log(menu size)≤ exp(O((log d)^.48))=d^o(1), the Tiny bound (source 10924,10942–10949), and m/Q tends to zero: log(m/Q)≤−(log d)^.5+4(log d)^.48+O(log log d). This is an asymptotic statement, not a numerical claim for modest d. Integral order nt requires dyadic B dividing dyadic n, true for n∼e100. No assumption that integer Q is dyadic is needed.

Set μ=tλ, ν=t(exp(−x)−exp(−y)). Integration of exp(−s) from x to y gives μ/B≤ν≤Bμ, since s is in [−log B,log B]. Therefore B^-2≤μ≤.56 B and B^-3≤ν≤.56 B². In particular μν≥B^-5. For fixed standard C≥1 put H=Ctν log(2/λ)+μν. Then B^-5≤H≤.56 C B³ log(2B)+.56² B³; both H and H^-1 are e9-moderate (indeed bounded by powers of e_.5 for infinite d). λ≥1/B gives the log bound. This supplies the missing explicit denominator estimates and covers masses tending to zero. For L≥e7^-1, (LH)^-1≤e7 B⁵. No zero denominator under the stated conditions.

## B. Conditional interval selection and amplification reconstruction

1. [34] 40342–40401: the initial primitive has volume in [99,101], with h copies (1≤h≤e_.1). Its normalized volume v=h times primitive volume. Multiplying both physical multiplicity and unit by N preserves v exactly. This does not change the normalized length or degree of a split repetition. The proof imports common saturation diagrams, including all retained primes, and synchronization from audit 146.
2. Lines 40403–40536 and Prop. a:individual: the same fixed internal token/PP query recipes must describe cuts and scores in *every* required weak elementary extension, including new menu indices. The proof uses diagonal replication of scalar/gate matrices so that independent lane/basis indices commute; station splitting compares a copied register with a direct sum of original tapes on arbitrary cuts, not only split cuts. The latter follows conditionally because an exact intertwining identification of the presentation transports preimages and denominators for every subobject. It is NOT the assertion that the degree of an arbitrary nonsplit cut equals a sum of degrees of its projections. The optimizer (35574–35603) explicitly needs integral intertwining shears and legal simultaneous choices. The existence theorem is not independently proved by these checks.
3. Lines 40540–40565 and 32195–32234: interval witness guarantees L≥e7^-1, ΔD≤3L, |Bscore|≤e10 on endpoints and flag lifts. Given both summands of −Bscore=e24 h+e21 Σ leakage nonnegative, h/L≤e10 e7/e24 and Σ leakage/L≤e10 e7/e21. Multiplication by any fixed power of T=e17 still tends to zero (because log e_j=(log d)^j); thus negligible at T, not merely individually small. This establishes the penalty implication but assumes actual legal witnesses. Individual existence (33513–33524) has the stronger ΔD≤2L; retaining 3L in joint selection is conservative.
4. Lines 40621–40653: conditional width-composition check. If target width deficit for each nonzero block, including composite, is ≤ε, enlarge intermediate width by ε and final width by 2ε. First step then satisfies the exact width rule; second step gains ε net against the enlarged input, enough for its own deficit. Compare through prefix isomorphisms; exact matrix identities at enlarged widths imply composition at prescribed widths. This is valid only with actual prefix monomorphism, faithful strict length at T, equal whole degrees and integral prefix at S, plus the stated matrix identities; equality of length alone in a nonfaithful category does not give an isomorphism. Lines 40654–40723 additionally need exact local rectangle realizations/surjective evaluation: a specialized pair lying in the reduced graph and surjecting onto its source contains the prescribed graph, and length equality plus local faithfulness gives equality. Not a construction of these local hypotheses.
5. Lines 40725–40767: packing identity. For a finite binary tree with leaf weights one and each node normalized by descendant count n, suppose each node score obeys w=(n_l w_l+n_r w_r)/n+ε_node. Induction (or telescoping by levels, padding branches by identities) gives root = mean of leaf scores + Σ_internal (n_node/N) ε_node. At each level the weights sum to ≤1, hence absolute error ≤D_tree δ when depth D_tree and |ε_node|≤δ. The result holds without requiring equal child counts. For identical leaves the mean is the original score. For W=−h(Z)+h(D0) this uses exact splitting of the preimage Z and denominator D0, additive height and the stated unit changes. If internal maximum δ is High-negligible and D_tree is High-moderate, the product is negligible. Pointwise negligibility on an external list without uniform maximum does not suffice. This proves the scalar error bound, not the existence of the legal tree presentation. The lane exchange at T imports the passing-cut invariance of audit 146, not invariance of the entire saturation presentation.
6. Lines 40769–40805: with μ=k/r (positive integers), k width-one copies split into kr digits of width 1/r and regroup into r blocks of k digits; assuming both cut radix splittings and compatibility of evaluation, W_j=r_j d_j. Hence ΔD=.001 Σ_j ρ_j (ΔW_j)/(r_j H_j)=.001 L Σ_j ρ_j u_j, where u_j=Δd_j/(L H_j). Dividing both Δd and L by v leaves u exactly unchanged. The joint witness bound gives Σρu≤3000 by positive L. If raw W endpoints each have errors bounded by η_j, the induced error in Σρu is ≤(2/L)Σρ_j η_j/(r_j H_j)≤2 e7 B⁵ max η_j for r_j≥1. This is negligible at S if η is uniformly High-negligible; it is not justified merely by approximate equality at fixed finite precision. Endpoint degrees are finite conditional on section degree zero and integral critical evaluation. Separate nonnegativity of endpoint degrees does not imply nonnegativity of their increment: d−=2, d+=1 is a scalar counterexample. The next theorem explicitly imports nonnegative quotient degree from critical evaluation (40861–40874), an assumption to track.

## C. Independent finite rounding and minimax bridge (conditional on nonnegative increments)

Let m/Q<1/2, q arbitrary probability vector, a_j=ceil(Qq_j/2). Sum a_j≤Q/2+m<Q. Fill remaining integer units arbitrarily; p_j≥q_j/2. Menu ρ=(p+uniform)/2 satisfies ρ_j≥q_j/4 and ρ_j≥1/(2m). For nonnegative matrix entries u_ij, a menu-dependent row with ρ·u_i≤M implies q·u_i≤4M. This inequality cannot be inferred from a signed mean: u=(A,−A), ρ=(1/2,1/2), q=(1,0) satisfy domination and ρ·u=0, while q·u=A arbitrary. Even nonnegative u with uniform weights only gives u_j≤2mM, not a standard constant. Thus the nonnegative quotient degree and minimax steps are essential, not cosmetic.

Finite minimax (historical comparator above) now yields π over rows with every column expectation ≤4M. [34] uses M=3250 on internal representatives: choosing an internal maximizing row, its residue ≤3000 by the uniform legal hypothesis, so its representative is ≤3250. Then 4M=13000. Carathéodory reduces support to ≤m+1; removing weights less than 1/(2(m+1)) loses ≤1/2 total weight, and renormalization raises nonnegative averages by ≤2, giving 26000. This pruning calculation is independently checked; the internal Carathéodory and representative selection require the internal real setting. With positive L_i, c_i=π_i/L_i and V*=Σc_i v_i, Σc_i L_i=1 and slicing fraction 1/V*; algebraically the critical degree of a componentwise additive product is H_j Σπ_i u_ij. This does not prove preservation of WC legality, local reductions, semistability, or full joint flag laws. The subsequent proof (40923 onward) still needs those checks.

## D. Exact finite reproducibility controls

Python 3 standard library only; rational quantities exact, no floating-point error. The tests cover ordinary finite scalar statements, not nonstandard model existence or arithmetic curves.

```python
from fractions import Fraction as F
from itertools import product

def compositions(n,m):
    if m==1:
        yield (n,)
    else:
        for x in range(n+1):
            for tail in compositions(n-x,m-1):
                yield (x,)+tail

counts=[0,0,0]
for m in range(2,6):
    Q=2*m+1
    for k in compositions(10,m):
        q=[F(x,10) for x in k]
        a=[(Q*x.numerator+2*x.denominator-1)//(2*x.denominator) for x in q]
        assert sum(a)<=Q
        a[0]+=Q-sum(a)
        rho=[(F(x,Q)+F(1,m))/2 for x in a]
        assert sum(rho)==1 and all(r>=max(x/4,F(1,2*m)) for r,x in zip(rho,q))
        for scores in (range(m),range(m,0,-1),[13]*m):
            assert sum(x*y for x,y in zip(q,scores))<=4*sum(x*y for x,y in zip(rho,scores))
            counts[0]+=1
def pack(xs,es):
    if len(xs)==1:return xs[0],0
    k=len(xs)//2
    a,da=pack(xs[:k],es)
    b,db=pack(xs[k:],es)
    return (k*a+(len(xs)-k)*b)/len(xs)+es.pop(),1+max(da,db)
for n in range(2,9):
    for errors in product((-F(1,17),F(1,17)),repeat=n-1):
        xs=[F(i,7) for i in range(n)]
        v,h=pack(xs,list(errors))
        assert abs(v-sum(xs)/n)<=F(h,17)
        counts[1]+=1
for r,L,v,H,W0,W1 in product(range(1,4),range(1,4),range(1,4),range(1,4),range(3),range(3)):
    dm=F(W1-W0,r)
    u=dm/(L*H)
    assert (dm/v)/(F(L,v)*H)==u
    assert F(1,1000)*F(W1-W0,r*H)==F(1,1000)*L*u
    counts[2]+=1
print(counts,sum(counts))
```

Observed: [4092, 254, 729] 5075 (exit 0). Counts: domination inequalities, packing-error cases, ratio/score identities. No Lean run.

## Disposition and next obligation

Mesh count, scale bounds, penalty arithmetic, weighted-tree error, normalization and score cancellation proved under explicitly named numerical hypotheses; conditional transfer of source recipes documented. Rounding domination and minimax bridge verified, without treating signed increments as nonnegative. No decisive contradiction in these steps; imported individual/joint selection, global legality, exact PP and local height/module realization and nonnegative critical quotient degree remain unverified. Next: [34] Theorem a:common-interval remainder 40923 onward (weighted product, slicing, preservation of flag laws and mesh extension); BSD §3.6 pp.70–71 finite-precision matrix graph trim, packing and projection/kernel length loss. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No cryptographic experiments or new security implications; no public changes, other repo changes or spending.
