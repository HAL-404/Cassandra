# 082 — Artin–Schreier pencil, finite rank-two rounding and quantitative carry control

2026-12-25 Central. Continued 081 from private main ff321c7f808ae190005aa73e3765d115935a0043. Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), latest log (2fae178c8ba742cc4b1247ca4705f65691cf47e6) and audit 081 (c043d7c2ae4b6aab91f568e473f42352fe00227c). Re-extracted uploaded BSD manuscript, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; Theorem 1.1 and extracted lines 568–570 confirm rank equality and indirect [66,67] arithmetic-tensor dependencies. No identification of this auxiliary candidate cone with the BSD manuscript's registers. Historical baseline unchanged.

## 1. Pinned sources and scope

Candidate pin https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16, paths relative to src:
- New/ModP/Saturation/PencilFibre.lean 5535232e4bca78b8a9e83700b3a97c9ddf0ee4a5, 69–102, 105–161, 171–237.
- New/ModP/Plane/Superadditivity.lean 64b63f9c99978f5d748c4e9b274885a9c00cc7b9, 306–343, 352–402, 408 onward.
- New/ModP/Saturation/Basic.lean 367bc6d6fb0d36b5ea0bb9b4643395a128ef0f72, 103–134, 183–230, 255–325, 339–368.
- New/ModP/ParabolicBundle/HNFiltration/Basic.lean 5d928805f3ec2ac5f0e7046cea734053bb286289, 189–199, 476–501; New/Foundations/Sections/Parabolic.lean 623ee42e7bba582a900e2a6c3ca25e0e9d992675, mem_parabolicSections (211).
- New/ModP/Family/Lattice.lean 7cca8c1172a37ae6fdc1004ffc303cebcaff3a31, 97, 302, 382, 424; Family/Basic.lean 33a91df688883215837e0b4f386784b18166e8ff, 464,488.
- New/ModP/Arc/KeepArc.lean a70275e9e7bf45908f2c132a3ba5a3c5a10b3d86, 76–113, 142–212 (next obligation).
- Prior 081 on saturation/rank-nullity, order and least family; 080 on centered HN interfaces.

Historical sources checked separately: Stacks Project §9.25 Artin–Schreier, tag 09I7, Lemma 9.25.1 tag 09DY https://stacks.math.columbia.edu/tag/09DY (classical extension characterization; direct specific polynomial proof below); James McKernan, UCSD 206A Autumn 2017 lecture 4, Thm 4.1, https://mathweb.ucsd.edu/~jmckerna/Teaching/17-18/Autumn/206A/l_4.pdf (Grothendieck splitting over projective line). No Lean executable available. Sections 2–3 below are elementary finite-field and ordinary rank-two bundle proofs. Sections 4–6 are conditional on all source HN/entropy cone/order/plane and lattice interfaces from 080–081. They do not establish the abstract realization or a BSD implication.

## 2. Artin–Schreier orbit and cover, exact extension degree

Let p be prime, K algebraic closure of F_p, α a root of X^p−X−1. Exists by algebraic closure. For j≥0, induction gives α^(p^j)=α+j (j in F_p): use Frobenius additivity. Thus minimal positive j fixing α is p. In particular the degree of α over F_p is p (finite-field Frobenius orbit degree); equivalently the p distinct conjugates already force degree≥p and the defining polynomial has degree p. The defining polynomial is irreducible and separable. Note that for p>2 the p² marked finite points need NOT lie in F_{p²}; they form a two-dimensional F_p-linear subspace of F_{p^p}.

For a,b in F_p put z_{a,b}=b+α a. R(z)=z^p−z satisfies R(z_{a,b})=a; equality of two z's first forces a equal and then b equal. For each fixed a the p listed solutions are all preimages, with multiplicity 1 since derivative of X^p−X−a is −1. At infinity use s=1/z, 1/R(1/s)=s^p/(1−s^(p−1)), vanishing order p; thus ∞ is the unique preimage there, fully ramified. The total degree is p. This independently checks the entire elementary HasFibres multiplicity requirement of Superadditivity 408, including no omitted preimages, not HN naturality itself.

## 3. Independent finite rank-two rounding theorem and sharp obstruction

Model the classical integer-weight pencil on P¹_K (not arbitrary real cone families): at s∈F_p allow pole order u≥1 an integer in the line (1,−s) of O², complementary coordinate regular; at ∞ allow integer w≥0 in line (0,1). Assume w≤p u. This is the usual modified bundle associated to weights u and 0 (respectively w and 0). Locally its lattice at a node with parameter z is O v_perp ⊕ z^(−u) O v (and similarly at infinity); it is free rank two with total degree S=p u+w. The condition on a polynomial section is exactly vanishing of transverse jets up to the indicated weight. We use ordinary vector-bundle slopes, not unproved identification with an abstract rank-module completion.

