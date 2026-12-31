# Audit 222 — common gain array and row lower bound
Date: 2026-12-31. Continuation of audit 221. Read charter, current research log and audit 221 first. Candidate source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, December 19, 2026, printed/PDF pp.498–501, §7.8.1–2, Def.7.53 and (7.20)–(7.25); pp.15–16 Defs.2.3,2.5–2.6; pp.21–22 Prop.3.1; pp.32–33 Lemma 3.11; pp.125–126 Thm.4.16; pp.356–358 Thm.6.8 and (6.2); pp.430–432 Prop.7.9(2), Thm.7.12; pp.433 Lemma 7.13 and pp.497–498 Prop.7.52. Uploaded PDF hash recomputed: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

## 1. Fixed exceptional set and quantifiers
Prop.3.1 seeks a single finite S and single family of velocity laws independent of lambda, L, and layout, with real G_ij chosen for each layout and both row (3.1) and column (3.2) estimates on *that same array*. Do not conflate independently optimized gains for rows and columns. Theorem 4.16 asserts a simultaneous stage and legal family of flags; Theorem 6.8 asserts simultaneous measurable laws. These remain candidate inputs of this section, not established by the arithmetic below.

The traditional local unramifiedness claim in Lemma 3.11 can be checked independently at a good prime p outside the divisors of h0 D* L'* (and fixed K0 ramification, bad primes, 2,3). The variable D* and L'* have prime support only 2,5,7. At good reduction the elliptic curve extends to an abelian scheme over the local integer ring. Multiplication by an integer invertible there is finite étale, so division fibers above sections are finite étale over the integer ring and all geometric points are defined in the maximal unramified extension. Likewise roots of an integral unit a of prime-to-p order m are unramified: over some finite extension of the residue field X^m-a splits into distinct nonzero roots; pass to the associated unramified extension and use Hensel lifting (derivative m X^(m-1) is a unit). Composita remain unramified. This addresses the fixed-prime-support part only; normalized frames, the bounded adjunction argument, root-discriminant and embedding-basis estimates, and simultaneous nonstandard stage remain separate prerequisites. The fixed set may contain arbitrarily many primes depending on E,K0,h0 but cannot grow with the level or P.

Elkies (1987; also the 1989 paper below) gives infinitely many good supersingular primes for each E/Q. For p>3, supersingular implies p divides a_p and Hasse bound |a_p|<=2 sqrt(p)<p, hence a_p=0. For each finite L one can therefore choose P outside S with log P>20L, by excluding finitely many further primes. This is not a quantitative density statement; no density estimate needed for the choice. The recurrence (2.1) at x-log P then gives U_P(x-2log P)=-U_P(x) almost surely at the fixed pair, as in Def.2.5. This does not construct the laws or prove the common stage. In particular, laws fixed independently of lambda are necessary for the later lambda limit in Prop.3.1's deduction.

## 2. Slot constants, dyadic choice, and literal radius
Let log-frequency x=log s, cell length δ in [1/20,1/10], z=(x-cut) mod δ. On a single slot x-z is constant. Def.2.6: f=2δ exp(-z)/(L(1-exp(-δ))), b=B exp(z/2), c=C exp(z/2), g=f b, with C∈[R,2R], R=L^(1/200), B=10^4 R. On the copy f,g divided by P, b,c unchanged, frequencies divided by P^2. Thus f*s, g*sqrt(s), b/sqrt(s) are constant within each slot, including the copy. Define
 w_i=2g(s)sqrt(s)/alpha, D_i=b(s)/(N sqrt(s)), Delta_i=epsilon/(N sqrt(S_i)), C0_i=c(S_i), alpha=L^(-1/10),
where S_i is geometric midpoint. In particular D_i=b(S_i)/(N sqrt(S_i)). All positive for each fixed layout. For positive w_i,N, set k=ceil(log2(w_i N^2)) and K_i=2^k/w_i: by 2^(k-1)<w_i N^2<=2^k, we get N^2<=K_i<2N^2; w_i K_i exactly dyadic. At a boundary the half-open interval contains the unique lower-end power. Scaling w_i by P^-2 changes K_i generally; do not assume equal K in matched slots.

Since ℓ_i<=.10, 1<=c(S_i)/C<=exp(.05). Thm.6.8(1) gives main-register displacement <=8 C0_i Delta_i, storage cumulative displacement <=8 C0_i N Delta_i by repeated literal inclusions. Relative to radii epsilon D_i and epsilon B/sqrt(S_i), respectively, these ratios are bounded by 16 exp(.05)R/B <1/4. Therefore half-radius test inclusions have slack; target literal proximity also holds whenever the ideal input is the stated center. The source cap slack (10M ->12M, ideal cap A=M before translation ->4M) follows assuming the chosen standard radii are small relative to M at the working precision. Relative displacement alone would not prove a cap if M were smaller than those radii. Theorem 7.12 supplies reference cap and RMS estimate, and Section 7.6 identifies the inserted ideals.

