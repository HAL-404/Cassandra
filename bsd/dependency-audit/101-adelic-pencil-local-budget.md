# 101 — Adelic pencil law: local Taylor transport and sharper collision budget

Date 2026-12-26 (Central). Continuation of 100; starting main 0ea2da5e6aca6986506fa22adca016b9e4e231f2; private visibility and push access checked. **Finite DVR algebra independently proved; quantitative pencil estimate conditional on candidate rank-module, slope and pairing laws.**

## Provenance and dependency boundary

Read RESEARCH_CHARTER.md (69cd9bb0086b34a0db82e7916852ed943cd0dada), current research log (8c6f021f1befb23da65b522b1945486c35f0aadc) and audit 100 (15415e8f42568159a92e9471355ace7f2143fb22), plus audit 099. Pinned public candidate lsernau/abc-lean commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16:
- [Pencil/Law.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Law.lean), blob 5e47df2ef758083173003743e866403ea0376677, local evaluation and coefficient divisibility; 251–267 capacity application; 283–340 nearest-point lattice; 352–386 shift cancellation; 397–429 global assembly.
- [Pencil/Capacity.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean), blob f867a7dc02e044ed7b976bf6d3987c235ea721b8, 421–503, capacity_bound.
- [Adelic/LocalPairing.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/LocalPairing.lean), blob 926b05635d2c5bfcea4954957f8795eab00a00fb, sum_adelicDeg_step, slope_inequality_row, pairing and pair_eq_of_subset.
- Pencil/FarPoint.lean bbc47563903938a1e8bfd794d4eaad6be8604851; WittVanishing/DigitHeight/FarPencilLaw.lean 7d31415e8e9de01e5af500ccdbc95c6aedcdebe1 (finite-law consumer).
- Historical comparator: J.-B. Bost, *Evaluation maps, slopes, and algebraicity criteria*, ICM Madrid (2006), vol. II, pp. 537–562, specifically pp. 538–539, [proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2006.2/ICM2006.2.ocr.pdf#page=548). Checked the discussion of injective evaluation maps, heights and maximal slopes. This concerns ordinary hermitian vector bundles; it does not establish the candidate's normalized Gaussian/adelic model degree, slope inequalities, or definability. MIT 2021 ideal factorization reference from audit 099 remains applicable. No changes to pre-Dec-19 historical baseline.
- Uploaded BSD manuscript SHA256 rechecked, unchanged 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Read manuscript Example 3.72 (slope-cut internal optimization) and Definitions 15.7–15.8 (origin-jet lattice modification and slope prefixes, near p. 877); those rely on legal internal choices and scored bundles. Similar vocabulary does not identify these objects with the public candidate's adelic model or supply its slope law. Candidate pencil law is a separate dependency, not a theorem of that manuscript.

## 1. Local Rees evaluations, finite free lattice case (proved)

Let O be a discrete valuation ring with uniformizer π and field of fractions F, L a finite free O-lattice in a finite-dimensional F-vector space W, x a decreasing filtration of W with integer jumps in [-R,R]. Use a basis adapted simultaneously to L and x: the finite chain of lattices L∩x_s consists of saturated submodules (if πv belongs to a vector subspace then v belongs too), so the successive quotients are finite torsion-free modules over a PID and hence free. Successively lifting bases of these quotients gives the adapted basis e_i. Write λ_i for its jumps after shift -R, so -2R≤λ_i≤0. For integer α≥0 the Rees lattice of α(x-R) is exactly ⊕_i π^(-αλ_i) O e_i: expanding each filtered step in its basis proves both inclusions. 

For integral marked point b choose U=X-bY,V=Y, or at infinity U=Y,V=X. This is an invertible integral change of variables. Let f homogeneous of degree d with vector coefficients in Rees(α(x-R)), and assume its jet of order j at b lies in x_(R-j), i.e. in span of those e_i with λ_i≥-j. In the expansion f=Σ_j c_j U^j V^(d-j), every e_i component of c_j vanishes unless j≥-λ_i and otherwise has valuation≥-αλ_i. At (t,Q) with integral t,Q and U(t,Q) nonzero of valuation e≥0, its j-th contribution has valuation at least -αλ_i+ej≥-(α+e)λ_i (since V is integral). The nonarchimedean triangle inequality shows f(t,Q)∈Rees((α+e)(x-R)). This proves the concrete lattice version of homogeneousEvalMatrix_mem_reesHom, precisely for integral α,e needed in Law. It explains why the bound does not require an estimate on the number of terms. If the jet constraints are dropped the conclusion can fail: α=0, jump -1, e=1 and constant polynomial 1.

A second independent algebraic lemma: if t,Q are primitive over O, choose α₀,β₀∈O with Qβ₀+tα₀=1. L₀=QX-tY and M₀=α₀ X+β₀ Y are a unimodular pair of variables. If a homogeneous vector polynomial f over F is divisible by L₀^n and its coefficients are in any O-lattice Λ, then write f in the L₀,M₀ variables; coefficients are still in Λ. All powers of L₀ below n have coefficient zero, so the quotient g=f/L₀^n has coefficients in Λ, also after inverse substitution. In original coordinates,
 f(t+Z,Q)=Q^n Z^n g(t+Z,Q).
Thus its coefficient of Z^n is Q^n g(t,Q), earlier coefficients zero. If g(t,Q) lies in the target Rees lattice Λζ, this coefficient lies in π^(n ord Q)Λζ, which is the shift ζ-n ord Q. Coprimality is essential to the integral-quotient conclusion (L₀=2X, f=X over Z_(2) gives quotient 1/2). This reconstructs the integral mechanism of Law.coeff_mem_reesHom in finite rank. The abstract rank-module maps and real shifts in the candidate are still source premises, not consequences of this finite-rank argument.

## 2. Capacity telescoping and error (conditional)

Capacity 443–503 uses E=Σ_v a_v+ρ with a_v≥R_v, ρ=Σ_v R_v; assumes definable steps, saturation of sections, integral basis forms spanning the homogeneous polynomials, smallness on discs, and explicit Rees maps. Put n=E-e-1 in its filtration of section spaces S_e. The jet of order n has image V_e and kernel S_e by saturation at the unmarked point. In ordinary algebra the kernel identity follows since division by X-x away from the marked points preserves the requisite jets; the model version uses its actual stated saturation lemma. Assume the stated row slope inequality and degree identities. The combined archimedean and local radius is γ=log r₀+Σ_p λ_p d_p. The row's rate is (ρ-1/2-n)γ=-(Σ a_v-e-1/2)γ. The E inequalities δ(e+1)-δ(e)≤χ(e)+1 telescope to δ(E)-δ(0)≤Σχ(e)+E. For an integer jump j∈[-R,R], the signed sum of consecutive half-integers from -R to j is exactly (j²-R²)/2. With normalized ranks summing to one, this proves the square term in the degree-step sum, including negative jumps. Adding the node estimate cancels the common ρ deg(W) and gives Capacity's advertised expression, conditional on its node estimate and slope inequality (not independently discharged).

For Law's monomial choice a_v=R_v, E=2ρ, radius 1 at marked points, radius Q at t/Q, d_p=ord_p Q; product formula for norms gives γ=2 log Q. For finite nodes -i, max coordinate length of the radius-one disc is ≤k+1, and the infinity chart has length 1. For (t+Z,Q) at radius Q, the two coordinate lengths are ≤(3/2)Q. Submultiplicativity verifies the source disc size bounds (which use the looser log size σ=(2ρ−1)(k+1) at nodes, σ+(2ρ−1)log Q at target). For ρ≥1 the exact error from the quoted capacity estimate is
 C_cap = 2ρ(2ρ−1)(k+1)+2ρ(3+log(2ρ)).
Since log(2ρ)≤ρ for integers ρ≥1 (derivative 1/ρ≤1 for ρ≥1 and log2<1), C_cap≤4ρ²(k+1)+8ρ². The zero-range case ρ=0 has all zero weights, zero fibre and zero height/pairing terms; define error zero without taking the analytic logarithm of 0. This is a sharper scalar bound than 40ρ²(k+1)². It is uniform in t,Q; no claim of independently proving capacity_bound itself.

## 3. Nearest marked point: improved local collision bound

Let u_0=aQ, u_i=t+iQ (1≤i≤k), with primitive t,Q, Q>0, 2H(t)≤Q and a|Q^m. Write e_p(v)=ord_p(u_v); choose near(p) maximizing e_p(v) over all nodes. This maximizer can be chosen arbitrarily in a tie. Audit 099 gives (u_i,u_j)=(u_i,i-j) for i,j≥1, i≠j, and (u_0,u_i)=O_F. Define D_i=lcm(1,...,max(i-1,k-i)) with empty lcm 1. If i≥1 and i≠near(p), then e_p(i)=min(e_p(i),e_p(near)), which is zero when near=0, otherwise at most ord_p(i-near)≤ord_p(D_i). If 0 is not near, e_p(0)=0. This improves the k! overlap bound in Law 326–340; for k=1 and k=2 all collision losses are zero since D_i=1.

Assume source norm bound |β_p(z)|≤||w+ρ||·||z||, with z_v=e_p(v)(y_v-R_v); ||w+ρ||≤2ρ, ||y_v-R_v||≤2R_v. Then omitting all nonnearest target pairings costs at most
 E_p=4ρ Σ_(i finite, i≠near) R_i e_p(i) ≤4ρ Σ_(i finite) R_i ord_p(D_i).
Summing with λ_p=log Np/[F:Q] (nonnegative), over support of all u_v and a,Q, and using norm formula for rational integers gives exact sufficient upper error
 C_coll=4ρ Σ_(i=1)^k R_i log D_i.
No extra factor from ramification since ord_p already normalized in the ideal norm formula. This is independent of t,Q,a, depends only on nodes and jump bounds, and ≤4ρ² log(k!)≤4ρ²(k+1)². It may be zero even when k! is not 1. More precise a posteriori bound is obtained by using E_p itself; that bound may depend on t,Q.

## 4. Shift cancellation and complete conditional estimate

Assume the source shift laws and mean identity μ_w=Σ_v μ_v, with |μ_v|≤R_v. Set g_v=R_v μ_w+ρ(R_v-μ_v). Then Σ g_v=ρ². For ν_v=log|N(u_v)|/[F:Q], the target shifted pairing equals unshifted minus ν_v g_v. The sum of source shifted pairings equals unshifted minus log(a) g_0: expand both shifts to get log(a)(ρ μ_0-R_0 Σ μ_v-ρR_0). Hence the shift remainder after cancellation of ρ²log Q is exactly
 C_shift_exact=Σ_(i=1)^k (log Q-ν_i)g_i
because ν_0=log a+log Q. From audit 099, ν_i-log Q∈[log(i-1/2), log(i+1/2)] so |ν_i-log Q|≤log(i+1) for every i≥1. Furthermore g_i=ρR_i-(ρ-R_i)μ_i+R_iΣ_(v≠i)μ_v gives the two-sided interval [2R_i²-ρR_i,3ρR_i-2R_i²]. Thus the uniform bound
 C_shift=Σ_(i=1)^k (3ρR_i-2R_i²) log(i+1)
is sufficient, no infinity error. For i≥2, log Q-ν_i≤0, so the sharper one-sided term max(ρR_i-2R_i²,0)log(i+1/2) is also valid. The potentially negative shift remainder should not simply be discarded without sign proof.

Adding §2 capacity bound, §3 local pairing cost and §4 shift identity yields the candidate's finite-law inequality
 H(w)+log Q||w||² ≤ Σ_v (H(y_v)-b_a(y_v,y_0)) + Σ_v b_(u_v)(w,y_v) + C_cap+C_coll+C_shift.
These errors are no larger than the source combined 47ρ²(k+1)² (use its separate three envelopes); they are uniform in t,Q,a. For fixed jump range per node the dominant improved envelope before factorial-scale division is O(ρ² (k+1)log(k+1)), as log D_i≤log((k-1)!)≤(k-1)log(k-1) for k≥2. This is an algebraic refinement under all the original source hypotheses, not a verified adelic model construction. For the FarPencilLaw consumer, ε=C_cap+C_coll+C_shift with ρ=(k+1)hR, h=factorial scale; dividing by h² bounds ε/h² uniformly by
 (k+1)² R²[4(k+1)+8+4log D_max+3log(k+1)]
where D_max=lcm(1,...,max(k-1,0)). No exchange of limits claimed beyond the source's fixed t,Q,a and its stated convergence/approximation premises.

## 5. Exact tests (standard Python)

Finite rational-integer examples, not a model test. Rees evaluation tests the scalar adapted components at a nonzero local parameter; jet test checks exact polynomial coefficients. The collision test asserts all gcd identities and valuation bounds including Q=1,t=0, where u_i=i. No rounding.

```python
from math import gcd, lcm, comb
from itertools import product
def val(a,p):
    assert a
    a=abs(a); r=0
    while a%p==0: a//=p; r+=1
    return r
def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B): C[i+j]+=a*b
    return C
checks=0
for Q in range(1,31):
 for t in range(-Q//2,Q//2+1):
  if 2*abs(t)>Q or gcd(t,Q)!=1:continue
  for k in range(1,11):
   for a in (1,Q,Q*Q):
    us=[a*Q]+[t+i*Q for i in range(1,k+1)]
    for i in range(1,k+1):
     D=lcm(*range(1,max(i-1,k-i)+1)) if k>1 else 1
     assert gcd(us[i],us[0])==1
     for j in range(1,k+1):
      if i!=j:
       assert gcd(us[i],us[j])==gcd(us[i],abs(i-j))
       assert D%gcd(us[i],us[j])==0
    for p in (2,3,5,7,11,13,17,19,23,29,31):
     es=[val(u,p) for u in us]; near=max(range(k+1),key=lambda i:es[i])
     assert sum(e for i,e in enumerate(es) if i!=near and i==0)==0
     for i in range(1,k+1):
      if i==near:continue
      D=lcm(*range(1,max(i-1,k-i)+1)) if k>1 else 1
      assert es[i]<=val(D,p)
     checks+=1
print('overlap cases',checks)
evals=divs=0
for p,alpha,h,d,e in product((2,3,5),range(3),range(5),range(5),range(4)):
 # jump -h; homogeneous f(U,V) with coefficients on monomial U^j V^(d-j)
 u=p**e; v=1+p; A=[0 if j<h else p**(alpha*h)*((-1)**j)*(j+1) for j in range(d+1)]
 value=sum(c*u**j*v**(d-j) for j,c in enumerate(A))
 assert value%p**((alpha+e)*h)==0
 evals+=1
for t,Q,n,d in product(range(-4,5),range(1,10),range(5),range(5)):
 if gcd(t,Q)!=1:continue
 # g(X,Y)=sum (j+1) X^j Y^(d-j)
 G=[sum((j+1)*comb(j,i)*t**(j-i)*Q**(d-j) for j in range(i,d+1)) for i in range(d+1)]
 # direct expansion of L(t+Z,Q)=QZ from linear form coefficients
 L=[Q*t-t*Q,Q]; F=G
 for _ in range(n):F=mul(F,L)
 assert all(c==0 for c in F[:n]) and F[n]==Q**n*G[0]
 divs+=1
print('Rees scalar evaluations',evals,'jet divisibility',divs)
```
Output:
```
overlap cases 92070
Rees scalar evaluations 900 jet divisibility 1275
```

## Next

Continue the remaining abstract capacity premises, especially the node-degree slope estimate and actual rank-module lattice map transport; then independent-noise height consumer. The ordinary finite DVR case and error assembly are verified, not the Gaussian model, the source kernel, or its applicability to BSD. Lean/lake absent. Non-tree seed, manuscript-model bridge, ERH, and BSD independently unestablished; no decisive global gap yet proved.
