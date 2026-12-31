# BSD dependency audit 207 — pole-gap increment flattening and conditional optimizer comparison

Date: 2026-12-31 (America/Chicago). Continues audit 206. Candidate uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 (recomputed), §7.5.10 pp.469–471. Historical baseline through 2026-12-18 unchanged. Distinguish ordinary geometry and exact estimates below from strict-category arithmetic realization.

## 1. Ordinary twisted-line interpolation and quotient maps

Historical source checked: J.H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed. (2009), II.5.5(c), III.3.1, III.3.4, https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf (Chapter III DOI 10.1007/978-0-387-09494-6_III). Genus-one Riemann–Roch gives h^0(L)=deg L for positive degree; identification Pic^0(E)=E gives the exact zero-degree obstruction. These statements concern smooth genus-one curves with a specified rational origin, not restricted arithmetic objects.

Let E/K be an elliptic curve, L of degree w, t* a K-rational fresh point, L_j=L(j[t*]) for w+j>0, and the evaluation sites distinct K-points away from t*. Use the canonical section to identify the fibers there for all j. For a set S of w+j sites, kernel of evaluation H^0(L_j)→⊕_{s∈S}(L_j)_s is H^0(L_j(−Σ[s])). Equal dimensions give bijectivity exactly when the class of L_j does not equal the sum divisor. In Pic^w(E) coordinates, write b_L for the group-sum class of L; the equality obstruction is b_L+j t*=Σ_s s. Thus if b_L is outside the subgroup containing all ordinary sites and t*, it is excluded uniformly for every integer j. This is the needed precise hypothesis; distinctness by itself does not suffice. The cardinal section at s has zero divisor Σ_{r∈S\{s}}[r]+[P_s], where P_s=b_L+j t*−Σ_{r≠s}r. In particular P_s≠s, and normalization to value 1 in the chosen frame is possible over K. P_s may coincide with another zero (multiplicity allowed). For evaluation on N≥w+j sites the scalar code is injective.

