# Audit 162 — weighted pool omissions, exact PP quotient loss and digit rank profile

Date: 2026-12-29 (Central). Continues audit 161. Uploaded BSD PDF SHA-256 recomputed 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Scope §5.1.1 pp.300–301, §5.1.2.2 pp.303–304, forward §5.1.2.3–4 pp.305–306 through (5.1). Audit 032 already reconstructed ordinary finite prime bridge mass and investigated unconditional precision; this increment adds weighted omission and weaker sufficient analytic exponent, exact final quotient defect and scale bookkeeping for PP systems, and a rank-profile derivation. Do not treat newer proof claims as historical established mathematics. No cryptographic target.

## 1. Prime pool: generalized omission budget and sufficient error exponent

Use notation of Lemma 5.3: I=(u,b), b=u exp(r), J=(Nu,Nu exp(R')), low thickness w, high thickness t>w, low length µ=wr, high length m=tR'. First-power crossings qI contained in J. Assume local single-prime proportional stable-cut lens length, surjection and kernel bounds as in audit 161. For each prime q, local place weights sum to one. Allow retention weights 0≤a_q≤1 with a_q=1 for fully retained rational primes and a_q=0 for omitted primes; intermediate weights can represent partial retention of places whose local length estimates are uniform. Let Omega=Σ_(q crossing)(1−a_q) log q; include excluded primes in this budget unless excluded separately. This budget suffices regardless of how omissions are selected; no independence assumption.

Suppose for some fixed exponent 0<β<1 and constant C that |theta(x)−x|≤C x^β on the relevant range x≥2, theta(x)=Σ_(q≤x) log q. On interior frequencies s of J at log distance >r from both ends, the possible crossings contributing are precisely s/b<q<s/u, up to boundary equalities. Thus
H(s)=Σ_(q: s∈qI) a_q log q
     =(s/u)(1−exp(−r))+O_C(N^β+log N+Omega).
The last contribution actually lies between −Omega and 0. The range q≈N is uniform since R'≤.54. Endpoints cost at most O(log N); fixed exceptional primes cost at most their fixed total log, eventually zero if N exceeds them. Since 0<r≤.54, |(1−exp(−r))/r−1|≤r/2. Uniform interior
|u H(s)/(sr)−1|≤r/2+C'(N^(β−1)+log N/N+Omega/N)/r.
At boundary strips H nonnegative and no greater than the unrestricted upper estimate. Let v_Q be the bounded positive radial length on J for Q in l copies, 0≤dv_Q≤lt dlog s. Then
Σ_q a_q w log q ∫_(qI) dv_Q/s = ∫_J w H(s) dv_Q/s.
This is finite additivity over endpoints / integration of bounded reciprocal-frequency weights, not an exchange of infinite internal sums with residues. Boundary strips have mass at most 2ltr. Local bridge ratio in audit 161 gives per-crossing kernel error and replacement of w+t/q by w, bounded by O(l(w/t+t/(Nw)+r)) times single-copy main term. Summing the ambient main terms before estimating yields
A_Q=(µ/u)[ℓ(Q)+O(lm ε*)],
ε*=r/R'+w/t+t/(Nw)+(N^(β−1)+log N/N+Omega/N)/r,
provided all rounding errors uniform relative-negligible and ε* small. Same formula for the whole copy gives B=(µ/u)m(1+O(ε*)). For |e|≤C l m ε*, |d|≤C m ε*, A_Q/B=(ℓ(Q)+e)/(m+d), ratio error ≤4Clε* if Cε*≤1/2. This is a quantified extension of audit 032, not a new proof of the original analytic premise. In particular it accommodates nonuniform weighted place omissions and does not charge the same prime once for every place. For ordinary low reduction, exact proportionality requires actual bar lengths, not the high-side prime asymptotic.

Weaker sufficient analytic exponent: actual scales §3.3.1 pp.35–37, §5.1.2.2 p.303 give N≳λ^(−8), r≈λ^.1, R'≈λ^.04, w≈λ², t≈2Akλ^.98, A=λ^(−o(1)), k≈λ^(−.005). Hence N^(β−1)/r=O(λ^[8(1−β)−.1]), which is g-negligible whenever β<79/80=.9875 (fixed strict gap), since g=exp(ell^1.14), λ=exp(−ell²). At β=79/80 the available bound is only O(1) in the worst-case parameter range; larger β is insufficient by this estimate. This is a sufficient condition, not necessary for every possible proof. The other geometry errors are bounded by positive powers of λ (conservative .06, 1.02, 6.97); if Omega≤O(N^(.5)log N) the relative contribution is ≤O(N^(-.4)/r), valid since log N≤N^.1 eventually. The actual allowed omissions g^C satisfy g^C≪sqrt N, and so do omitted ramified primes if their number is m-marker-moderate as claimed. More generally any Omega/(Nr) g-negligible works. The general number-field theta estimate is unnecessary for this local step; only rational theta on the stated intervals matters. Even ordinary RH is stronger than the sufficient fixed-power estimate. No unconditional proof of the latter is claimed; the unconditional short-interval estimate in audit 032 suffices for o(1) but not the residue precision. Do not invoke it as a substitute for ε* in Theorem 4.14(L).

Dependency refreshed: [36] pinned TeX lines 10226–10255, actual label B:dedekind / ares:3.7, title "Dedekind zeros and prime ideals" (BSD cites Lemma 3.20, numbering mismatch). Its proof directly invokes [ERH] Thm 1.1, a cited Lean proof, and Mellin analysis to derive O_F(x^(11/20) log² x) for prime powers, then O_F(x^.6) for primes. This is candidate dependence, not historical unconditional theorem. Harper 2014 §12 gives under RH psi=x+O(sqrt x log² x). Since for exponents j≥2 only p≤sqrt x occur, at most O(log x) exponents per integer, each log p≤log x, their total is O(sqrt x log² x); thus it independently supplies theta=x+O(x^.6) conditional on RH over Q. The ERH proof and formalization remain not independently verified; this run does not duplicate audits of their global arguments.

## 2. PP transfer: exact final-quotient meet correction (proved)

Work in finite-length modules, or any realized abelian category with additive nonnegative length. For U,V,K⊆E, q:E→E/K, define
D=ℓ(qU∩qV)−ℓ(q(U∩V)).
By modular length, additivity and q(U+V)=qU+qV,
D=ℓ((U+V)∩K)−ℓ((U∩K)+(V∩K)).
Indeed expanding the first expression using ℓ(qX)=ℓ(X)−ℓ(X∩K) cancels all terms in U,V; the remaining four terms combine by modularity on U∩K,V∩K. This proves 0≤D≤ℓ(K). More strongly the defect object is canonically isomorphic to ((U+V)∩K)/((U∩K)+(V∩K)): for a kernel element u+v send to q(u)=−q(v) modulo q(U∩V); independence of decomposition uses U∩V. Surjective because an element of qU∩qV lifts to u∈U,v∈V with q(u)=q(v), giving u−v∈K; kernel equals the stated denominator. Bound sharp: E=F2², U=span e1, V=span e2, K=span(e1+e2), D=1=ℓ(K), although original meet zero. Thus even exact prequotient transfer cannot silently remove the final bridge-kernel term. For s independent copies with quotient kernel K^s, the bound is sℓ(K), not ℓ(K) independent of tuple size. This explicitly proves the step in p.304 that was only a ledger hypothesis in audit 032.

For a PP system, use independent copies per occurrence of predicate, free outputs and witnesses, A0=direct sum of occurrence subobjects; B0=graph of copying map and elementary addition/zero/equality constraints; M=A0∩B0, solution πM for output projection π. Assume the candidate legal additive transfer T respects direct sums and graphs of the elementary equations, is monotone, and satisfies π(TM)⊆T(πM), T(M)⊆TA0∩TB0. Then C=π(TM) lies in both solutions X=T(πM),Y=π(TA0∩TB0). With Dp=ℓ(X)−ℓ(C), Dm=ℓ(TA0∩TB0)−ℓ(TM),
Δ(X,Y)≤Dp+Dm, since π(TA0∩TB0)/C is a quotient of (TA0∩TB0)/TM. (Δ=length sum minus meet.) After final quotient q, Dp cannot grow, since projection on nested pair induces a surjection of quotient objects. Meet error can increase only by D above ≤length of full tuple kernel; apply to TA0,TB0 before quotient and then project. Elementary graphs after q require compatibility of coordinatewise quotient with copying and elementary equations, as supplied by the local realization; arbitrary rational graph predicates would require their own specialization assumptions. Repeated occurrences count independently in s.

Let R_p=deg(πM)+deg(ker(π|M))−deg M and R_m=deg M+deg(A0+B0)−deg A0−deg B0. Under the separation/meet rebate axioms, weighted sum Dp≤R_p, weighted sum Dm≤R_m before final quotient. Both ≥0 and adding cancels deg M exactly:
R_p+R_m=deg(πM)+deg(ker)+deg(A0+B0)−deg A0−deg B0.
Hence if deg of each subobject bounded above by a nonnegative D_slot per copy, this sum bounded by total input predicate heights plus O(s D_slot), with graph degrees and free-copy terms included. Copy graph degree is sum of its independent variable degrees because elementary graph presentations are integral identifications; do not assume those degrees zero at arbitrary offset. Stable predicates yield stable solution via diagonal actions and equivariance; in strictification this requires all allowed radial/scalar maps restrict to the relevant spaces. Rebate application still requires actual subbundles, not degree equality merely in strictification. At most one first-power crossing at each q for a fixed low slot; for each high slot radial pieces satisfy the weighted rebate estimate before quotient. Repeated prime residues cannot be counted as independent full rebates. The claims transfer to separated lattices only by the new degree/index law preserving the old rebate [34] 13862–13920. This is not a proof of initial rebate existence.

## 3. Precise normalization of p.304

Let B_tot be retained weighted bridge length for one low slot crossing the anchor group. Anchor sum length M=Σ m_i≈2Akλ (common thickness t≈2Akλ^.98 times total log length λ^.02); each slot equal length as stipulated. Lemma 5.3 plus uniform small errors gives
B_tot=(µ/u)M(1+O(ε*)),
high normalized length = Σ ℓ(Q_i)/M + O(l ε*) (where l is tuple size), so equal-length slots yield the average of their individually normalized lengths. Uniform error bound uses sum of ambient lengths, not max error times an untracked count of crossings. Since u≤λ^8, µ≈λ^2.1, M≈2Akλ and A≥1, k≥1,
B_tot ≳ λ^(−4.9);
therefore B_tot exceeds every fixed power of g. High-side g-moderate total predicate heights and upper bounds Σ s D_slot give g-negligible normalized rebate. More explicitly at offset zero D_i=O(t log(2/R') m_i/u_i) with u_i≥R; summing bounds by O(t log(2/R')M/R). Full separation adds O(log rd(K) t M/R); all are g-moderate using the stated discriminant and scales. If signed heights sum is g-moderate, their positive parts obey Σ h_i^+≤Σ h_i+Σ D_i since h_i≥−D_i. This controls individual errors without assuming each raw height nonnegative. For the low side, degree bound O(w log(2/r)µ/u), additional separated O(log rd(K) wµ/u); multiplying by u/(µλ) gives O((w/λ)(log(2/r)+log rd(K))), g-moderate. By hypothesis same holds for total low predicate heights. Dividing by B_tot cancels µλ/u leaving factor 1/(2Ak), negligible at g since k≈λ^(−.005). The kernel error summed across crossings at most O(s ε* B_tot), negligible at g for g-moderate s. All estimates preserve the single-copy normalization for tuples. This independently checks the denominator algebra in (L)(3), conditional on legal local transfers and their signed degree bounds; heights for arbitrary competitors without such bounds do not satisfy these hypotheses. Equal length normalization requires positive ambient length; cannot normalize zero lens.

## 4. Forward local-to-global bridge mask and rank profile (p.305–306)

For old lattice L and quotient bridge q:L→C, impose projected mask N⊆C by L'=q^(-1)N. For any cut lattice U⊆L the quotient U/(U∩L') ≅ qU/(qU∩N). Its length is nonnegative. For U⊆V, induced inclusion of quotients has cokernel quotient of V/U, so loss difference is bounded by ℓ(V/U) (on a bar duration h*, ≤h* global length difference). Integrating with positive weights gives degree decrease as stated in Def.5.5 and decrease of lower slope bound at most Σ h* (one test per prime with sum-one place weights). For a section evaluation whose high composite lies in N, common-quotient identity implies low composite lies in N; thus local index penalty of its graph is exactly zero. In the residue case it is bounded by the corresponding weighted membership deficits with uniform moderate list/weights/depth; not automatic when discrepancy merely standard-infinitesimal. The candidate's signed prime twist estimate O((Sr+w)/u) per length is an additional imported width/metric rule, not implied by this quotient proof. Opposite signs require invertible scalar maps in the right windows.

Rank profile: fix disjoint stable masks with colength sum C and total slot length B, let T(a) be section solution with all masks. Assume actual critical evaluation surjectivity at a≥B with integral map, and nonpositive degrees of section subobjects. Then r(a)=length T(a)=a−C by exact length; height −deg T(a) ≤deg(sum mask quotients at offset a) by separation and integrality, since total section degree zero. Prefix inclusion and exact radix splitting give nondecreasing height: if shorter T(a0) identified with prefix intersection of T(a), use separation and nonpositive degree of projected section cut to infer deg T(a)≤deg T(a0). Requires section height bounds exact before strictification.

For digit width δ>0, write T_j⊆S^j. Assume prefix compatibility and each embedded block intersection equals its shifted copy of T_i, as asserted via scalar action preserving all masks with equality in length (Section 5.1.2.4). In the strictified length category first-digit projection image U_j has kernel shifted T_(j−1), length r_j−r_(j−1); prefix inclusion makes U_j nested. Hence x_j=(r_j−r_(j−1))/δ increases in [0,1]. For j≥i define G_i(j) as sum of fitting shifts of T_i. Start with unshifted T_i; when adding a shift beginning at digit h≥1, the previous sum has zero last digit of that block. Intersection with new shifted T_i is therefore contained in the shortened block of size i−1, which by block hypothesis equals shifted T_(i−1). Conversely shifted T_(i−1) of that start is a subobject of the preceding shift of T_i, using its tail inclusion. Thus intersection is exactly that shorter block and each new shift increases length r_i−r_(i−1), proving
ℓ G_i(j)=r_i+(j−i)(r_i−r_(i−1))=r(iδ)+(jδ−iδ)x_i.
Since G_i(j)⊆T_j, this gives the discrete supporting-line inequality for convex rank profile. Actual height of the sum ≤(j−i+1) height(T_i) from supermodularity and nonpositive degrees of section intersections and integral radix maps. The proof of length is conditional on shift-block compatibility, not an assertion that mere positive-prime scalar invariance identifies arbitrary windows. This establishes (5.1) algebraically; later quantitative regular-mesh and rank-comparison bounds remain open.

## 5. Sources and exact controls

- Prior audit 032 records the original finite prime mass proof, relative normalization, alternative Huxley range and weaker precision; audit 161 covers local specialization. Fresh [36] [pinned source lines 10226–10255](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L10226-L10255), blob 12fe1d7513ec9d97d2b1977f44b4a49fa674d521 as previously verified; [34] [pinned source](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex), blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52; fresh lines 13645–13690 bar rebate, 13769–13805 PP bounded defects, 13862–13920 preservation under modification; all post-cutoff candidate theory.
- Historical classical comparators: A. J. Harper, Cambridge Part III 2014 notes §12, https://warwick.ac.uk/fac/sci/maths/people/staff/harper/zetacoursenotes3.pdf (lines 7–23 conditional RH estimate, 840ff Huxley discussion); Stacks Project Lemma 10.52.3 https://stacks.math.columbia.edu/tag/00IV, short-exact-sequence length additivity (2018 comments); ordinary module proof used as comparator, not proof of internal normalized length. Historical baseline unchanged.

Exact Python 3 standard library test: 4096 quotient meet defects over all F2³ subspace triples, including 294 nonzero cases attaining sharp kernel bound; 12288 projection contraction cases, 32768 rational weighted omission budget cases, 756 rank-profile generation cases over F3 with masks on evaluations at 1 and −1. Result `[4096, 12288, 32768, 756] 49908 sharp positive-kernel cases 294`. All passed, zero numerical rounding error, no Lean run. These finite controls are supplemental (not categorical existence or verification of RH).

```python
from itertools import product
from fractions import Fraction as F

# F2^3: quotient meet correction and projected discrepancy.
def dim(S): return len(S).bit_length()-1
def plus(A,B): return frozenset(a^b for a in A for b in B)
subs={frozenset([0])}
for x in range(8):
 subs |= {plus(A,{0,x}) for A in subs}
counts=[0]*4
strict=0
for A,B,K in product(subs,repeat=3):
 def q(S): return plus(S,K) # full preimage of quotient
 actual=dim(q(A)&q(B))-dim(q(A&B))
 formula=dim(plus(A,B)&K)-dim(plus(A&K,B&K))
 assert 0<=actual==formula<=dim(K)
 strict+=actual==dim(K) and dim(K)>0
 counts[0]+=1
 for mask in (1,3,7):
  def p(S):return {x&mask for x in S}
  dist=lambda S,T:dim(S)+dim(T)-2*dim(S&T)
  assert dist(p(q(A)),p(q(B))) <= dist(q(A),q(B))
  counts[1]+=1
assert strict>0

# Weighted omission: rational weights stand for nonnegative log-prime masses.
for weights in product(range(1,5), repeat=3):
 for fractions in product((F(0),F(1,3),F(2,3),F(1)),repeat=3):
  budget=sum(w*f for w,f in zip(weights,fractions))
  for support in product((0,1),repeat=3):
   loss=sum(w*f*s for w,f,s in zip(weights,fractions,support))
   assert 0<=loss<=budget
   counts[2]+=1

# F3^2 coefficient words subject to two evaluation masks, at x=1,-1.
# Shift by x multiplies the evaluated vector by a unit, preserving every mask.
# Compute ranks by exact modular row reduction.
p=3
def rank(rows):
 a=[list(row) for row in rows]
 if not a:return 0
 k=0
 for j in range(len(a[0])):
  pivot=next((i for i in range(k,len(a)) if a[i][j]%p),None)
  if pivot is None:continue
  a[k],a[pivot]=a[pivot],a[k]
  v=pow(a[k][j]%p,-1,p);a[k]=[v*x%p for x in a[k]]
  for i in range(len(a)):
   if i!=k:
    v=a[i][j];a[i]=[(x-v*y)%p for x,y in zip(a[i],a[k])]
  k+=1
  if k==len(a): break
 return k
def basis_kernel(rows,n):
 a=[list(row) for row in rows];k=0;piv=[]
 for j in range(n):
  pivot=next((i for i in range(k,len(a)) if a[i][j]%3),None)
  if pivot is None:continue
  a[k],a[pivot]=a[pivot],a[k]
  v=pow(a[k][j]%3,-1,3);a[k]=[v*x%3 for x in a[k]]
  for i in range(len(a)):
   if i!=k:
    v=a[i][j];a[i]=[(x-v*y)%3 for x,y in zip(a[i],a[k])]
  piv.append(j);k+=1
 for j in range(n):
  if j not in piv:
   v=[0]*n;v[j]=1
   for i,h in enumerate(piv):v[h]=-a[i][j]%3
   yield v
# Each mask specified by its annihilator basis.
masks=[[],[(1,0)],[(0,1)],[(1,1)],[(1,2)],[(1,0),(0,1)]]
for C,D in product(masks,repeat=2):
 def equations(t):
  return [tuple(pow(x,j,3)*v%3 for j in range(t) for v in row)
          for x,mask in ((1,C),(2,D)) for row in mask]
 r=[0]+[2*t-rank(equations(t)) for t in range(1,7)]
 x=[r[t]-r[t-1] for t in range(1,7)]
 assert all(0<=v<=2 for v in x) and x==sorted(x)
 for t in range(1,7):
  B=list(basis_kernel(equations(t),2*t))
  for a in range(t,7):
   shifted=[[0]*(2*i)+b+[0]*(2*(a-i-t)) for i in range(a-t+1) for b in B]
   assert rank(shifted)==r[t]+(a-t)*x[t-1]<=r[a]
   counts[3]+=1
print(counts,sum(counts),'sharp positive-kernel cases',strict)
```

## Status and next obligation

New exact quotient-meet defect identity with sharpness, occurrence-aware transfer bound, quantitative weighted pool extension and weaker sufficient theta exponent, denominator audit and digit generation identity (5.1). All local-to-global implications remain conditional on the manuscript's diagram, degree, legal-family and analytic assumptions. Next: §5.1.2.4 pp.306–310 after (5.1), quantitative rank profile generation, regular digit widths, auxiliary band rank bounds and their uniform errors, then §5.1.2.5. Actual legal model, all-dimensional modular seed, spectral CAT(0), AR/AH/SA, ERH and BSD independently unestablished. No decisive global gap established in this run; no public changes or spending changes.
