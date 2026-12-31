# BSD dependency audit 206 — centered-code optimizers and exact cavity quotient

Date: 2026-12-31 (America/Chicago). Continuation of audit 205, candidate §7.5.10 pp.467–469 through the two integrated-length estimates, not the later increment-flattening argument. Source: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline through 2026-12-18 remains separate and unmodified. All independent assertions below concern ordinary finite-dimensional flags; transfer to the candidate's completed strict objects requires the candidate's exact length, cut, matrix and recovery properties.

## 1. Historical dependencies and optimizer normalization

K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemp. Math. 338 (2003), 357–390, Props. 4.3 and 4.4 (author PDF pp.14–15), https://publish.illinois.edu/ymb/files/2020/04/Sturm-2003-Probability-measures-on-metric-spaces-of-nonpositi.pdf. Checked unique squared-distance barycenter and variance inequality for global NPC spaces; finite measures here have finite second moment. C. Cornut, *Filtrations and Buildings*, arXiv:1411.5567 (20 Nov 2014), https://arxiv.org/abs/1411.5567, author PDF https://webusers.imj-prg.fr/~christophe.cornut/papers/FilBuiv3.3.pdf, identifies ordinary filtrations with vectorial buildings; this is not a theorem about the manuscript's strict arithmetic completion. The following pairing calculations also directly establish the ordinary order and trace assertions.

Let N=2w, normalize dim(V)=1 (divide all ordinary dimensions by dim_F V), and let the pairing and squared metric use summed length on V^N. For nonnegative coefficients c_i, A(Z)=−||Z||²/(2N)+Σ c_i⟨F_i,Z⟩. If m inputs are used, give them equal probabilities 1/m and take G_i=mNc_i F_i. Positive scalar scaling of filtrations and the polarization identity give A(Z)=constant−(1/(2N m))Σ d²(Z,G_i). More generally probabilities p_i>0 give G_i=Nc_i F_i/p_i. Thus unique maximum and A(Z*)−A(Z)≥d²(Z*,Z)/(2N). In the random objective the inputs are the independent sign orbit of (N/T)(1_U−1/2), not unscaled indicators. In the deterministic objective use the same treatment of the extra repeated flags; sign averaging fixes their values. For a split Z, sign changes preserve its cuts, so its pairing against sign translates of the code is invariant. The unique unrestricted optimizer is sign-invariant; in ordinary characteristic ≠2 each invariant cut is split, since (I−s_j)/2 is the coordinate projector. In generalized completion this last inference needs invariant simple approximants and continuous graded direct sum; it is not automatic from ordinary CAT(0) geometry. Transitive sheet symmetries imply the deterministic optimizer repeats one flag only provided the isometries preserve the entire averaged objective and identify the factors (including the k-scalar adjustments).

For a repeated invariant cut H, a graph of multiplication by a meets H⊕H in a copy of H∩a⁻¹H. The centered trace deficit is therefore dim H−dim(H∩a⁻¹H), once per graph coordinate. Summed integration gives −J when J is the corresponding leakage sum divided by T=2wη; no extra factor N. This uses the candidate's matrix diagonalization and k-invariant cuts, not a general statement about arbitrary MDS codes. For W_i=(π_i/τ)(U_i−B), Σπ_i=1, τ>0, set X*=τY+B. Then d²(U_i,X*)=τ² d²((U_i−B)/τ,Y). Pairing polarization yields Σπ_i d²(U_i,X*)/(2τ)=constant+τ(||Y||²/2−Σ⟨W_i,Y⟩). If J is translation-invariant under central shifts and positively homogeneous, J(X*)=τJ(Y). Hence the candidate's deterministic optimizer has the stated proximal normalization, conditional on the full centered pairing identity and admissible invariant approximants for both competitors. Restriction to the cap and recovery of the limiting energy still depend on prior candidate estimates.

## 2. Ordinary order and deletion lemma (independent)

