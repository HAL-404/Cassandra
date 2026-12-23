# 068 — Common pins, local existence and tunable rank-product loss

2026-12-23 (Central). Continuation of 067, after reading the charter, current log and audit. Uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465 rechecked; its restriction-family discussion cites arithmetic tensor geometry [66, Theorem 5.8], [67] (pdftotext -layout line 568). This is the indirect candidate dependency. No changes to pre-2026-12-19 baseline.

## Pinned newer candidate sources and dependencies

[lsernau/abc-lean pin 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), beneath src/New/Model/Gaussian/ProductFormula:
- LocalFunctional.lean blob 1fc4a45ff604869b430056bf728b5c4a99329f9c, lines 62–94, 105–183, 194–242, 254–297.
- Rank.lean blob 6d5c83fd1947edc9235741d1e5f2580268db43dd, lines 145–217, 231–308, 321–388, 401–464.
- Premises: separation and extension of log-bound monoids (038), finite base-change wire bounds (039–040), existence of homogeneous curved global functional obeying Liouville, exact GHZ rate on compact k, uniform spreading loss (066), layout and rank inequalities (067), stage-size convergence and rank continuity as invoked by Rank.lean. We do **not** establish global functional existence, the non-tree seed or all stage-limit premises in this increment. Every consequence below is conditional on the stated premises. All finite-place weights are nonnegative, sum one. In spreading write lambda=V(k)>=0.

## 1. Common-pin argument and strengthened local existence

