# 139 — Truncated Witt flatness and joint kernel preservation

2026-12-28 Central. Continued main 0de555f0199ed746d4c13b301f6f624134fa5044. Read charter, current log (700a67e4b9e1038170def53c2a53ec737a594eac), and audit 138 (b4440265173455e32bce7eca298b126b0925c16f) first. Uploaded BSD PDF SHA256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Historical baseline through December 18 unchanged.

## 1. Source dependencies and status

- [34], December 19 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, lines 15069 onward, label ii:div7: digit cost, flatness, joint image/kernel, rounding. [36], December 19 candidate, [pinned TeX](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521, lines 16338–16497 (tilt, Witt components/digits, evaluation and depth). Uploaded BSD Prop. 3.43 pp.64–66 explicitly uses these results.
- Classical algebra, independently checked statement: Stacks Project [Lemma 15.22.10, tag 0539](https://stacks.math.columbia.edu/tag/0539): a module over a valuation ring is flat iff torsion-free. [Lemma 10.99.8, tag 051C](https://stacks.math.columbia.edu/tag/051C): reduction flat and first Tor zero imply flatness of all ideal-power reductions (and flatness itself for a nilpotent ideal). Consulted live pages December 28; their exact historical page revisions were not pinned. Classical proofs below do not depend on the new manuscripts. Hesselholt, [Lecture notes on Witt vectors, Lemma 12](https://math.uchicago.edu/~drinfeld/Seminar-2019/Witt_vectors/Hesselholt%20on%20Witt%20vectors.pdf#page=8), supports the characteristic-p multiplication-by-p identity via Verschiebung and Frobenius; this is an ordinary Witt-algebra ingredient, not a proof of spectral pressure laws.
- No source manuscript is promoted to an established theorem. The spectral algebra and probe assumptions below are explicit.

## 2. Independently proved algebraic lemma

Let A→S be a ring map, with p a nonzerodivisor in both rings, and suppose S/pS is flat over A/pA. Then S/p^M S is flat over A/p^M A for every positive integer M. No Noetherian or completion hypothesis is needed.

Proof: write A_M=A/p^M A and S_M=S/p^M S. M=1 is the assumption. For M>1 the augmentation A_M→A_1 has a free resolution with alternating multiplication by p and p^(M−1), beginning with p. Indeed cancellation before truncation gives ann(p)=p^(M−1)A_M and ann(p^(M−1))=p A_M. The identical equalities hold in S_M, so tensoring the resolution gives Tor_1^(A_M)(A_1,S_M)=0. For an arbitrary A_1-module N, choose a free A_1-module F mapping onto N with kernel K. Tor_1(F,S_M)=0 (direct sums) and K⊗S_M→F⊗S_M is injective since these modules are killed by p and S/pS is flat. The long exact Tor sequence gives Tor_1(N,S_M)=0. For arbitrary A_M-module N, successive quotients p^iN/p^(i+1)N are killed by p; induction on this finite filtration and the long exact sequence gives Tor_1(N,S_M)=0. This proves flatness. Alternatively apply Stacks 051C directly to A,S,pA: the two-term free resolution A --p→ A gives the required first Tor vanishing.

Application conditional on the supplied spectral construction: V=O_(C_p)^flat, R=W(V), B=lim_Frob(A_spectral^+/p), S=W(B). Assume the spectral algebra is a complete normed C_p-algebra with power-multiplicative norm, integral unit ball and the scalar division property, at every test center. For any x in the tilt the compatible lifts x_n are integral, x_(n+1)^p=x_n; obtaining each lift by successive powering is legitimate since a congruence mod p^n improves mod p^(n+1). An integral nonzero scalar a has nonzero compatible lifts in C_p. Multiplication by a is injective on these sequences, since each component is multiplication by an invertible field scalar in the C_p-algebra. If v_B(x)≥v(a), division of the lifts is integral componentwise since v(x_n)=p^(-n)v(x_0); hence x is divisible by a in B. Torsion-freeness over the valuation domain V gives flatness of B over V. Perfection of the inverse-limit tilt implies that p on W(B) is the Frobenius shift of Witt components, injective and with image the vectors of zero leading component; W(B)/p=B. Same facts for W(V). The lemma applies at each such center.

Caveat: flatness does not automatically persist on taking arbitrary quotients of S. The source phrase “even after any further tests” requires the newly constructed spectral ring to retain these norm/regularity axioms, not merely that the original S was flat. This is a conditional check of the algebra, not independent construction of those test centers. Concrete counterexample to dropping p-regularity: A=Z, S=F_2, M=2. S/2 is flat over A/2, but S is not flat over Z/4; the kernel of multiplication by 2 on Z/4 is (2), whose inclusion becomes zero after tensoring, whereas multiplication by 2 on F_2 has whole-ring kernel.

## 3. Rectangle layers and joint equations

For a nonzero a∈V of valuation H≥0 let Θ_H=[a]. On R/(Θ_H), p is regular: if px=Θ_H y then reducing mod p gives a ybar=0 in V, hence y=pz and cancellation gives x=Θ_H z. Therefore on C=R/(p^k,Θ_H), the j-th p-layer p^j C/p^(j+1)C is V/(a), for 0≤j<k. (For H=0 the rectangle is zero.) This is a module isomorphism; it does not assert that digit extraction in an arbitrary Witt vector is additive.

For ambient finite sum L of such rectangles, any submodule U and any digit-vanishing submodule D (direct sum of suitable p^j C), U∩D=ker(U→L/D). Flatness over R_M preserves this kernel and the image of the subsequent coordinate layer map. Thus even a mixed-precision simultaneous row system retains the joint kernel after scalar extension; no assumption that individual digit maps of unfiltered Witt vectors are linear. The scalar image in the next layer is an ideal I in V/(a). Write J for its inverse image in V and g=inf v(J), with g=H for zero I. Since J contains (a), g≤H. For any x∈J, x times an integral spectral element has valuation at least g by scalar multiplication; finite sums retain the bound by ultrametricity. In the extended layer B/(a) this is a well-defined lower bound truncated at H. No attainment of g is necessary. The principal ideals in I have lengths H−v(x); taking their supremum gives H−g. The length assertion for arbitrary ideals is with this valuation-length definition, not ordinary composition length.

For each fixed finite list of layers, if the spectral digit test costs at most Λ(F)(H−g) on cell F and all successive centers retain the above hypotheses, summation gives cost ≤Λ(F) length_v(U), provided the length convention is additive on this filtration. The source's test-cost bound relies on shell construction and digit approximation, not on algebraic flatness. For a joint row map f, image and kernel lengths sum to length of L by additivity. Hence the cost of reading image then remaining kernel is bounded by these complementary lengths — no double charging overlapping row constraints.

Important limitation for upcoming realization step: valuation length on arbitrary modules is not faithful. In a nondiscrete rank-one valuation domain V with maximal ideal m, choose a nonunit a. V/m is nonzero yet its length under the cyclic valuation-length convention is inf v(m)=0. Equivalently m/(a)⊂V/(a) is proper but has length H. This is not a counterexample to faithfulness on finitely presented modules: over V a finite presentation matrix can be diagonalized by a nonzero entry of minimal valuation, which divides all entries, clearing its row and column, then inducting. A finitely presented module killed by a is a finite sum of cyclic V/(b) with nonzero b (and possibly zero summands); any nonzero summand has positive valuation length. Here m is not finitely generated (no least positive valuation), so V/m is not finitely presented. The necessary analogous result for mixed Witt rectangles and their projected image quotients must be checked under [34] §15.2, not inferred from additivity or from flatness alone.

## 4. Conditional mesh bound independently derived

After translation and adding identity rows at old starts, let B≥0 be span, E total input entropy, P* integrated joint colength on an upward-rounded common mesh, T* integrated total rectangle length, Q(t) the aligned local pressure increment with all targets multiplied by t. Assume the manuscript's projection stability, ordinary-cell exhaustion and cost bound in §3, exact full read cost BE, readiness/copy rules and joint convexity. For B=0 all reads determined at start. For B>0:
- Enlarged bars ending at B surject onto old bars, preserving the joint image because row targets are within old ends. On each shell point ρ≤ρ'≤(1+ε)ρ gives T*≤(1+ε)BE.
- Q(1)≤P* by the image bound. Full reads at sB determine the dilated rows, hence Q(s)≤sBE for s>1. For s>1+ε convexity bounds (Q(1+ε)−Q(1))/ε by (Q(s)−Q(1))/(s−1); letting s→∞ bounds this by BE. No differentiability assumption.
- Dilation by 1+ε imposes all rounded targets. After the dilated reads the inputs lie in the extended scalar kernel; reading this kernel costs at most T*−P*. Since completing determines all reads at B, BE≤Q(1)+εBE+T*−P*. Thus 0≤P*−Q(1)≤2εBE.
- If starts are a_i∈[0,B] and entropies e_i, moving starts adds pressure Σa_i e_i; rounding adds colength between that sum and (1+ε) times it. Reversing the start correction adds at most εBE, giving |P−Q|≤3εBE for original list. The coefficient has no explicit row-count dependence for fixed finite data; this is not itself a uniform interchange of limits over a growing row family. BSD p.65 uses ε=1/n, span ns and its normalization to state a 3s/n times normalized entropy bound. Raw substitution gives 3sE, so the manuscript's normalization is essential.
- [34] uses ordinary cuts, horizontal refinement, error ≤kη|d|Λ(shell) per probe at mesh width η, fixed data, inner pressure limit first; continuity for origin cuts. Those are still spectral/pressure dependencies. The inequalities here do not establish the existence of such projected words or exact read costs.

## 5. Exact finite toy checks (non-security)

Python 3 standard library only, seed 139. Free rank-two extension modeled as A_M×A_M with diagonal scalars; mixed input and output p-precisions, annihilator-compatible rows, no cryptographic targets. Tested joint image/kernel cardinality and their layer intersection after extension. These finite chain rings are not nondiscrete valuation rings and cannot verify the real spectral step. Reproduce:

```python
from itertools import product
from random import Random
rng=Random(139)
cases=checks=0
for p,M in [(2,1),(2,2),(2,3),(3,1),(3,2)]:
    for _ in range(24):
        ks=tuple(rng.randint(1,M) for _ in range(2))
        ms=tuple(rng.randint(1,M) for _ in range(2))
        C=[[p**max(k-m,0)*rng.randrange(p**min(k,m))
            for m in ms] for k in ks]
        X=list(product(*(range(p**m) for m in ms)))
        def f(x):
            return tuple(sum(c*a for c,a in zip(row,x))%p**k
                         for row,k in zip(C,ks))
        I={f(x) for x in X}
        K={x for x in X if f(x)==(0,0)}
        assert len(I)*len(K)==len(X)
        for j in range(max(ks)+1):
            def vanishes(y):
                return all(a%p**min(j,k)==0 for a,k in zip(y,ks))
            D={y for y in I if vanishes(y)}
            E={((f(x)[0],f(z)[0]),(f(x)[1],f(z)[1]))
               for x in X for z in X if vanishes(f(x)) and vanishes(f(z))}
            assert E=={((y[0],w[0]),(y[1],w[1])) for y in D for w in D}
            checks+=1
        cases+=1
assert {x for x in range(4) if 2*x%4==0}=={0,2}
assert {x for x in range(2) if 2*x%2==0}=={0,1}
print(cases,checks)
```

Observed 120 mixed-precision joint rank identities, 316 layer intersection checks, and nonflat quotient example passed, zero rounding error. No Lean/kernel run.

## 6. Next obligation

Audit [34] §15.2 rectangle duality, coherence, finite presentation and faithful length in the category actually used; compare BSD Prop. 3.43 pp.65–66 lifting rows at mixed precisions, projection length and equality by length, and test whether quotients remain finitely presented. The algebraic flatness lemma is established on explicit hypotheses; preservation after further spectral tests and the analytic cost assumptions remain open. The zero-length example is a scope warning, not a diagnosed fatal error. All-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. No decisive global gap found in this increment.
