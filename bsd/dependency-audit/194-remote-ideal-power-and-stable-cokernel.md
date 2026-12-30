# Audit 194 — remote ideal sandwich and stabilized power cokernel

2026-12-30 | BSD rank reproducibility, private Cassandra | continuation of audit 193.
Target: candidate manuscript *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, Prop. 7.7, §7.2.2, printed/PDF pp.421–423. Uploaded PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Scope: the global length calculation only, not the entire proposition. Baseline through 2026-12-18 remains separate.

## 1. Exact local algebra (independent)

Let R be a commutative local ring, p an odd prime in its maximal ideal and X an element of that ideal. Set Y=p−X, L=p−X^p and positive integer orders a=nt, d=nD. The ambient local model and exact realization are hypotheses, not consequences of these elementary computations.

* L−Y=X(1−X^(p−1)), with unit factor, so X^(a+d−1) belongs to (L^a,Y^d): expand the difference to power a+d−1; every term has at least one required factor. This slightly improves the manuscript's a+d. More generally replace X^p by X^(p^k), k≥1. Modulo L^a, if d≥a, Y^d is divisible by X^(d−a+1) by the same expansion. If d<a the trivial depth zero bound suffices. In particular the node projects to the prefix of depth (D−t)_+ m_min on the low side, conditional on the bar/ideal identification. Both maps use the same quotient, hence agree with direct projection.
* In S=R/(Y^d), expand L=p−(p−Y)^p. For odd p, L=pu+z with z=Y^p, u a unit: the constant coefficient of u as a polynomial in Y is 1−p^(p−1), and all remaining terms are in the maximal ideal. Set c=ceil(d/p), so z^c=0. For a≥c, let e_-=a−c+1 and e_+=a+c−1. Then (p^e_+)⊆(L^a)⊆(p^e_-). Forward upper inclusion follows from expansion of L^a, where surviving terms have z-degree j<c. For the lower inclusion, (pu)^e_+=(L−z)^e_+ has every surviving term divisible by L^a. Cancel the unit u^e_+. No cancellation of p or regularity needed. This proves the weaker manuscript exponents a±c when a−c>0, with exact error c/n≤D/p+1/n.
* In S, p=X+Y, Y^d=0, hence (X^(k+d−1))⊆(p^k)⊆(X^max(0,k−d+1)) for integer k≥1. Reverse expansion X=p−Y proves the first inclusion. Passing to any further quotient preserves these inclusions. With k=nb, valuation conversion and strict rounding slack give the weaker manuscript suffix enclosure: suffix after (b+D)m_max ⊆ image p^k ⊆ suffix after (b−D)_+m_min. This is valid for a full bar long enough for both depths, and transferred radially only via compatible tower transitions. No claim that the power is itself a coordinate shift on arbitrary cuts.

At hit s_high∈[R,R exp δ], set γ=(log p)/R. Then m/γ∈[exp(−δ),1]; t/D=o(δ), c/(nD)=o(δ), D=TJ, δ=1/J as in preceding scale audit. For b=t±c/n the larger sufficient depth is (D+t+c/n)γ<h_+=γD(1+4δ), for sufficiently small δ. The lower projected feed depth ≥(D−t)γ exp(−δ) exceeds h_−=γD(1−4δ); use exp(−δ)≥1−δ. These strict inequalities permit negligible rounding slack. The node is annihilated by p^(a+c), and therefore by p^(nT) when t+c/n<T. All statements about bar maps depend on the realization and kernel rule, not just length inequalities.

## 2. Stabilized cokernel lemma (exact abstract statement, independent proof)

Take towers of finite-length modules (or an exact abelian category with faithful additive nonnegative length), with exact prefix/suffix sequences and translation-identifications of suffixes as shorter bars that intertwine all powers. Assume each power acts on each bar compatibly, and a suffix starting after depth U(b) lies in its image. On bars of length >U(b), every prefix projection between such bars induces an isomorphism of cokernels: it is surjective, and its kernel is zero because the omitted suffix lies in the image. Finite length gives equality of kernel and cokernel lengths for any endomorphism. A final segment of length >U(b) therefore supplies the entire kernel on the long bar: translated inclusion preserves the action and injects the kernel, and stabilized equal length forces its cokernel zero.