Any generic rational line has saturation in O² of degree −d, where represented by coprime affine polynomials P,Q, not both zero, d=max(deg P,deg Q)≥0 (homogenized to that degree, no common zero). This classification follows from the map O(−d)→O² with nonvanishing pair of homogeneous sections. At a node let k be contact order of the line with prescribed direction: order of the transversal coordinate of a locally primitive generator, infinity allowed for an identically zero coordinate. Saturation of that rational line in the modified bundle permits poles to order min(weight,k), since a locally primitive coefficient in the target direction is a unit if k>0, and if k=0 the transverse coefficient is a unit. Thus its degree is
 B(P,Q)=−d+Σ_{s∈F_p} min(u,ord_s(Q+sP))+min(w,ord_∞ P_hom).
At finite s order is usual polynomial order; at ∞ for nonzero P the order is d−deg P. This computes every saturated line; nonsaturated subsheaves can only decrease degree.

If d=0, a constant line matches at most one marked direction because directions are distinct, so B≤max(u,w)≤p u. If d>0 then neither P nor Q+sP is identically zero (otherwise constant rational line), so each contact ≤d; in particular
 B≤−d+p min(u,d)+min(w,d)≤p u.
Equality requires every finite contact≥u and the infinity contact contribution exactly d, so d≤w and deg P=0. Normalize P=1, write Q=−h with deg h=d. The finite conditions reduce to
 h(X)≡s mod (X−s)^u for every s∈F_p.
Let q be the least power p^j≥u. Then q<p u (including u=1), and h₀=X^q satisfies the congruences because X^q−s=(X−s)^q. The pairwise coprime moduli product is (X^p−X)^u, degree p u. Every other solution differs from h₀ by a multiple of that product, hence no polynomial of degree below q is a solution. More strongly, h₀ is the unique solution of degree <p u. The proof works over K, not only over F_p. Consequently if w<p u and a line attains degree p u, it must be the graph (1,−X^q), with d=q≤w. If w=p u, the constant vertical line also attains p u; q≤w already. Conversely that graph attains p u for any w≥q because its finite contacts have order q and its infinity contact order q.

By splitting of ordinary rank-two bundles on P¹, the maximal HN slope λ≥S/2 is the largest line degree; the other slope is S−λ. With w≤p u, λ≤p u. Therefore the squared-norm target (p u)²+w² (unnormalized) is attained iff λ=p u (also when w=p u, both equal), iff w≥q. This proves the *global* integer rounding criterion in this ordinary model, strengthening the source introduction's comparison among Frobenius graphs by excluding every other rational line when w<q. For w<q, integrality forces λ≤p u−1, and A=p u,B=w satisfy A−B≥2. On λ∈[S/2,A−1] the exact unnormalized norm defect is
 A²+B²−λ²−(S−λ)²=2(A−λ)(λ−B)≥2(A−B−1).
For normalized dimension of the rank-two space equal to 1, divide by 2. This is a lower bound, not generally an exact defect. No extrapolation to nonintegral weights or infinite rank modules.

In particular u=w=m=p^j, λ=p m>m; the maximal line is unique by the polynomial argument. At the unmarked point α its direction is (1,−α^m)=(1,−(α+j)). Replacing m by p m changes this to (1,−(α+j+1)). The dual shear (x,y)↦(x,x+y) sends the latter graph to the former, fixing second-coordinate kernel. A nonzero x cannot belong to both graphs with same y. This independently verifies the ordinary model geometry behind the separation of scale classes.

## 4. Carries and conditional plane saturation

Let f be self-absorbing on finite abelian Γ, c=ceil(f), and b=p•restrict_p f, the carry family. By prior 081, f≤c≤p f and c self-absorbing. In the source order, restriction adjunction gives absorption of pB in f by restrict_p f; add/subtract absorption extends to all multiples m of p, including negative. Since c≤p f, b also absorbs every mB in c for m divisible by p. At s∈F_p using representatives 0,...,p−1 the pencil weights n_s=c(A−s B)∔b(B), n_∞=c(B). Then η(f)=HN fibre of n at α.

Along line j+s i=j₀ in F_p²,
 i A + [j₀−s i]_p B = i(A−s B)+j₀B+m_i B,
 m_i=[j₀−s i]_p−(j₀−s i)=p ceil((s i−j₀)/p).