Let a be the class of a restricted finite layout T, with mass <= exp h. A pin (b,z) is a global log-bound pair with a presentation S of mass <= exp h' whose spread at a finite set Q' has size >= exp(z+lambda h'). Pins form an additive submonoid: the identity uses scalar 1 and zero log mass, and addition uses the Kronecker product, the union of marked sets, submultiplicativity of the house (hence mass <= exp(h1+h2)), and supermultiplicativity of spread size. No logarithm of a possibly zero size is used. The binary GHZ pair with its exact log value is a pin: its mass is 2 and spreading reveals the bit on range(y)+k, whose rate is at least V(range(y))+V(k); hence the required gain. Repeated labels cause no change in the finite range.

At a valued point v, any functional obeying the transported global log bounds and exact equality on all transported pins is local: pin equality implies binary GHZ equality, and domination follows by applying all strict real log upper bounds to F(a) and taking the infimum (including F(a)=0). Thus, if every local functional has value < exp(y_i) on a, the abstract separation lemma yields a pin e_i such that (a,y_i)+e_i is a local implied log bound. The base-change image of the pins is a submonoid; lifting a pin from its image needs no injectivity of the map. Take e=sum_i e_i=(b,z), a pin. At place i, add the other pins, which are global bounds and hence local bounds; closure yields the simultaneous implied log bound (a,y_i)+e. The finite index set is essential here.

Apply the assumed spread Liouville bound to T tensor S:
  spread(T)*exp(z+lambda h') <= spread(T tensor S)
  <= exp(sum_i omega_i(y_i+z)+lambda(h+h'))
  = exp(sum_i omega_i y_i+lambda h)*exp(z+lambda h').
Divide by the strictly positive pin factor. This proves size_spread_le given the upstream separation, layout and spreading hypotheses, including when spread(T)=0.

**New stronger conditional lemma** (source 233 only states existence at one point): for EVERY j with omega_j>0, a local functional exists. Suppose none at j. Use the layout of scalar 1 on one sample with empty marked set, h=0. Every local functional evaluates scalar 1 to 1. Set y_j=-2/omega_j, y_i=1 otherwise. All strict hypotheses hold (vacuously at j and strictly elsewhere). Then 1<=exp(-2+1-omega_j)<1, contradiction. This does not assert anything at a zero-weight point; its hypothesis should not be dropped in the strict formula without supplying a finite bound there. In the finite prime ensemble all weights are positive. The original source also establishes individual prime nonemptiness by applying its weaker theorem to singleton ensembles (Rank.lean 429–431).

**Closed endpoint version:** let Z_i>=0 be finite upper bounds for all local sizes at every positive-weight point. At zero-weight points choose a strict finite upper bound from F domination for the fixed finite sample layout (or any if no functions). For each epsilon>0 choose y_i=log(Z_i+epsilon) at positive weights and apply the preceding inequality. Continuity of each x^omega on [0,infty) for omega>0 gives spread(T)<=exp(lambda h)*product_{omega_i>0} Z_i^omega_i. In particular if any such Z_i is zero, so is spread(T). When mass m>0 take h=log m; when m=0 the coefficients are all zero so the layout size is zero directly, even for lambda=0. The upper-bound assumption applies to all functionals, not one arbitrarily picked functional per point.

Trivial base valuation extension (62–94): use singleton weight 1 and lambda=0; the scalar product condition holds because a nonzero base integer has local value 1. Every locally implied log bound y on a thus satisfies F(a)<=exp y by Liouville. Together with finite wire bounds on the target, the exact extension theorem (038) extends F to a functional G0 agreeing on all base tensors; agreement also gives GHZ and domination. This argument cannot yield arbitrary exact extensions at a nontrivial valuation: e.g. scalar p has base global value 1 but local scalar norm exp(-t ord_p(p))<1 for t>0.

## 2. Arithmetic inputs (historical, not new proof claims)

For K a number field of degree d and nonzero integral a, the ideal (a) factors uniquely; N((a))=|N_K/Q(a)|=product_p N(p)^ord_p(a). All exponents are nonnegative. Field norm is the product over the d embeddings into C, so its absolute value is at most house(a)^d. Every N(p)>=2. Taking logs and dividing by d proves sum_{p in P} w_p ord_p(a)<=log house(a)<=h, with w_p=log N(p)/d. For P finite nonempty W=sum w_p>0. For t>0, put omega_p=w_p/W, lambda=t/W. Since y_p>=-t ord_p(a), sum omega_p y_p+lambda h>=0. This uses integrality and nonzero a; a fractional element has possibly negative omitted orders and the truncation inequality is not automatic (a=1/2 in Q, P={3}: 0>log(1/2)).

Sources verified independently, historical dated course notes:
- Andrew V. Sutherland, MIT 18.785 Fall 2021, lecture 6 (2021-09-27), Props. 6.6 and 6.7 (principal ideal norm agrees with field norm and multiplicativity), [PDF](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec6.pdf).
- Same course, lecture 10 (dated 2019-10-13 on notes), Theorem 10.4(i)–(iii), [PDF](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec10.pdf): a finite extension of a complete DVR fraction field has unique extended absolute value, given by the field norm to power 1/[L:K], with integral valuation ring. Do not invoke uniqueness for an incomplete base. For the algebraic closure E of K, embed E over K into an algebraic closure of the prime completion K_p; extend its valuation compatibly over all finite extensions by uniqueness and restrict to E. This proves the required extension of exp(-t ord_p) without assuming completeness of E. Every integral element has value <=1 because its monic equation over Z would otherwise have strictly dominant leading term, impossible in a nonarchimedean field. Hence restriction is a valued point of the ring of integers. For arbitrary E/K (the larger source statement), choose a transcendence basis, extend by the multiplicative Gauss absolute value on its rational function field (normalize polynomials by maximal coefficient and reduce to a nonzero product over the residue field), then extend across the algebraic step by the general complete nonarchimedean extension theorem. The cited complete DVR theorem suffices for the rank application's algebraic E; the Gauss basis can be infinite with each polynomial involving finitely many variables; here the Gauss valuation remains discrete. This is a classical characteristic-zero argument, not a Lean check of FunctionField.exists_valuation_comap_eq.

## 3. Rank-product estimate with arbitrary positive error (conditional)

Read Rank.lean 145–464. Reconstruct explicit budgets using its stage convergence, large-block and rank continuity prerequisites. Fix a nonempty-row surjective integral matrix, H=sum_j log(row mass), column labels p, finite nonempty prime set P. Every row has nonzero mass >=1. Let eta>0; choose four positive budgets alpha,beta,gamma,delta with sum<=eta. Each is fixed before choosing the scale t>0; no claim of uniformity over eta.

- Rows: h_j=log(row mass). The derivative at u=0 of sum_j exp(u h_j) is H. Choose u>0 small so this sum < #rows+u(H+alpha). By the rank upper bound for row shifts and eventual_sum_le_of_rank_lt, any large block at small t and z just below global rank has sum h_j <= n(H+alpha)/z after dividing by u.
- Columns: divide the entry houses by row bounds. Their column sums s_i have total <=#rows. Choose epsilon>0 with #columns*epsilon<beta; c_i=log(s_i+epsilon). Thus sum exp(c_i)<#rows+beta. Same stage lemma gives sum c_i<=n beta/z on the large block.
- For this block, each product of coefficients has house <= exp(n(H+alpha)/z) times the product of row-normalized entries. Summing over the possible row words or column words separately bounds the remaining sum by exp(n beta/z) times the number of row words or column words, respectively: expand each product of fibre sums (nonnegative), and sum over rearrangements. Taking the minimum gives mass <= exp(n (H+alpha+beta)/z+M), M=log(min(#row words,#column words)). This is the same source proof with both fixed units replaced; importantly beta>0 for the row-side relaxation.
- Fix t and z>0, W>0 and lambda=t/W. Local per-stage sizes are bounded by global sizes (G0 extension). For each prime choose a stage-dependent functional within lambda*delta/2 of the stage supremum; stage convergence for the chosen family gives all local stage sizes <= Z_i+lambda*delta eventually, where Z_i is its limit rank. As in Rank.lean 373–388 and 445–446, each rank is <= the global rank on integral matrices. This step assumes convergence for such varying families, not just pointwise convergence of fixed functionals.
- Let B=H+alpha+beta and write U>0 for the block weight. Choose exp(zeta) strictly between z^n/U and the unweighted block global size, using largeness (n>0 since n=0 block cannot be strictly larger than 1). By the block-size bound at all local points, unweighted local sizes are strictly < exp(zeta+n/z*(Z_i+lambda*delta-z)). Use common-pin inequality for the spread. Uniform late-stage spreading with loss parameter lambda*gamma/z (066; source 331 uses lambda/z) gives lower spread strictly > exp(zeta+lambda M-n*lambda*gamma/z). The preceding mass bound gives upper spread <= exp(zeta+n/z*(sum omega_i (Z_i+lambda*delta)-z)+lambda*(n B/z+M)). Cancel zeta and lambda M, divide by n/z>0, obtain z<sum omega_i Z_i+lambda*(B+gamma+delta). This intersection of eventual statements is for each fixed t,z; no uniform threshold in t,z is needed.
- Take z upward to global rank r, obtaining r<=sum omega_i Z_i+lambda(H+eta). Multiply by 1/lambda=W/t>0 and use sum omega=1:
  sum_{p in P} w_p (r-Z_p)/t <= H+eta.
The same frequent small-scale quantifiers as Rank.lean 401–464 are preserved, because the shifts/budgets are fixed before t and the local rank family after t but before z. This yields a conditional strengthening of H+4 to H+eta for every eta>0, with potentially DIFFERENT rank families and scales for different eta. It does not claim an exact H bound at any fixed family, nor interchange t->0 and eta->0. No source constants or files were modified. The historical results alone cannot supply the global functional or stage-limit conditions.

## 4. Exact finite evidence, reproducible standard Python 3

Executed locally; no external targets, floating-point evaluation, or Lean kernel. Gaussian-integer test primes 1+i (norm 2), 3 (norm 9; inert since -1 has no root mod 3), 2+i and 2-i (distinct norm-5 primes). Divisibility uses exact conjugate multiplication. The 16 subset checks cover all (a,b) in [-12,12]^2 except (0,0). The other checks are exact rational exponent arithmetic, not evidence of existence of actual tensor functionals.

```python
from itertools import product
from fractions import Fraction as Q
primes=[(1,1),(3,0),(2,1),(2,-1)]
def norm(z): return z[0]**2+z[1]**2
def ordp(z,p):
    a,b=z;c,d=p;n=norm(p);e=0
    while (a*c+b*d)%n==0 and (b*c-a*d)%n==0:
        a,b=(a*c+b*d)//n,(b*c-a*d)//n;e+=1
    return e
cases=0
for z in product(range(-12,13),repeat=2):
    if z==(0,0): continue
    for mask in range(16):
        f=1
        for j,p in enumerate(primes):
            if mask>>j&1: f*=norm(p)**ordp(z,p)
        assert norm(z)%f==0
        cases+=1
empty=0
for d in range(1,25):
    for k in range(1,d+1):
        w=Q(k,d)
        assert w*(-2/w)+(1-w)<0
        empty+=1
canc=0
for den in range(1,10):
    for a in range(den+1):
        for b in range(den-a+1):
            ws=[Q(a,den),Q(b,den),Q(den-a-b,den)]
            for y in product(range(-2,3),repeat=3):
                z=Q(2,3);l=Q(5,7);h=Q(3,4);hp=Q(-1,2)
                assert sum(w*(v+z) for w,v in zip(ws,y))+l*(h+hp)==sum(w*v for w,v in zip(ws,y))+l*h+z+l*hp
                canc+=1
print(cases,empty,canc)
```

Output: 9984 300 27375. All assertions passed, zero arithmetic error. No cryptographic relevance claimed.

## Status and next obligation

The common-pin cancellation and positive-weight nonemptiness, closed endpoint, classical finite-prime premise and tunable rank-product error are conditional mathematical findings. Next independently verify rank-existence/stage-limit quantification for varying local functional families and small-scale local/global analytic comparison. Non-tree seed, ERH, and BSD are unresolved independently; no decisive global gap shown. No Lean/lake installed here; no kernel verification performed.