For finite flags X,Y use levelwise intersection and sum as X∧Y,X∨Y. For any subspace C and common score box [l,h], ⟨1_C,X⟩=l dim C+∫_l^h dim(C∩X_q)dq. Centering subtracts half trace. Norm squared and trace satisfy the modular sum identity for ∧ and ∨: apply dim(A)+dim(B)=dim(A∩B)+dim(A+B) at every cut, integrating with weights 2q and 1 respectively (including endpoint constants). Given C⊂D and cut subspaces A,B, the map (C∩A)/(C∩A∩B) → (D∩(A+B))/(D∩B) is injective. Consequently ⟨1_C,X∧Y⟩+⟨1_D,X∨Y⟩≥⟨1_C,X⟩+⟨1_D,Y⟩. This remains valid after centering and adding the common quadratic penalty by modularity. If X maximizes A_C and Y maximizes A_D on split flags, ∧ and ∨ remain split, and the sum inequality forces both competitors to be maximizers. Uniqueness implies X=X∧Y, Y=X∨Y, i.e. X≤Y. This proves monotonicity in the ordinary model without assuming a generic CAT(0) order theorem.

For any code U and central shift a, A_U(Z+a)−A_U(Z)=a[(dim U−N/2)/T−tr(Z)/N]−a²/2. Differentiating this real quadratic at its unconstrained maximum yields tr(Z_U)/N=(dim U−w)/T, equivalent to barycentric trace preservation. If one record is removed and enlarges U by normalized length δ∈[0,1], its optimized mean trace increases by exactly δ/T, hence by at most 1/T. Ordered flags admit a simultaneous adapted basis in which coordinate scores are ordered; d1 is therefore their trace difference. This establishes the mean d1 increment exactly (not a per-sheet uniform bound).

If all k distinct charge sites are forced to zero, with k≤w, MDS interpolation makes the shortened code of dimension w−k and its projection onto any w−k core sites injective. At each split cut, average over all such subsets: dim(U∩Z_q)≤(w−k)/N Σ_s dim(Z_{s,q}). Integrating (including lower score endpoint) yields ⟨1_U,Z⟩≤(w−k)tr(Z)/N, equality for a central constant flag. Completing the square yields the constant optimizer −k/T. No-record optimizer is the constant zero by the same estimate with k=0. Order sandwiches every intermediate random maximizer in [−k/T,0]. The deterministic bound needs its separately established cap. For score box [l,h], code loss D/C of normalized dimension δ gives |⟨1_D−1_C,Z⟩|≤max(|l|,|h|)δ by quotient scores (here notation denotes difference of pairings, not vector subtraction of flags). Since the full centered pairing is nonpositive and A_rec(Z*)≥0, its absolute value at Z* is bounded by k max(|l|,|h|)/T. At a deterministic optimum the extra pairings are bounded by Cauchy–Schwarz and the input score bounds; the manuscript needs these bounds to be B-moderate uniformly. These implications are conditional in the strict category.

## 3. Exact fresh-sheet quotient and integrated bounds (independent ordinary linear algebra)