The sharper bound 0≤m_i≤p(p−1) holds for these reps, since −(p−1)≤s i−j₀≤(p−1)². Exact divisibility suffices, not a carry probability estimate. For vertical lines i=i₀ there is no carry. On sloped lines, c saturates the i multiples of A−s B; b saturates the carry by Basic.of_leAlong with N=p, then product and the shear and common translation j₀B transport saturation to n_s. These steps use the self-absorbing hypotheses; one cannot apply them to an arbitrary digit readout.

Quantitative plane gluing (new): allow local squared-norm deficits δ_{s,j}≥0 for the p translates on each of the p(p+1) dual pencil sites. With T∞=‖η‖², the total of all point norms is
 T∞+pΣ_s‖n_s‖²+p(p+1)p²‖f‖²−Σδ_{s,j}.
The total line weight norm squares is Σ_s‖n_s‖²+p²‖f‖². The plane inequality Superadditivity 352 bounds the point sum above by ‖H_plane‖²+p times the line sum. Cancellation yields
 0≤D_plane=T∞+p⁴‖f‖²−‖H_plane‖²≤Σ_{s,j} δ_{s,j}.
Nonnegativity follows from the one-marked-against-others inequality for p² translates. In particular exact local saturation proves global saturation; if every δ≤ε then global deficit≤p(p+1)ε, with no new geometry. This is conditional on the same plane inequality, not a proof of that inequality.

## 5. Image and kernel are exact; approximate idempotence

Use §2 cover R to transport saturation after restricting along A↦(A,0). The plane translates f(E+i A) descend to prime-field translates; marked finite multiplicity 1, infinity multiplicity p, so r/p with r=η.im saturates f. (Both squared norm sides scale by p² by HN naturality; no loss.) By least saturation, p c≤r (PencilFibre 201–218). Basic.im_le with f in that theorem replaced by c, background b, extra weight c, gives r≤p c. Similarly Basic.le_ker gives c∔p b≤η.ker while PencilFibre 223 gives reverse by mass rank-nullity. Thus sharpen the stated one-sided inequalities to exact identities:
 η.im=p c,   η.ker=c∔p b.
Consequently modular squared norm gives
 ‖η‖²=p²‖c‖²+‖c∔p b‖².
The extra kernel distance is bounded by d(c∔p b,c)≤p‖b‖=p²‖restrict_p f‖, by cone-add Lipschitz. This is a quantitative carry control statement. It is independent of any choice of representatives and does not require pΓ=0.

New approximate idempotence certificate: compare η with η₀, the HN pencil fibre with b replaced by zero but c unchanged. At each finite node the weights are sheared products (c,b) and (c,0); their distance is exactly ‖b‖, at infinity zero. HN input Lipschitz bound gives d(η,η₀)≤p‖b‖. Put B=(p²+1)‖c‖². Exact marginal norm identity and c≤c∔p b show ‖η‖≥sqrt B. The zero-background saturation norm bound says ‖η₀‖≤sqrt B. Thus
 0≤D₀=B−‖η₀‖²≤2 sqrt B · p‖b‖.
The deficit is for negative multiples of c; the corresponding positive-multiple deficit is equal by replacing B-variable by its negative, which preserves uniformity and c(−B)=c(B) (Lattice.comap_eq_self_of_leAlong for negation; self-absorption along −id). By checkpoint 081 the marked kernel residual of the positive pencil is ≤sqrt(p D₀). No distance-to-least-saturation estimate from this alone (081 slow-iteration counterexample). If restrict_p f=0 exactly, then b=0 and D₀=0 so c saturates itself; inflationarity and leastness yield ceil(c)=c. This is the source idempotence under its precise killed-family condition, stronger than requiring the entire Γ be killed by p; it is not a theorem for general f.

## 6. Frobenius/shear compatibility

Under pin's p-power covariance, c(p f)=p c(f), b(p f)=p b(f) since restriction is homogeneous. Frobenius pullback scales all weights by p and sends α to α+1. Relabel marked s→s+1; at the single wrap s=p−1, the change from s.val+1 to (s+1).val is p, absorbed by b even in c. At all other s it is zero. Thus shifted finite weights are c(A−s B−B)∔b(B), infinity unchanged. Shear τ(A,B)=(A+B,B) restores c(A−s B) and leaves background intact. Translating the absorption relation through HN gives source inequality η(p f)≤_τ p η(f). Sign check agrees with the finite graph in §3. The proof uses HN projective-coordinate equivariance and Frobenius pullback, conditional as before. For ordinary real scalar factors not powers of p there is no corresponding Frobenius identity; dilation is not scalar multiplication.

## 7. Exact small ordinary-mathematics experiments