If an ordinary scalar or radial projector preserves both cuts of a pair, sums/intersections are invariant, and an invariant sector decomposition gives invariant induced subquotients. Hence finite join-of-intersections operations preserve invariance on ordinary models. Passing to deep targets in the candidate exact category needs the exactness/legality of strictification on diagrams at Ω′, Prop.7.7 and degree-preserving balanced lifts. These conditions are not supplied just by the algebraic observation.

## 3. Exact marker moments and anchor contribution (7.21)
Let grid points u_v=(2v+1-n)/n, 0<=v<n. Arithmetic progression gives sum u_v=0 and (1/n) sum u_v^2=(n^2-1)/(3n^2). With h_j=(j+2)/N,
 (1/n) sum (h_j+eta*u_v/N)^2 = h_j^2 + (eta/N)^2 (1-n^-2)/3.
We also verify error due to floor in (6.2). For phase a=j+2 (a=0 storage), let Q=Bs eta epsilon/(nN), k_v=2 floor(Q)(na/(2eta)+v+(1-n)/2). Then
 |k_v/(Bs epsilon) - (a+eta u_v)/N| <= n/(Bs epsilon)(|a|/eta+1) = e_n.
For epsilon>0 and all data fixed in standard part, Bs=n^(5+o(1)), so e_n ->0 uniformly over v. If ideal absolute scores <=H=(|a|+eta)/N, difference of mean squares is <=2H e_n+e_n^2. No exchange of this limit with eta->0 or epsilon->0 is licensed by this estimate alone. For storage, direct floor bound gives |k_v/Bs|<=eta epsilon/N, in particular <=4eta epsilon as needed by Lemma 7.13.

Prop.7.9(2) states relaxed height of marked Y(h,v,c I_r) is r_alg c v st avg(k/Bs)^2 under its anchor assumptions. Here both v=1, c-comparator=exp(2/lambda), c-center=1 (h in Prop.7.9 distinct from h_j). Therefore multiplying height difference by lambda/epsilon^2 gives
 2 r_alg A_lambda (h_j^2+eta^2/(3N^2)), A_lambda=lambda(exp(2/lambda)-1)/2,
which is (7.21), conditional on calibration. As lambda->infinity A_lambda->1 by exponential derivative. The marker is common to a column, and the grid u_v is shared as required; equality of its limiting law across crossings is still a Thm.6.8 construction, not implied by independent identical marginals.

## 4. Common gains and row estimate (7.23)
References R_ij fixed before tests, probabilities and sublists; outputs F_ij produced by one specified operation family on both actual and ideal inputs. The reference estimate is O(epsilon/beta) per register. Thm.6.8(1) aggregate RMS contraction gives output aggregate target gap at most C sqrt(N+1) epsilon/beta (for a uniform fixed-layout reference constant). Divide by Delta_i to get O(N sqrt(S_i) sqrt(N+1)/beta), tending to zero only after outer stabilizer limit for fixed layout. If only pointwise o(1) in input-dependent error terms held in Thm.6.8(2), moving inputs could evade it: e.g. f_n(x)=1 on x=n and zero elsewhere tends to zero for each fixed integer x but f_n(n)=1. The uniform-in-input slack explicitly stated by Thm.6.8(2) is essential. Keep the same tangent and sector filters across registers and slots (source §7.7).

Let H_i*=log(2N/(eta ℓ_i)), tau_i=||V_i-clip_{C0_i}V_i||2 for V_i=sqrt(S_i/s) U_p(log s). Using Thm.6.8(1) degree loss divided by slot mass ≤ constant C0_i N Delta_i * N^2 epsilon w_i H_i*/S_i. Divide by epsilon^2 and substitute Delta_i: bound C B N^2 H_i* w_i/S_i^(3/2). Thm.6.8(2) squared-distance increase divided by Delta_i^2 <= C_lambda N B(B+N tau_i+beta_in)+o(1), where beta_in is aggregate input gap/Delta_i. Multiplication by Delta_i^2/epsilon^2=1/(N^2 S_i) gives C_lambda (B/S_i)(B/N+tau_i+beta_in/N)+o(1), and beta_in->0 in full limit. These are exactly the two terms needed in (7.23):
 sum_{j=0}^N Ghat_ij >= -C_{E,lambda} (B/S_i)(N^2 H_i* w_i/sqrt(S_i)+B/N+tau_i)+o(1).