Let P be prefix code, e:P→V fresh evaluation, assumed surjective by interpolation when prefix count plus one ≤w and distinct; let P'=e⁻¹(H) for prescribed cut H. Denote K_q=P∩⊕Z_{s,q}, Q_q=e(K_q). These form a filtration on V, exhaustive and separated because e is onto. Exact quotient isomorphism K_q/(K_q∩P') ≅ Q_q/(Q_q∩H) follows by restriction of e. In particular trace difference tr(Z|P)−tr(Z|P') is trace of the induced filtration on V/H: both endpoint terms are l dim(V/H), and the integral differences coincide by the quotient identity. For record scores zero on H and −1 on V/H, its pairing with the cavity flag is negative this trace, exactly the increment in subcode pairing on imposing the record. This verifies Def. 7.44 including sign; it does not identify a cavity flag with the average of the core flags.

For the twisted codes (candidate p.469), suppose nested codes of dimension w+j with interpolation on any w+j core sites and identical prefix conditions. For |j|≤w/3, put I_j=∫_l^h dim C_j(q)dq and t=mean tr(Z_s)−l. Subset averaging above gives I_j≤(w+j)t, provided there are enough core sites. Write dim P=w−δ. For P the centered pairing P_c=⟨1_P−1/2,Z⟩ equals I_0−wt−lδ, so wt−I_0=−P_c−lδ≥0. Thus if |P_c|≤T B^C and |l|δ≤T B^C, the upper bound is 2T B^C, absorbable into the candidate's moderate constant/exponent convention. This checks the endpoint term and upper bound; no replacement of a pointwise estimate by an averaged one. If j=−1 is the kernel of fresh evaluation on P (with unchanged cuts) then u_0=I_0−I_−1=∫ dim Q_q dq, so tr(Q)=l+u_0. To obtain tr(Q)≈mean tr(Z_s) requires u_0≈t, not merely I_j≤(w+j)t.

Counterexample to inferring this for arbitrary split cuts: scalar dimension-one V; w=2, N=4, ordinary affine-linear evaluation at four distinct sites, zero at two core sites and unrestricted at two others, with scores −1 on the zero-cut components and 0 on the unrestricted components. For −1<q≤0 only the zero polynomial satisfies both zero cuts. The cavity at any fresh point has score −1, while the mean is −1/2. This does not contradict the optimizer-specific claim. It isolates the necessity of the remaining regularity estimates to compare individual u_j.

## 4. Exact test

Toy F5² coefficient space, affine-linear vector-valued polynomials a+tb, core t=0,1,2,3; charge 4 and projective infinity (evaluation b). This is an ordinary rank-two interpolation model, not an elliptic arithmetic or cryptographic target. Enumerated all eight subspaces of F5² on each core component and both charge cuts. Verified exact quotient sizes for 262,144 cut/prefix/record combinations, 4,096 shortened and 4,096 full subset estimates (270,336 total). No floating-point error. Reproduce with Python 3:

```python
from itertools import product, combinations
p=5
V=list(product(range(p),repeat=2))
zero=(0,0)
lines=[frozenset((a,a*m%p) for a in range(p)) for m in range(p)]+[frozenset((0,a) for a in range(p))]
cuts=[frozenset([zero])]+lines+[frozenset(V)]
words=list(product(V,repeat=2))
def ev(word,t):
    a,b=word
    return b if t==5 else tuple((x+t*y)%p for x,y in zip(a,b))
mask={(t,j):sum(1<<i for i,word in enumerate(words) if ev(word,t) in U) for t in range(6) for j,U in enumerate(cuts)}
allmask=(1<<len(words))-1
def dim(M):
    n=M.bit_count()
    for d in range(5):
        if n==p**d:return d
    raise AssertionError(n)
assert len(cuts)==8
count=0; estimates=0; deletion=0
for js in product(range(8),repeat=4):
    ds=[dim(mask[t,j])-2 for t,j in enumerate(js)]
    C=allmask
    for t,j in enumerate(js):C &= mask[t,j]
    for pref in range(8):
        P=C & mask[4,pref]
        d=dim(P)
        Q=frozenset(ev(word,5) for i,word in enumerate(words) if P>>i&1)
        assert len(Q)==p**(d-dim(P&mask[5,0]))
        for add,U in enumerate(cuts):
            A=P&mask[5,add]
            assert p**(d-dim(A))==len(Q)//len(Q&U)
            assert 0<=d-dim(A)<=2
            count+=1
        if pref==0:
            assert d<=min(ds)
            estimates+=1
        if pref==7:
            assert d<=min(sum(ds[i] for i in S) for S in combinations(range(4),2))
            deletion+=1
print("cavity quotient cases", count,"shortened subset estimates",estimates,"full subset estimates",deletion)
print("total",count+estimates+deletion)
```

## 5. Disposition and next obligation

Verified ordinary barycenter normalization, order comparison, endpoint trace, deletion bound, exact cavity quotient, and initial integrated bounds under explicit interpolation assumptions. In the candidate only conditional: arithmetic matrix admissibility, transitive atlas action, invariant approximants and generalized exact quotient/length calculus. Next §7.5.10 pp.469–471: twisted line interpolation matrices and pole monomials h=2a+3b′, leakage comparison between u_j and u_{j+h}, explicit error propagation to individual fresh-sheet trace, then collision degree gains and (7.7). No unconditional fresh-sheet uniformity, no Lean run, no global decisive contradiction. Generalized-category realization, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished.
