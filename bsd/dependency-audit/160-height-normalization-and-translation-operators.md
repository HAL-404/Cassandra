# Audit 160 — relative height normalization, labels and operator arithmetic

Date: 2026-12-29 (America/Chicago). Continuation of audit 159. Candidate manuscript: uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Pagination below is the printed PDF pagination. Scope: §§4.1.1–2 pp.118–120, forward check §4.4.1 p.128. Rank r = r_alg > 0; rank fixed, not growing with n. No change to dated pre-2026-12-19 baseline; candidate claims kept separately. No cryptographic targets or attack evaluation.

## 1. Relative Gram estimate (proved, under classical height pairing)

Let H be the fixed positive-definite Gram matrix on a free Mordell–Weil basis P_1,...,P_r, with the convention hhat(P)=<P,P> for the theta line. Choose real columns q_i with Q^T H Q=I. Round M sqrt(h_*) q_i to nearest integer coordinate vector k_i. Choose y_i with M y_i=sum_l k_li P_l; all choices differ by M-torsion, whose pairing with everything is zero by bilinearity. Write x_i=k_i/(M sqrt(h_*))=q_i+e_i. In the H norm, ||e_i||_H <= delta := sqrt(r lambda_max(H))/(2 M sqrt(h_*)). Cauchy–Schwarz gives |<y_i,y_j>/h_* - delta_ij| <= 2 delta+delta^2. More strongly, set V to the matrix of errors in an H-orthonormal coordinate system. Its operator norm is at most sqrt(r) delta by the Frobenius norm bound. Therefore for EVERY real vector a,

    |a^T (G/h_* - I) a| <= (2 sqrt(r) delta + r delta^2) ||a||_2^2,

where G is the Gram of y_i. This follows by expanding (I+V)^T(I+V) in the q_i coordinates. Zero vector included. For a nonzero a this is a relative error uniform in a, not merely an absolute estimate on a fixed vector.

Using z_i=(M/c)y_i, eta=d_v(kappa c/M)^2, h_*=nR/(d_h kappa^2) and B^2=d_h/(Rd_v), we have exactly (eta B^2/n)(M/c)^2 h_*=1. Consequently for every integer tuple j,

    |(eta/n) hhat(sum_i j_i z_i) - ||j/B||_2^2|
      <= (2 sqrt(r) delta + r delta^2) ||j/B||_2^2.

The candidate's rounding argument p.36 after (3.5), including Example 3.14, gives log(M sqrt(h_*)) ~ J^2/2; under its scale separation J^2/log n -> infinity this error is smaller than n^(-a) for each fixed a. IMPORTANT: the displayed absolute o(n^-a) in (3.5) alone does not imply the stronger *relative* claim p.118 when h_* itself tends rapidly to zero (e.g. h_*=exp(-n), G=2h_* in rank one). The explicit rounding construction repairs this logical distinction; no counterexample to that construction. This is a quantitative finite-dimensional calculation, not evidence for the global model.

## 2. Labels and theta multipliers

Use the rigidified symmetric theta line, and its Poincare biextension P(x,z), whose fiber is Theta(x+z) tensor Theta(x)^(-1) tensor Theta(z)^(-1) with the rigidifying factor at zero understood. By the biextension tensor maps P(cx,jz_i) is canonically identified with P(x,cjz_i)=P(x,Mjy_i)=P(Mx,jy_i)=the rigidified trivial line for x in E[M]. This is an isomorphism of one-dimensional lines, not equality of chosen numeric frames. Removing Theta(jz_i-b) tensor Theta(-b)^(-1) gives precisely this line in the ratio (4.1). On replacing jy_i by jy_i+t, t in E[M], the ratio of trivializations is the torsion pairing: indeed, on P(x,t)^tensor M the M-fold multiplication in the first variable and the M-fold multiplication in the second variable each map to a rigidified zero fiber. Comparing those maps gives a bicharacter in mu_M by biextension compatibility, the Weil pairing for the principal polarization up to inverse convention. Definition 3.6 and §4.1.1 explicitly orient the *scalar reading* so the multiplier is e(x,t). Inverting the identification of lines inverts this convention; it would be incorrect to silently use a different sign. Perfectness makes the map x -> (t -> e(x,t)) all characters of E[M] in the splitting field.