For two powers P1,P2 on a bar long enough to contain disjoint initial U(b1) and final >U(b2) segments, ker P2 ⊆ im P1. In any module, the map coker P1→coker(P2P1), [v]↦[P2v], has kernel (ker P2+im P1)/im P1. Its image equals the kernel of natural projection to coker P2. Consequently
c(P2P1)=c(P1)+c(P2)−length(ker P2/(ker P2∩im P1)).
In the stated tower regime the last term vanishes. This proves exact stabilized additivity. Without suffix hypothesis additivity can fail, e.g. P1=P2=0 on a one-dimensional vector space gives 1≠2. Length faithfulness (zero length implies zero object) is essential.

On a normalized hit use the manuscript's strictified tower A and reduced invariant subtower Xv, and the quotient Q=A/Xv. The global-cut leakage assumption must apply to each required p-power and yield exact preservation after specialization; p^(nb) costs b log p, J-moderate for J-moderate b and log p under the working scale. Assume the exact prefix/suffix sequences and their translation identifications on A AND Q (compatibility inherited from the invariant subtower, not from the ideal sandwich alone), and rate r_A=T, r_Q=T−|X|. Suffix image bounds imply corresponding prefix cokernel bounds: (b−D)_+exp(−δ)r ≤ c(b) ≤ (b+D)r. By additivity applied to integer multiplier k, divide the bounds at kb by k:
max(0,b−D/k) exp(−δ)r ≤ c(b) ≤ (b+D/k)r.
Thus the additive D error can be removed to J-negligible precision by legal J-moderate multipliers k≫D J^M for every fixed M. This step uses the manuscript's internal legal simultaneous arrays and faithful strictification at J, rather than taking an ordinary infinite sequence of illicit bars. For an ordinary tower with unrestricted arbitrarily long prefixes it is an ordinary k→∞ limit. No assertion of uniformity for unbounded b without these hypotheses.

Historical ordinary algebra: Stacks Project, Algebra Lemma 10.52.3 (00IV, length additivity; previously verified audit 188), https://stacks.math.columbia.edu/tag/00IV; and §10.4 Lemma 10.4.1 (07JV), https://stacks.math.columbia.edu/tag/07JV, checked this run (snake lemma, exact rows of abelian groups). The displayed defect formula is directly proved above, so no newer result is required for it. These classical arguments do NOT establish the newer category hypotheses.

## 3. Global node image error, conditional reconstruction

At each hit, normalized by γ, put x=|X| with 0≤x≤T. The exact quotient sequence identifies image of Xv modulo P with the kernel of A/PA→Q/PQ. This follows even abstractly from Q/PQ=A/(Xv+PA). Its length is c_A(b)−c_Q(b). From section 2 the difference lies in
[b x−b(1−exp(−δ))T, b x+b(1−exp(−δ))T],
up to J-negligible error. We used the ambient rate, not relative error on x, which may be zero or tiny.

Since larger p exponent gives smaller ideal and bigger quotient, the image in the node (modulo L^a) lies in length between the images in the two power quotients with b=t−ε and b=t+ε, where ε=c/n. Therefore
| |n(X)_p|/γ − t x | ≤ ε x+(t+ε)(1−exp(−δ))T
≤ [ε+(t+ε)δ]T
up to J-negligible error, uniformly where all preceding bounds and specialization are uniform. This supplies the explicit O((tδ+ε)T) constant (≤2 for ε≤t and δ≤1). No exact equality on raw bars. For p>sqrt R, ε≤D/sqrt R+1/n. Write Sγ=Σ_hits γ, and Eγ=|t Sγ−ν| from audit 193. Then
| |n(X)|−ν x | ≤ x Eγ + Sγ T [D/sqrt R+1/n+(t+D/sqrt R+1/n)δ] + accumulated rounding/strictification error.
The same estimate applies restricting hits to an interval with its own mass coefficient/prime estimate. Under the prior scale conditions, Sγ g-moderate, t g-moderate, J≫T, D=TJ≪sqrt R at required precision, and the weighted count/rounding error from audit 193, the RHS is T-negligible. The weighted prime-count estimate remains conditional on the candidate's ERH input (or an adequate independently established substitute). Pointwise negligible errors alone are not enough for summing a nonstandard family: the legal uniform array and normalization are required. This is a conditional reconstruction of the global length part of Prop.7.7(3), not its meet/join/degree assertions.