Use of paired-object degree requires all the lifted probe and locality assumptions in Thm.6.8(1). End comparator on storage includes terminal motion, so squared-distance bound must be for the actual comparator sequence of Thm.6.8, not all initial comparators. This is explicitly the input/output convention there.

Finiteness: total degree lower bound + finite upper subdegree bounds implies each output degree lower bound (subtract all other upper bounds), making each eligible for Thm.7.12. Use one-slot (7.17) on main output with activation 1; kappa_i mu_i tends to w_i ℓ_i/(2D_i)>0, so division gives finite upper gain bounds per fixed slot and round. No uniform lower bound on ℓ_i over all layouts needed at this stage. Storage Lemma 7.13 with ζ=eta and D=B/sqrt(S_i) gives an upper bound (as printed p.500):
 Ghat_i0 <= -r_alg exp(-r_alg/lambda) avg_i(1/s)
  + C_{E,lambda} [(B/S_i)(H_i* w_i/sqrt(S_i)+sqrt(eta))
      + B eta^2/(w_i ℓ_i sqrt(S_i))]+o(1).
Replacing log(2/ℓ_i) by H_i* only enlarges the error. Once each gain has a finite upper bound U_ij, sum lower bound yields Ghat_ij >= -C_i-sum_{k≠j}U_ik, up to limiting error. This proves boundedness conditional on degree/calibration/interpolation. With the specified common ultrafilters, bounded real quantities have finite ultralimits; it does not prove convergence along arbitrary ordinary sequences (e.g. alternating 0,1). The inner limits require the source's stipulated compactness and legal coarsening, not merely a bounded number at one index. A finite sum commutes with those limits on the same filters.

## 5. Weighting the row, and uniform error audit (7.24)–(7.25)
Subtract the storage upper bound from the total lower bound; since storage's leading term is negative, the main sum has positive leading term r_alg exp(-r_alg/lambda) avg_i(1/s). Multiply by positive q_i=ℓ_i(fs)_i, yielding r_alg exp(-r_alg/lambda) integral_i f dx, since fs constant and avg_i(1/s)=(1/ℓ_i) integral_i dx/s. Thus (7.24) with E_i>=0 equal to the sum of upper error envelopes. No assumption every individual main gain is positive.

Here are explicit uniform majorants. On both intervals f(S_i)<=2 exp(.1)/L by 1-exp(-δ)>=δ exp(-δ); the copy is no larger. b(S_i)≤B exp(.05), and w_i/sqrt(S_i)=2 f(S_i)b(S_i)/alpha<=4 exp(.15)B/(alpha L). There are at most 80L slots (two slots per cell, at most 20L cells on main, two intervals). Exact bound at tiny cuts:
 ℓ_i H_i* <= .10[log(2N)+L^(1/20)+log 2]+1/e,
using eta>=exp(-L^(1/20))/2, max_{x>0} x log(1/x)=1/e, and ℓ_i<=.10. Hence ℓ_i H_i*=O(L^(1/20)) uniformly since N<2 L^(3/200) and L sufficiently large. Note this bound is on the weighted logarithm, not H_i* alone, which is unbounded when cut length approaches zero.

Weighted degree and storage H errors sum to O(B^2 N^2 L^(1/20)/(alpha L)) by bounding each term using (fs)_i/S_i=f(S_i), w_i/sqrt(S_i), ℓ_i H_i*, and #slots<=80L. More explicitly without unspecified prefactors, sum ℓ_i f(S_i) B (N^2+1) H_i* w_i/sqrt(S_i) <= 80L*(2e^(.1)/L)*B*(N^2+1)*(4e^(.15) B/(alpha L))*max ℓ_i H_i*. Remaining weighted terms are bounded by (B^2/N+B(max tau_i+sqrt eta)) sum ℓ_i f(S_i); sum ℓ_i<=2L gives sum ℓ_i f(S_i)<=4e^.1. Finally weighted term with inverse ℓ cancels exactly:
 q_i B eta^2/(w_i ℓ_i sqrt(S_i)) = B eta^2 f(S_i)sqrt(S_i)/w_i = alpha B eta^2/(2b(S_i)) <= alpha eta^2/2.
Summing <=40 alpha L eta^2. This proves the algebraic (7.25) error envelope uniform even for arbitrarily small positive cut lengths, arbitrary frequency origin, and arbitrarily large P (given fixed upstream constants). Rounding and finite-layout internal o(1) have already been removed before this uniform estimate; no claim they hold uniformly in varying layout.