M y_i is rational, hence t_i=gamma^(-1)y_i-y_i is M-torsion for every branch gamma. Marker and shear commute by Definition 4.1, so applying U^j gives character factor e(x_i,jt_i) on direction i, exactly the label difference for jy_i. For two automorphisms gamma,delta, with left action and product gamma delta, t_(gamma delta)=delta^(-1)t_gamma+t_delta. No group law G(j+k)=G(j)G(k) follows: M(j) is a theta multiplier at a particular shift and may not commute with shear or satisfy that identity. Actual permutations, spectator multiplicities, global normalized frames, their metrics, and compatibility with the local category remain upstream hypotheses (Def.3.17–18, Lemma 3.11, Def.4.1).

Nonvanishing: ordinary torsion killed by D (dyadic), auxiliary b of order L=5^a7^b' with both odd components nontrivial. At any ordinary shift z and dyadic p, p-b+z cannot equal O, since then b is ordinary torsion of order dividing D. Same for denominator p-b. For basic test X(l·p +/- b)-X(2b), poles are absent since l·p is dyadic torsion and b,2b nonzero of odd order. In characteristic not 2 or 3, equality of finite X-coordinates means equality or negation of points on a short Weierstrass model. A zero would force l·p in {+b,-b,+3b,-3b}, nonzero of odd order, impossible. Smaller dyadic multipliers preserve this argument.

At a good test prime q outside fixed exceptional set containing 2,3,5,7 and model denominators, reduction of prime-to-q torsion is injective. If D z is rational, reduction of z has order dividing D #E(F_q); this also holds for p+z. The two auxiliary prime powers exceed #E(F_q) by the manuscript's choices (Lemma 3.19, p.39); neither prime divides D. Thus neither auxiliary component can be canceled, including in the potential +/-3b collision (3 prime to L). All X values are finite on reduction and difference is nonzero, hence basic tests valuation units in the integral Weierstrass model. For theta scalar unit and archimedean bounds one additionally needs the model metric and normalized frames of Lemma 3.19, not just geometric nonvanishing.

Formal test: at t=0 its scalar equals 1 by the rigidification and the two nonvanishing sections, assuming the prescribed frames/trivializations. In K[t]/(t^k') a polynomial f=sum a_i t^i with a_0=1 has unique inverse with b_0=1, b_i=-sum_{j=1}^i a_j b_{i-j}. Over any valuation ring containing the a_i the inverse is integral too. This is an exact identity, independent of analytic radius estimates.

## 3. Fourier costs (conditional on scalar estimates; arithmetic transfer proved)

For T=E[M]^r, N=|T|=M^(2r), let P_t be the commuting permutation action and chi_x(t)=prod_i e(x_i,t_i). Over a characteristic-zero field containing mu_M the spectral projector is

    Q_x = N^(-1) sum_{t in T} chi_x(t)^(-1) P_t.

Character orthogonality implies Q_x Q_y=delta_xy Q_x and sum_x Q_x=I even when some characters fail to occur. Indeed summing over T gives zero for a nontrivial character by translating the sum by an element on which its value differs from 1; convolution in the group ring gives the projector identities. P_t Q_x=chi_x(t) Q_x. At every archimedean embedding each row sum of absolute values of Q_x is <=1 by triangle inequality, and N Q_x is integral (roots of unity integral). For A=sum_x alpha_x Q_x, if a positive integer D0 clears all alpha_x, D0 N clears A and ||A||_infty <= N max_x |alpha_x|. Thus log-plus numerator norm /n is at most (log D0+2 log N+max_x log-plus |alpha_x|)/n (one log N from row summation and the other from denominator clearing); log denominator /n <= (log D0+log N)/n. A branch permutation has row norm one and adds no denominators. If every alpha_x is nonzero, the inverse on the represented spectrum is sum_x alpha_x^(-1) Q_x (and compose with inverse permutation in reverse order). At q not dividing M, scalar units imply both matrices integral over the valuation ring. No regular representation multiplicity hypothesis needed. Bounds uniform across spectators require simultaneous scalar estimates and a common denominator, not separate per-character denominators multiplied together.

Insert manuscript Lemma 3.19 one-sided bound hhat(jz_i) and its fixed-exceptional-set denominator estimates. Sum across r directions and use Section 1 to obtain the asserted archimedean residue bound r (j/B)^2/eta conditional on negligible denominator and Fourier costs at f. Scaling c by a dyadic q' dividing M/c while dividing z_i by q' keeps label and reduces each height exactly by q'^2. The uniform scalar estimates and frame assumptions are essential.

Forward check of §4.4.1 p.128: assume the stated coefficient bound for formal f and reciprocal f^(-1), denom B_QI^(i+2), log-plus <= C(i+1) log(2M ord(b)), with fixed B_QI, C. For truncation k'=floor(n lambda^1.7) >=1 use B_QI^(k'+1) as a single common denominator. Toeplitz multiplication has row norm <= k' times maximum coefficient. Combining Fourier and truncation bounds gives numerator and denominator costs

    O((k'+r) log(2M ord(b))/n + log(k'+1)/n).