## 4. Newer dependency check

Fetched pinned [34] *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, source commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, path preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, lines 37800–38080. See §16.3 bar cuts by regularity, node/product exact sequence, prefix/suffix factorization, and local powers index subsection (label ii:sec:power-shifts-and-local-index), ratio lattice where p/T is a unit after adjoining powers of the ratio, index cancellation, and module realization subsection. These provide a useful alternative for the ambient scalar index via lattice comparison; cannot directly apply the ratio lattice to arbitrary invariant cuts without proving it respects the relevant quotient structures. Newer proof claims kept separate from historical baseline. No external publication or service.

## 5. Exact bounded reproducibility

Python 3 check below: 300 polynomial-ring certificates and 262,144 pairs of linear endomorphisms of F₂³, of which 184,968 additive. Total 262,444 cases; 77,176 nonadditive pairs act as controls. The finite rings are toy truncations, not claims about actual Witt ring realization, and the vector spaces test ordinary algebra only. No numerical error, paid compute, formal Lean verification or security targets.

```python
from itertools import product
from math import comb
# Test exact certificates in Z/(p^q)[Y]/(Y^d).
cases=0
for p,d in product((5,7,11),range(1,21)):
    c=(d+p-1)//p
    q=15; M=p**q
    def add(x,y): return tuple((a+b)%M for a,b in zip(x,y))
    def scale(x,k): return tuple(a*k%M for a in x)
    def mul(x,y):
        return tuple(sum(x[j]*y[i-j] for j in range(i+1))%M for i in range(d))
    one=(1,)+(0,)*(d-1); zero=(0,)*d
    def pw(x,k):
        r=one
        for _ in range(k): r=mul(r,x)
        return r
    z=tuple(int(i==p) for i in range(d))
    u=tuple(int(i==0)-((-1)**i*comb(p,i)*p**(p-i)//p if i<p else 0) for i in range(d))
    L=add(scale(u,p),z)
    X=tuple(p if i==0 else -1 if i==1 else 0 for i in range(d))
    assert L==add(scale(one,p),scale(pw(X,p),-1))
    assert u[0]%p==1 and pw(z,c)==zero
    for a in range(c,c+5):
        lo=a-c+1; hi=a+c-1
        assert all(v%p**lo==0 for v in pw(L,a))
        # (p u)^hi = L^a * K (unit u^hi may be cancelled)
        K=zero
        for j in range(c):
            K=add(K,scale(mul(pw(L,hi-j-a),pw(z,j)),(-1)**j*comb(hi,j)))
        assert mul(pw(L,a),K)==pw(scale(u,p),hi)
        cases+=1
print("nilpotent ideal sandwich certificates:",cases)
# Exhaustive linear analog of the exact cokernel composition defect.
V=range(8)
def vec(cols,x):
    y=0
    for i in range(3):
        if x>>i&1:y^=cols[i]
    return y
def dim(s):return len(s).bit_length()-1
maps=[]
for cols in product(V,repeat=3):
    f=tuple(vec(cols,x) for x in V)
    im=set(f); ker={x for x in V if f[x]==0}
    maps.append((f,im,ker,3-dim(im)))
pairs=good=0
for f,I,K,cf in maps:
    for g,J,L,cg in maps:
        cgf=3-dim({g[x] for x in I})
        defect=dim(L)-dim(L&I)
        assert cgf==cf+cg-defect
        assert (cgf==cf+cg)==(L<=I)
        good+=L<=I; pairs+=1
print("composition pairs, additive:",pairs,good)
```

## 6. Disposition and next obligation

Local exact identities and abstract stabilization/defect lemma proved. The global-cut estimate reconstructed conditional on uniform specialization, faithful exact tower realization, legal arrays, prior scale and weighted prime inputs. No independent proof of those inputs here and no decisive global contradiction. Next §7.2.3 pp.423–426: reconstruct legal mask attainment from polynomial-evaluation tests; verify the expected-leakage upper and lower estimates and independence assumptions, then raw-degree cancellation pp.426–428. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH, and BSD itself remain independently unestablished.