## 6. Gaussian clipping: explicit independent bound
For Z~N(0,2), density exp(-z^2/4)/(2 sqrt(pi)). At frequency s in slot, sqrt(S_i/s)<=exp(.025) since |log(s/S_i)|<=ℓ_i/2<=.05. Since C0_i>=R, clipping squared error <= exp(.05) Z^2 1_{|Z|>t}, t=R exp(-.025). This only needs the conditional marginal Gaussian law for a.e. s (Def.2.3), not joint Gaussianity, independence of different velocities, or clipping at different ends. Direct integration by parts yields for t>0
 E[Z^2 1_{|Z|>t}] = (2t/sqrt(pi)) exp(-t^2/4) + 2 erfc(t/2)
 <= (2t+4/t)/sqrt(pi) exp(-t^2/4).
For the inequality use integral_t^∞ exp(-z²/4) dz <= integral_t^∞ (z/t) exp(-z²/4) dz = (2/t)exp(-t²/4).
Alternative bound via positive exponential tilt: E Z² exp(Z²/8)=4sqrt(2) by integrating the normal density or differentiating its elementary Gaussian integral, so tau_i <= sqrt(4sqrt(2) exp(.05)) exp(-t²/16). This makes uniform superpolynomial decay explicit; for each A>0, L^A exp(-c L^(1/100)) bounded for L>=1 (set y=L^(1/100), maximize y^(100A)e^-cy). Hence max tau_i=O_A(L^-A). eta<=exp(-L^(1/20)), so same for sqrt eta and eta² even after multiplying by powers of L.

The first error exponent is 2/200+2(3/200)+1/20+1/10-1=-81/100 (N<2L^(3/200)); second 2/200-3/200=-1/200 (N>=L^(3/200)). Thus E_total=O_{E,lambda}(L^-1/200), conditional on source uniform constants. Integrating f over one cell after rotation z gives (2δ/[L(1-e^-δ)]) int_0^δ e^-z dz=2δ/L, independent of interior cut; sum main cells=2. Copy f mass=2/P. Summing the row estimates yields
 sum_j W_j >= 2 r_alg exp(-r_alg/lambda)(1+1/P) - O_{E,lambda}(L^-1/200)
 >= 2 r_alg exp(-r_alg/lambda)-O_{E,lambda}(L^-1/200)
since r_alg>0 by Prop.3.1. This is conditional reconstruction of (3.1), not proof of (3.2) or rank inequality. Note the unweighted individual local errors need not be uniformly small in all layouts, but the weighted sum is.

## 7. Dependencies checked and boundary
Historical sources:
- N. D. Elkies, *The existence of infinitely many supersingular primes for every elliptic curve over Q*, Invent. Math. 89 (1987), 561–567; author publication listing https://people.math.harvard.edu/~elkies/math_pubs.html. Also author's *Supersingular primes for elliptic curves over real number fields*, Compos. Math. 72 (1989), 165–172, introduction theorem https://www.numdam.org/item/CM_1989__72_2_165_0.pdf : every elliptic curve over a number field with a real embedding has a supersingular prime outside each specified finite S. Verified statement directly; Q is included. Only existence used.
- MIT 18.785 fall 2017, Lecture 9, Lemma 9.15 (Hensel simple-root lift) https://math.mit.edu/classes/18.785/2017fa/LectureNotes9.pdf#page=5 ; lecture 10 on unramified extensions https://math.mit.edu/classes/18.785/2017fa/LectureNotes10.pdf#page=7 . Checked as support for unit root argument, not for global frames.
- Stacks Project Lemmas 39.9.8–9, esp. tag 0BFH https://stacks.math.columbia.edu/tag/0BFH (abelian variety over a field, multiplication invertible in the field is étale; derivative is multiplication). For the local abelian scheme apply fiberwise finite locally free multiplication and differential at the identity; do not pretend the field statement alone proves extension across bad reduction. Good reduction is required. Historical standard facts separate from candidate claims.
Candidate [34] legal degree/strictification framework and [36] ERH not independently verified; preceding audit 221 records attempted inaccessible pinned PDF of [34]. No need to assume these as historical knowledge. Pre-Dec19 baseline unchanged.

## 8. Reproduction
Python 3 standard library. Exact rational tests for discrete jitter moment and floor rounding, dyadic interval uniqueness, synthetic weighted row envelopes and exponent arithmetic. No field/security targets. Budget test uses rational stand-ins satisfying the indicated synthetic bounds (not the actual profiles or proof of flags). Proof of exponential tail is analytic above, not a numerical approximation.