```python
from itertools import product
from math import comb
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return tuple(a)
def add(a,b,p):
    return trim(((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p
                for i in range(max(len(a),len(b))))
def scale(a,c,p):return trim(c*x%p for x in a)
def mul(a,b,p):
    if not a or not b:return ()
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)
def rem(a,b,p):
    a=list(a)
    while len(a)>=len(b) and a:
        k=len(a)-len(b); c=a[-1]*pow(b[-1],-1,p)%p
        for j,v in enumerate(b):a[j+k]=(a[j+k]-c*v)%p
        a=list(trim(a))
    return tuple(a)
def gcd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return scale(a,pow(a[-1],-1,p),p) if a else ()
def power(a,n,p,f):
    z=(1,)
    while n:
        if n&1:z=rem(mul(z,a,p),f,p)
        a=rem(mul(a,a,p),f,p);n//=2
    return z
nf=0
for p in (2,3,5,7):
    f=trim([p-1,p-1]+[0]*(p-2)+[1]); t=(0,1)
    for j in range(2*p+1):
        assert power(t,p**j,p,f)==add(t,(j%p,),p)
        nf+=1
    nodes=set()
    for a,b in product(range(p),repeat=2):
        z=trim((b,a));nodes.add(z)
        assert add(power(z,p,p,f),scale(z,-1,p),p)==trim((a,))
        nf+=1
    assert len(nodes)==p*p
print("Artin-Schreier orbit and cover checks",nf)
nc=0
for p in (2,3,5,7,11,13,17,19):
    for i,s,j in product(range(p),repeat=3):
        m=(j-s*i)%p-(j-s*i)
        assert m%p==0 and 0<=m<=p*(p-1)
        assert -s*i+m+j==(j-s*i)%p
        nc+=1
print("carry identities",nc)
def contact(F,a,p):
    if not F:return 10**6
    return next(k for k in range(len(F)) if sum(v*comb(i,k)*a**(i-k)
                for i,v in enumerate(F) if i>=k)%p)
nh=0
for p,ts in ((2,range(1,5)),(3,range(1,3))):
    for u in ts:
        q=1
        while q<u:q*=p
        assert q<p*u
        solutions=[]
        for a in product(range(p),repeat=p*u):
            P=trim(a)
            if all(contact(add(P,(-s%p,),p),s,p)>=u for s in range(p)):
                solutions.append(P)
            nh+=1
        assert solutions==[(0,)*q+(1,)]
print("Hermite polynomial candidates",nh)
nr=0
for p,D,ts in ((2,5,range(1,5)),(3,3,range(1,3))):
    weights=[(u,w) for u in ts for w in range(p*u+1)]
    maxima={uw:-10**6 for uw in weights}
    pol=[trim(v) for v in product(range(p),repeat=D+1)]
    for P,Q in product(pol,repeat=2):
        if gcd(P,Q,p)!=(1,):continue
        d=max(len(P),len(Q))-1
        contacts=[contact(add(Q,scale(P,s,p),p),s,p) for s in range(p)]
        ci=d-(len(P)-1) if P else 10**6
        for u,w in weights:
            B=-d+sum(min(u,k) for k in contacts)+min(w,ci)
            assert B<=p*u
            maxima[u,w]=max(maxima[u,w],B)
            nr+=1
    for (u,w),B in maxima.items():
        q=1
        while q<u:q*=p
        assert (B==p*u)==(w>=q)
        if w<q:assert B<=p*u-1
print("primitive projective line/weight cases",nr)
```

Observed stdout:
- Artin-Schreier orbit and cover checks 125
- carry identities 15803
- Hermite polynomial candidates 1096
- primitive projective line/weight cases 97312

114,336 cases in total. Exhaustive Hermite candidates over F₂ with u=1..4 and F₃ with u=1..2; projective polynomial pairs degree bounded by 5 and 3 respectively (including constant lines). The general algebraic argument is not limited to those degrees or fields; the finite enumeration alone is not evidence for arbitrary abstract rank-module geometry. No security experiments.

## 8. Status and next obligation

Conditional PASS of PencilFibre carry, image, kernel, shear and killed-family idempotence; independent proof of integer rank-two classical rounding and explicit unsaturated lower defect, plus conditional quantitative plane deficit and approximate idempotence. Next audit Arc.KeepArc, especially 142–212 step-pencil bounds, interval separation up to p-part, then ArcPart dimension and SpectralMeasure digit decomposition. Need verify geometric plane inequalities and abstract realizations at their full generality. Non-tree seed, ERH and BSD independently unestablished; no decisive global gap established. No Lean kernel run. Historical baseline and manuscript unchanged.