For h≥2 choose (a,b')=(h/2,0) for even h, ((h−3)/2,1) for odd h. Riemann–Roch or Weierstrass coordinates give x,y with unique poles of orders 2,3 at O. After translating t* to O, f=x^a y^b' has unique pole exactly h at t*. Multiplication H^0(L_j)→H^0(L_{j+h}) sends H^0(L_{j−1}) into H^0(L_{j+h−1}); in a local parameter z and trivialization at t*, the leading coefficient modulo lower pole order is multiplied by the nonzero residue of z^h f. Hence induces a nonzero map of one-dimensional quotients, an isomorphism. Tensor with a finite-dimensional K-vector space V; extension to V-valued sections is exact. The constrained quotient C_j(q)/C_{j−1}(q) embeds in the unrestricted quotient because all evaluation cuts are unchanged and C_{j−1}(q)=C_j(q)∩H^0(L_{j−1})⊗V. Multiplication by f(s) carries each linear cut into itself, even when f(s)=0. Thus it injects the constrained quotient at j into that at j+h. No invertibility at the evaluation sites is necessary in this ordinary argument; the leading coefficient at t* is the only needed invertibility. Consecutive increments cannot be compared by this argument (there is no elliptic function with only one simple pole). The h=2 and h=3 comparisons alone imply all h≥2 by composition.

The candidate's theta-product representation of cardinal sections is consistent with the ordinary zero divisor. Its additional conclusion that these evaluation ratios and inverse matrices lie in k at uniform moderate absolute adelic mass requires the cube metric, uniform height control of each translated theta factor (including negative parts), frame changes and legal evaluation in K. The ordinary Riemann–Roch proof does not establish those bounds. For strict objects the multiplication, diagonal reconstruction and quotient map must be legal and compatible with exact cuts; an arithmetic realization remains conditional.

## 2. Independent quantitative flattening lemma

For d≥2 and j=−d,…,d let I_j be real numbers; u_j=I_j−I_{j−1} for −d<j≤d. Assume 0≤u_j≤H, 0≤t≤H, I_j≤(w+j)t, D=wt−I_0≥0. Assume u_i≤u_j for j−i≥2 (it suffices for differences 2 and 3). Then
- (d−1)u_0 ≤ Σ_{j=1}^d u_j = I_d−I_0 ≤ dt+D;
- dt−D ≤ I_0−I_{−d} = Σ_{j=−d+1}^0 u_j ≤ (d−1)u_0+H, because all j≤−2 are ≤u_0 and u_{−1}≤H.

It follows exactly that
    −(D+H−t)/(d−1) ≤ u_0−t ≤ (D+t)/(d−1),
in particular |u_0−t|≤(D+H)/(d−1). The proof counts the left endpoint u_0 itself and the d−2 earlier comparable increments. No monotonicity of adjacent increments is assumed. With d=floor(w/3)≥2, D≤T B^C (after absorbing fixed constants), H≤B^C, the manuscript's O((T+1) B^C/w) follows with absolute factor at most 8 for w≥6 (w/(floor(w/3)−1)≤8). For m≈R, w=m²/2 and T=2w/R, this is O(B^C/R); the power gap B≪R of §7.5.1 p.450 makes it negligible after multiplication by any fixed power of B. This is stronger than merely infinitesimal and is needed for later weighted pairings.

In the candidate's conventions normalized dim V=1. The cavity trace is q_-+u_0 by the exact quotient from audit 206; mean core trace is q_-+t. Therefore the lemma proves their difference bounded by ε=(D+H)/(d−1), uniformly in the fresh point, provided interpolation, constrained multiplication, and deficit D are uniform for all prefixes and eligible fresh sheets. For two ordered maximizers before/after deleting a record, at the same earlier prefix the cavity flags are ordered by monotonicity of intersection and image; their d1 equals trace difference. With mean core trace change δ/T, their fresh-sheet d1 is at most δ/T+2ε if both deficit bounds are ≤D. This is not a statement that the flags themselves are close merely because their traces are close: order is essential. Passage from simple approximants requires contraction/continuity for each induced filtration and simultaneous control of the prefix pairing errors, as claimed but not independently established in the strict category.

## 3. Packet joint-image comparison and error accounting

Set N=2w, score box [l,h], L=max(|l|,|h|), M a common absolute score bound for A_i,W_i. Assume each half of the core and packet consists of w sites giving injective evaluation, and the transition of joint evaluation spaces preserves flag pairings and d1. With P the prefix code, its constrained cut K_q maps injectively to either half; each joint image flag is contained cutwise in the split ambient flags (core Z_s, packet cavity Q_s). Fill the entire bottom cut on both joint flags to make a filtration: the endpoint does not affect integrated deficits. On each half the joint-image integrated length equals I_0. Sum the two deficits on the core: 2wt−2I_0=2D exactly. On the packet it is ≤2D+Nε if its mean trace differs from the core mean by ≤ε. For excluded sheets define the image flags with the whole object at the lower endpoint. If a fraction ρ is excluded and all flags lie in the score box, the bound becomes 2D+N(ε+ρH) with H=h−l. Containment converts these nonnegative deficits to d1 because bottom endpoints agree.

If gamma bounds the averaged d1 difference between transported repeated W_i and repeated A_i on the two halves (the candidate's atlas diagonalization/gate cancellation obligation), Lipschitz pairing yields for the eligible-sheet average:
    |mean_eligible ⟨A_i,Q_s⟩ − mean_core ⟨W_i,Z_s⟩|
    ≤ M(4D/N+ε+ρH)+L gamma+2LMρ.
The final term is the difference of averages over all versus eligible sites for a quantity of absolute value ≤LM. This corrects for excluded sheets explicitly instead of using the fresh-sheet estimate on those sheets. For standard finite packet count, n_i=ceil(2BTπ_i/τ), fixed τ>0 and π_i>0, ρ≤Σ n_i/N=O(B/R+1/N), L,M,H B-moderate, D/N=O(B^C/R). All displayed terms except gamma are then negligible at B, and L gamma is negligible if gamma is negligible at B, not merely infinitesimal. Atlas transport still conditional.

Deletion and conditioning: fix all other records, choose indexed record in packet i. Uniform sampling without replacement means the omitted site is uniform among unused sites (ordered sample interpretation); independent threshold length n_i/T is unchanged. The earlier prefix is fixed. For Z after deletion or deterministic Z, the integrated threshold pairing with scores 0 and −1 equals ⟨A_i,Q_s⟩; multiplying by T/n_i gives its expectation. To replace the full optimizer's cavity at the omitted record by the deleted one costs at most δ/T+2ε per record (record score bound 1). Restoring the full optimizer on the deterministic pairing side costs at most Mδ/T before applying T/n_i, since mean d1 difference ≤δ/T. Write K=Σ n_i. If β_i bounds the preceding packet comparison, then the summed normalized error in the telescoping identity is bounded by
    (K/T)(1/T+2ε) + Σ_i(β_i+M/T).
The first term is absent for deterministic Z; its restoration M/T term is also unnecessary. K/T=O(B), T≈R; hence all errors vanish at B under the stated uniform conditions. This explicitly controls summation over a growing record count; an unqualified per-record o(1) would not suffice.

Let ΔA=A_rec−A_det. For either optimizer, telescoping prefix pairings at the now-fixed full flag yields EΔA bounded in absolute value by the above error. The two CAT(0) squared-distance gap inequalities (audit 206) add to E d²(Zrec,Zdet)/N ≤ EΔA(Zrec)−EΔA(Zdet). If errors are e_rec,e_det, the nonnegative left side is bounded by e_rec+e_det. This reconstructs the conditional end of §7.5.10 (p.471). It does not prove the input arithmetic transport or legal expectation laws, uniform simple approximation, or the generalized CAT(0) framework.

## 4. Exact independent checks

Exhausted increment sequences with H=3, d=2,3,4 and u_j in {0,1,2,3} satisfying all nonadjacent comparisons (977 sequences). For thirteen rational t values between 0 and 3 choose the smallest D allowed by all endpoint inequalities, verify both one-sided estimates and symmetric bound, 12,701 checks. Separately use E/F29: y²=x³+5x+1, smooth; monomial basis x^a y^b (b=0,1, 2a+3b≤k) of H^0(O(k[O])). Choose first nine affine sites lexicographically, enumerate every zero-cut subset, compute dimensions by exact Gaussian elimination for 1≤k≤8. All 512 rank-increment vectors had entries 0 or 1 and all 7,680 nonadjacent pole-gap comparisons passed. No MDS claim for this toy model; no security target. Total 20,893 parameter checks (count each sequence/t, each vector and each nonadjacent comparison once), no floating-point error or Lean run.

```python
from itertools import product
from fractions import Fraction as F
# Abstract increment estimates; u indices -d+1,...,d
n=0; admissible=0
for d in (2,3,4):
    H=3
    for U in product(range(H+1), repeat=2*d):
        if any(U[i]>U[j] for i in range(2*d) for j in range(i+2,2*d)): continue
        admissible+=1
        left=U[:d];right=U[d:];u=left[-1]
        for t in map(lambda k:F(k,4), range(4*H+1)):
            D=max([F(0)]+[sum(right[:k])-k*t for k in range(1,d+1)]+[k*t-sum(left[-k:]) for k in range(1,d+1)])
            assert abs(u-t)<= (D+H)/(d-1)
            assert u-t <= (D+t)/(d-1)
            assert t-u <= (D+H-t)/(d-1)
            n+=1
# Ordinary elliptic function spaces on y^2=x^3+5x+1 over F29.
p=29;A=5;B=1
assert (4*A**3+27*B**2)%p
pts=[(x,y) for x in range(p) for y in range(p) if (y*y-x**3-A*x-B)%p==0]
sites=pts[:9]
def rank(M,ncols):
    M=[[v%p for v in row] for row in M];r=0
    for j in range(ncols):
        a=next((i for i in range(r,len(M)) if M[i][j]),None)
        if a is None:continue
        M[r],M[a]=M[a],M[r]
        M[r]=[v*pow(M[r][j],-1,p)%p for v in M[r]]
        for i in range(r+1,len(M)):
            c=M[i][j]
            M[i]=[(x-c*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
def basis(k):
    return [(a,b) for b in (0,1) for a in range(k//2+1) if 2*a+3*b<=k]
def length(k,S):
    B0=basis(k)
    M=[[pow(x,a,p)*pow(y,b,p)%p for a,b in B0] for x,y in S]
    return len(B0)-rank(M,len(B0))
m=0; compare=0
# L(k[O]), rank increments from 2 to 8; constrained by vanishing at chosen core/prefix sites.
for mask in range(1<<len(sites)):
    S=[P for i,P in enumerate(sites) if mask>>i&1]
    U=[length(k,S)-length(k-1,S) for k in range(2,9)]
    assert all(u in (0,1) for u in U)
    m+=1
    for i in range(len(U)):
        for j in range(i+2,len(U)):
            assert U[i]<=U[j]
            compare+=1
print("admissible sequences",admissible,"rational bound tests",n)
print("elliptic cut sets",m,"pole-gap comparisons",compare)
print("total checks (rational bounds, cut sets, comparisons)",n+m+compare)
```

## 5. Disposition

Independent ordinary twisted-line interpolation criterion, multiplication quotient injection (including vanishing evaluators), rigorous flattening bound and conditional optimizer comparison reconstructed. Explicit error propagation and excluded-site correction recorded. The candidate's k-admissibility of twisted matrices, theta metric mass, legal uniform approximants, gate transition, quotient calculus, and expectation laws remain conditional; no global decisive contradiction. Next §7.5.11 pp.471–473: modified degree supermodularity, collision cokernel lower bound by diagonal quotient, exact twist cancellation, threshold normalization and (7.9), then derive the lower bound (7.7). Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD independently unestablished.