```python
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import isqrt

# Exact centered midpoint moment and marker rounding, with arbitrary finite n.
ncase=0
for n,N,eta,phase in product(range(1,33),(1,2,4,8),(Q(1,16),Q(1,32),Q(1,64)),(0,3,5,9)):
    us=[Q(2*i+1-n,n) for i in range(n)]
    assert sum(us)==0
    assert sum(u*u for u in us)/n==Q(n*n-1,3*n*n)
    h=Q(phase,N); eps=Q(1,7); Bs=n**5+17
    a=Bs*eta*eps/(n*N); floor=a.numerator//a.denominator
    ideal=[h+eta*u/N for u in us]
    actual=[2*floor*(Q(n*phase,2*eta)+i+Q(1-n,2))/(Bs*eps) for i in range(n)]
    err=Q(n,1)/(Bs*eps)*(phase/eta+1)
    assert all(abs(x-y)<=err for x,y in zip(ideal,actual))
    assert sum(x*x for x in ideal)/n==h*h+(eta/N)**2*Q(n*n-1,3*n*n)
    ncase+=1
print('midpoint/marker cases:',ncase)

# Unique dyadic in a half-open doubling interval, rational weights.
ncase=0
def dyadic_atleast(a):
    b=Q(1)
    while b<a: b*=2
    while b/2>=a: b/=2
    return b
for u,v,N in product(range(1,33),range(1,33),(1,2,4,8,16,32)):
    w=Q(u,v); k=dyadic_atleast(w*N*N)/w
    assert N*N<=k<2*N*N
    power=w*k
    assert power.numerator.bit_count()==power.denominator.bit_count()==1
    ncase+=1
print('dyadic slot cases:',ncase)

# Row budget bookkeeping on rational synthetic slots.
# F_i=(f*s)_i/S_i, w_i/sqrt(S_i)=2 F_i b_i/alpha.
# Use exact rational stand-ins for H_i, sqrt(eta), tau_i, widths satisfying
# uniform inequalities; test weighted estimates, not existence of the flags.
rng=Random(222)
ncase=0
for _ in range(1000):
    L=rng.randrange(2,15); B=Q(rng.randrange(1,8)); N=rng.randrange(1,9)
    alpha=Q(1,rng.randrange(1,8)); eta=Q(1,rng.randrange(2,10)**2)
    sqrt_eta=Q(1,isqrt(eta.denominator))  # perfect square, exact integer
    assert sqrt_eta**2==eta
    Hmax=Q(rng.randrange(1,15)); slots=4*L
    e1=e2=e3=e4=Q(0); tau_max=Q(0)
    for i in range(slots):
        ell=Q(1,4); f=Q(rng.randrange(1,11),10*L)
        b=B*Q(rng.randrange(10,21),10); F=f
        w_over_sqrtS=2*f*b/alpha
        H=Hmax*Q(rng.randrange(1,11),10)/ell
        tau=Q(rng.randrange(0,10),10); tau_max=max(tau_max,tau)
        e1+=ell*F*B*(N*N+1)*H*w_over_sqrtS
        e2+=ell*F*B*B/N
        e3+=ell*F*B*(tau+sqrt_eta)
        e4+=alpha*B*eta**2/(2*b)
    assert e1<=16*B**2*N*N*Hmax/(alpha*L)
    assert e2<=B*B/N
    assert e3<=B*(tau_max+sqrt_eta)
    assert e4<=2*alpha*L*eta**2
    ncase+=1
print('weighted row budgets:',ncase)

# Exponents with rational arithmetic.
r=Q(1,200); n=Q(3,200); a=Q(-1,10); h=Q(1,20)
assert 2*r+2*n+h-a-1==Q(-81,100)
assert 2*r-n==Q(-1,200)
print('exponent identities: 2')
```

Observed output:
```
midpoint/marker cases: 1536
dyadic slot cases: 6144
weighted row budgets: 1000
exponent identities: 2
```
Total 8,682 cases, all assertions passed. Exact integer/rational arithmetic, no floating error or Lean formalization.

## 9. Next obligation
Proceed §7.8.3 pp.501 onward: cancellation at supersingular P, ordinary/horizontal moments (7.26)–(7.27), weights, bin shifts/interpolants and Prop.7.51. Then same gain array column estimate (3.2). No decisive contradiction in this bounded portion. All-dimensional modular seed, AR/AH/SA, ERH, generalized category realization, common laws/flags/calibration and BSD remain independently unestablished. No other repository changes or public release.