Under log(2M ord(b))=lambda^(-o(1)), lambda ->0, and (r log(2M ord(b))+log(k'+1))/n=o(lambda^1.69), this is o(lambda^1.69) since lambda^0.01 absorbs the subpower logarithm. The coefficient bound itself uses Theorem 3.7 and its Cauchy disk/metric estimates; not independently derived from this algebra calculation. In particular invertibility alone does not bound inverse cost, and an archimedean scalar bound alone does not bound denominators.

## 4. Flag height, Definition 4.4 (proved formal identities)

For nested actual upper subbundles Z0=V,...,Zk, Z_(k+1)=0 and increasing scores a_i, telescope
    H(Z) = -sum_{i=0}^k a_i (deg Z_i - deg Z_(i+1))/ell(V).
Since ell(V)>0, score shift a_i -> a_i+s gives H -> H - s deg V/ell(V); positive score rescaling multiplies H accordingly. Inserting a cut with an identical score via the difference formula leaves H unchanged; a one-cut {0,1} score is -deg(U)/ell(V). Signed degree increments are not automatically probabilities. These identities do not authorize replacing actual cuts by arbitrary strictification-equivalent representatives when computing degrees; the manuscript explicitly warns of this p.120. Stability in the length quotient is not literal equality of actual cut degrees.

## 5. Source checks, dated classical versus candidate

- Classical: Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed. (2009), Ch.VII Prop.3.1 (prime-to-residue-characteristic torsion reduction) and Ch.VIII §9 (quadratic positive-definite height pairing modulo torsion), as cited by manuscript [46]. Public Ch.VII copy: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf. Independent comparator A. Snowden, University of Michigan 2013 Lecture 8, https://public.websites.umich.edu/asnowden/teaching/2013/679/L08.html .
- Classical: MIT 18.783 Lecture 23 (2022), theorem at PDF lines 516–531, https://math.mit.edu/classes/18.783/2022/LectureSlides23.pdf : pairing bilinear, alternating and nondegenerate for torsion order prime to characteristic. Over a splitting field it identifies the full character group. No conjectural BSD statement used.
- Height comparator: Stanford BSD seminar notes, §3.2 Theorem 3.2.3 and Remark 3.2.2, PDF lines 308–338, https://virtualmath1.stanford.edu/~conrad/BSDseminar/Notes/L2.pdf . The Mumford polarization pairing there is twice the bilinear form of a symmetric canonical quadratic height; this audit uses the candidate's diagonal-height convention, not that factor-two convention. Notes undated in retrieved excerpt; classical content, not assigned a publication date.
- Biextension comparison: *Weil pairings and Morava K-theory* (2000), §3 Eq.(3.1), search-index excerpt identifies the two n-fold multiplication maps through the n-th tensor power and pairing via comparison on torsion. https://www.sciencedirect.com/science/article/pii/S0040938399000579 . Full page could not be opened; the comparison above was reconstructed from the biextension axioms, not a claim to have audited that article's entire proof.
- Newer candidate: §§3.2.1–3, 3.3.1, 3.3.2, 4.1.1–2, 4.4.1, specifically pp.25–26 Def.3.6/Theorem3.7, p.33 Lemma3.11, p.36 (3.5)/Example3.14, pp.38–39 Lemma3.19, pp.118–120 Defs.4.1–4.4, p.128. These are proof claims under audit, not added to the dated baseline.

## 6. Exact reproducibility controls

Python 3, standard library only. Toy abstract group and rational-matrix arithmetic, no cryptographic target. Executed with result `[1620, 4160, 364, 120] total 6264`: relative quadratic form comparisons (r=2), finite abstract Fourier group-ring products over F_17 (m=2,4), formal inversions, noncollision tests in Z/D x Z/L. All assertions passed; arithmetic exact; no floating-point error or Lean run. The finite checks supplement, not replace, the proofs.

```python
from fractions import Fraction as F
from itertools import product
H=((2,1),(1,1)); Q=((1,-1),(0,1))
def dot(x,y): return sum(x[i]*H[i][j]*y[j] for i,j in product(range(2),repeat=2))
counts=[0]*4
for M in (2,4,8,16,32):
 for s in (F(1,9),F(2,7),F(5,13),F(9,4)):
  X=[tuple(F(round(M*s*a),1)/(M*s) for a in q) for q in Q]
  d=2/(M*s); bound=2*2*d+2*d*d # >= 2 sqrt(2)d + 2d^2
  G=[[dot(x,y) for y in X] for x in X]
  for j in product(range(-4,5),repeat=2):
   norm=sum(a*a for a in j)
   assert abs(sum(j[a]*G[a][b]*j[b] for a,b in product(range(2),repeat=2))-norm)<=bound*norm
   counts[0]+=1
for m in (2,4):
 p=17; root=pow(3,16//m,p); T=list(product(range(m),repeat=2)); N=len(T)
 assert pow(root,m,p)==1 and pow(root,m//2,p)!=1
 def chi(x,t): return pow(root,sum(a*b for a,b in zip(x,t))%m,p)
 def coeff(x,t): return pow(N,-1,p)*pow(chi(x,t),-1,p)%p
 for x,y in product(T,repeat=2):
  for t in T:
   z=sum(coeff(x,u)*coeff(y,tuple((a-b)%m for a,b in zip(t,u))) for u in T)%p
   assert z==(coeff(x,t) if x==y else 0)
   counts[1]+=1
 for t in T: assert sum(coeff(x,t) for x in T)%p==int(t==(0,0))
for k in range(1,7):
 for a in product(range(3),repeat=k-1):
  f=(1,)+a; g=[1]
  for i in range(1,k): g.append(-sum(f[j]*g[i-j] for j in range(1,i+1)))
  assert all(sum(f[j]*g[i-j] for j in range(i+1))==int(i==0) for i in range(k))
  counts[2]+=1
for D,L in product((2,4,8,16),(35,175)):
 for a in range(D):
  for eps in (-1,1):
   v=(a,eps%L)
   assert v not in ((0,0),(0,2%L),(0,-2%L))
   counts[3]+=1
print(counts, 'total',sum(counts))
```

## 7. Status and next obligation

Local rounding, label and algebraic projector identities and formal height rules reconstructed; no decisive global gap established. Scalar-frame, analytic costs, actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD remain independently unestablished. Next: §4.2.1–2 pp.120–123, radix first-digit kernel and local Frobenius/offset identities, then stable-cut horizontal length and strictification compatibility. Retain actual cut degrees and distinguish ramified enlargement estimates from conditional algebraic identities.
