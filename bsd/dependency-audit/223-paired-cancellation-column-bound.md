# Audit 223 — paired supersingular cancellation and column upper bound
Date: 2026-12-31. Continuation of audit 222 after reading charter, log and latest audit. Candidate source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, December 19, 2026, printed/PDF pp.501–505 (§7.8.3–5, equations (7.26)–(7.30), Definition 7.54). Also pp.15–16 (2.1)–(2.5), pp.21–22 Prop.3.1, pp.356–358 Def.6.7 and Thm.6.8(3), pp.490–491 Prop.7.51, pp.496–498 Prop.7.52. Uploaded PDF SHA-256 recomputed: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. This increment closes the elementary algebraic/analytic chain at end of Part I conditionally, not the full proof.

## 1. Label rescaling and first stability hypothesis (7.26)–(7.27)
Use audit 222's slot constants. Write S_i for geometric midpoint, c(s)=C0_i sqrt(s/S_i), b(s)=b(S_i)sqrt(s/S_i), g=f b, D_i=b(S_i)/(N sqrt(S_i)). Define signal Y_p(s)=f(s)(clip_{c(s)}U_p(s)+eta u clip_{c(s)/eta}U_p(s)), with U_p(s) shorthand for U_p(log s); u uniform [-1,1] independent of velocities. Theorem 6.8(3) asserts output relative label
 a_i=(-clip_{C0_i}V_i - eta u clip_{C0_i/eta}V_i + 2 C0_i j(ξ_i-1/2)/K_i)/(N sqrt(S_i)),
 V_i=sqrt(S_i/s)U_p(s).
For q>0, clip_c(qv)=q clip_{c/q}(v), directly from the definition. Since b(s) also scales, dividing by D_i gives exactly
 a_i/D_i= -Y_p(s)/g(s)+ l_i(ξ_i-1/2), l_i=2C0_i j/(K_i b(S_i)).
(The coefficient l_i here is not slot log length ℓ_i.) Conditional on frequency, symmetric Gaussian marginal gives zero mean for odd clipping, the independent centered u removes the jitter mean, and ξ_i has centered uniform layer; hence E(a_i|s)=0. No assumption of joint Gaussian velocities at two distinct frequencies needed. Literal bound |a_i|<=D_i follows from |clip_C V|<=C, eta |u clip_{C/eta}V|<=C, layer magnitude<=C j/K_i<=C, and 3C0_i<=b(S_i).

Ordinary law is log-uniform on each slot and on subintervals by Thm.6.8(3). For horizontal law use Prop.7.7(2) nested increments: a joint-label cell is the length of the increment from the join of stricter intersections to the intersection of the two weak upper cuts, as in the modular length identity. On a radial piece of log mesh at most m, reciprocal s ranges by a factor at most exp(m). A finite positive test of label cells has horizontal unnormalized integral between the ordinary weighted integral times exp(±m), by the cell bounds. The same holds for total mass, so the normalized comparison has relative factors exp(±2m). For a bounded signed test φ, absolute normalized error <=(exp(2m)-1)||φ||∞, by positive/negative parts. As m->0 the horizontal law is precisely ordinary law tilted by 1/s and renormalized, conditional on the claimed legal radial and joint cell operations. Conditional mean zero survives this tilt. More generally on a whole slot the normalized reciprocal weight lies between exp(-ℓ_i) and exp(ℓ_i), so horizontal RMS at most exp(ℓ_i/2) ordinary RMS. Together with audit 222 target closeness o(epsilon) and the literal bound, this supplies mean score agreement for actual tests in full limit and moment agreement of the target displacements. This transfer uses the correct ordinary/horizontal laws, not a claim that all measures are identical.

## 2. Matched P-bin cancellation and CAT(0) defect (7.28)
At P trace zero, recurrence (2.1) gives U_P(s/P^2)=-U_P(s) a.s. for almost every s. In the copied slot w_-=w_+/P^2, frequencies and S divided by P^2, D_-=P D_+, f,g divided by P, b,c unchanged. Horizontal mass ν=epsilon w integral d log(s)/s exactly equal on both sides. Positive main band of log-length L<log P injects modulo P^Z away from zero-measure endpoints; hence its disjoint slots can use the same digit shell without overlaps. Common activation hα with h=(j+2)/N satisfies h<=3 and hα<=1/2 for sufficiently large L.

On common rectangles of Defs.6.7,7.50, assume Thm.6.8(3) supplies the claimed two-flag laws jointly with the common layer ξ (limit of bin midpoint), and Prop.6.17 supplies common baseline Y0. Audit 220 gave the relative rectangle mass convergence conditional on the length formula. Subtract from each target the scalar bin shift D_i l_i (midpoint-1/2) in label units. Shifts bounded at fixed layout, averaged mean tends to zero (limiting uniform layer; could use exact symmetry on equal-length bins). Different K_i need not coincide and each shift removes its own layer term. Post-shift labels r_i satisfy r_i/D_i=-Y_p(s)/g(s)+o_{L2}(1). On the two sides leading terms are negatives: common u, equal radii, opposite U, odd clips, and factor 1/P cancels in Y/g. Thus with u_i=1/D_i, W=u_++u_-, weights ω_i=u_i/W, weighted label sum ω_+ r_+ + ω_- r_- tends to zero in L2. Explicitly if residual normalized errors are e_i=r_i/D_i+Y_i/g_i, its L2 norm <=(||e_+||2+||e_-||2)/W. Without a common u or bin layer the cancellation would not follow from individual marginals: for example equal independent centered layer errors ±a with positive variance have weighted sum of positive variance. This is a counterexample to a weakened inference, not to the stated Thm.6.8.

In a CAT(0) bin let A be the weighted geodesic interpolant of the shifted targets A+,A-, and define M=ω+ d(A+,Y0)^2+ω- d(A-,Y0)^2-ω+ω- d(A+,A-)^2. The squared geodesic inequality gives 0<=d(A,Y0)^2<=M, and slack M-d(A,Y0)^2>=0. By the three two-flag second moments with midpoint shifts, E_bin M tends to E(ω+ r_+ + ω- r_-)²=0 (expand elementary two-variable square). No actual common apartment or triple flag joint law is required, only the three stipulated compatible pair laws. Therefore aggregate RMS distance and aggregate CAT(0) equality defect both vanish. If the three second moments have absolute errors ε+,ε-,ε_cross, then E_bin M <= (||e_+||2+||e_-||2)^2/W² + ω+ ε+ + ω- ε- + ω+ω- ε_cross. This yields a finite-error bound for both quantities. Separate marginal second moments alone cannot control the cross term; take r+=r- equally ±1 versus r+=-r-, with equal one-variable laws and different weighted sums.

The moment agreement in Prop.7.51(1) is for *unshifted* labels and is provided by matching the bin length law with horizontal moments in section 1; the shifted equality is condition (2). With zero tolerance, audit 220's conditional Prop.7.51 then supplies global near-optimality. The source takes rectangle refinement after inner limit with stabilizer fixed, not after sending stabilizer to infinity. Because global objective independent of rectangles, a vanishing upper bound on auxiliary deficit gives the required bound at fixed stabilizer (provided error term is valid for each fixed competitor in the allowed family), then outer limit. This does not follow solely from ordinary distributional convergence: the legal common-bin construction, baseline identification, shifts and degree assumptions remain prerequisites. Thus (7.19) on the same gains is conditional.

## 3. Exact directed area (Def.7.54 and (7.29))
For a crossing at another prime p outside S∪{P}, put m_i=D_i-a_i∈[0,2D_i]. Offset partner v uniform on [0,2D_j] in epsilon units after translating by -D_j. Baseline minus partner and shifted output minus partner yield hinges (m_j-v)_+ and (m_j-v-m_i)_+. Their difference is nonnegative, vanishes for v>=m_j and equals min(m_i,m_j-v) below. Thus average difference equals M(m_i,m_j)/(2D_j), where for a,b>=0,
 M(a,b)=integral_0^b min(a,z) dz=(b²-(b-a)_+²)/2,
 M(a,b)+M(b,a)=ab, 0<=M(a,b)<=min(ab,b²/2).
These are exact; the upper bound m_j<=2D_j is needed for the offset integral to cover its full support (if m_j larger, the identity can fail). Since both hinges are two-flag observables, moment convergence and uniform integrability (bounded relative labels or L2 convergence) suffice, with no triple flag law.

At an ordinary crossing (not matched bins), Theorem 6.8(3) instead gives independent centered layers ξ_i,ξ_j independent of velocities and *common* u. Denote a_i/D_i=-Y_i/g_i+L_i with E L_i=0; E Y_i=0. Expanding (1-a_i/D_i)(1-a_j/D_j) under frequency conditioning, all layer terms cancel including E L_iL_j, yielding exactly
 g_i g_j E[m_i m_j/(D_iD_j)]=g_i g_j+E(Y_iY_j).
This is (7.29). Shared u gives extra covariance eta²/3 times product of larger-radius clipped velocities, whereas independent u would erase it. If layers were shared, E L_iL_j=l_i l_j/12 nonzero. Ordinary versus matched law distinction is essential.

For i->j with both active and no conflicts, coefficient from (7.16): eps^-2 κ_i times m_cross=eps² w_iw_j(log p)/s_high * dx, times eps in score scaling, times hα for activation of j, times M/(2D_j). Since κ_i=hα/(2eps D_i), get density
 (hα)^2 w_iw_j(log p) E M(m_i,m_j)/(4D_iD_j s_high)
 =h² g_i g_j (log p)/p^(k/2) * E M/(D_iD_j),
using w_i=2g_i sqrt(s_i)/α and s_high/s_low=p^k. Reversing direction denominator unchanged, areas add to m_i m_j, so the pair contributes exactly h² (log p)p^-k/2 [g_i g_j+E(Y_iY_j)] for each positive lag, counted once. This derivation assumes independent activations and unchanged selection as in Prop.7.52.

## 4. Uniform loss for one-partner restriction (p.504)
Provide an elementary bound independent of RH. Let θ(x)=sum_{p<=x} log p. For integer m>=1 primes in (m,2m] divide binomial(2m,m) and their product divides it; θ(2m)-θ(m)<=2m log2. Sum over dyadic m to obtain θ(x)<=4 log2*x for x>=2. More generally take θ(x)<=C x. Stieltjes summation by parts gives, for 2<=A<=B,
 sum_{A<=p<=B} (log p)/p <= C(1+log(B/A))
by θ(B)/B-θ(A^-)/A+int_A^B θ(t)/t² dt. Also sum_{p<=B}(log p)/sqrt(p) <=2C sqrt(B), integrating derivative -(1/2)t^-3/2. No distribution result for short intervals needed.

Set a=hα. On main interval g/B<=C_g/L by Def.2.6, on copy <=C_g/(PL). For a given lag and ordered choice of endpoint intervals, intersection length<=L, so integral (g_i/B)(g_j/B)<=C_g²/(L P^r), r=#copy endpoints. Each directed area normalized by D_iD_j is <=4; factor h² B² extracted. Because all full-area contributions nonnegative, losses may be bounded by discarded directed areas as follows.
- All k>=3: sum (log p)p^-k/2 <=sum_{n>=2} (log n)n^-3/2/(1-1/sqrt(2))<∞. Thus loss O(1/L) after summing four possible interval pairs.
- Both endpoints on copy, k=1,2: lag<=L, so p<=exp(L/k); weight sum O(exp(L/2)+1+L). Loss O((exp(L/2)+1+L)/(LP²)).
- k=2 crossing between copy and main: 2 log p∈[2 log P-L,2 log P+L], so p∈[P exp(-L/2),P exp(L/2)]. The interval bound gives sum (log p)/p<=C(1+L), loss O(1/P). Since log P>20L, both this and preceding loss are O(1/L) for L large.
- k=1 crossing between intervals: log p>=2 log P-L>L, so no within-interval first or second partner; at this prime one retained partner per source, and both directions can be retained when active. We need not estimate this potentially very large prime sum separately.
- Remaining crossings entirely on main, k=1,2. Candidate neighbors s p^{±1},s p^{±2} in distinct slots because log slot length<=.10<log 2. Choose priority s/p, others fixed in advance, select first active partner on each open subdivision. Given pair active, at most 3 other partners; union bound <=3a conflict (exact if m higher-priority partners independent: 1-(1-a)^m<=ma). Higher-frequency source in a first-power pair always selects its active lower partner, so only direction low->high can be lost. In this direction M(m_low,m_high)/(D_low D_high)<=2D_high/D_low <=2 exp(.05)/sqrt(p), since b values in [B,B exp(.05)]. For k=2 any lost direction has normalized area<=4. Thus lost direction times prime weight bounded by constant (log p)/p at either power. Sum p<=e^L by preceding interval bound, multiply profile integral O(1/L) and conflict probability ≤3a, gives O(a)=O(α). Without priority the larger low target could occur as second argument, losing the extra p^-1/2 and leaving a growing exp(L/2) error. This makes asymmetry crucial, not arbitrary.
These choices meet theorem restriction because each prime and source frequency is treated separately, depends only on other activations, and finite interval endpoint subdivision makes the choice constant on pieces. Bound assumes each endpoint pair counted once; no duplication at endpoints. Thus total nonnegative loss Δ_cross ∈[0,C h² B²(1/L+α)] as claimed. If same slot could host distinct candidate neighbors the independence count would need revision; the length condition prevents this.

## 5. Column estimate and conditional end of Part I
From μ_i=eps w_iℓ_i, ν_i=eps w_i integral_i dx/s, H=(1/2eps)∑ hα ν_i=h integral g e^-x/2 dx, V=h integral g e^x/2 dx. Also κ_i μ_i=hα w_iℓ_i/(2D_i)=hNℓ_i(fs)_i. Thus limit L=hN W_j on the *same* actual-output gains as row bound (audit 222). In (7.19), HV-X(I)=-h² X + Δ_cross=2h² Q+Δ_cross. Anchor term (7.21) is 2r_alg A_lambda (h²+eta²/(3N²)). Remaining term
 J0=∑ (hα w_i/eps)ν_i log(2/ℓ_i)
   = hα∑ w_i² integral_i dx/s log(2/ℓ_i)
   = (4h/α)∑ integral_i g(s)² dx log(2/ℓ_i)
 <= C h B²/(α L),
using g/B<=C_g/L, #slots<=80L, ℓ log(2/ℓ) bounded at small ℓ. Since h>=3/N>=1.5 L^-3/200, J0/h²=O(L^(2/200+3/200+1/10-1))=O(L^-7/8). Anchor jitter/h²=O(eta²) since Nh>=3. Crossing loss/h²<=C B²(1/L+α)=O(L^-9/100) (the B²/L term exponent -99/100). All stronger than L^-2/25; source loosens to common error scale. Thus conditional (7.30):
 0 <=2h²(r_alg A_lambda+Q) - hN W_j + O_{E,lambda}(h² L^-2/25).
Divide by h>0 to recover (3.2) uniformly as fixed-layout limiting estimates. Do not divide by h without controlling J0 at small h.

Combining with (3.1): 2∑_{j=1}^N h_j=N+5 exactly, so
 2r_alg exp(-r_alg/lambda)-O(L^-1/200)
 <=∑ W_j <=(N+5)/N [r_alg A_lambda+Q+O(L^-2/25)].
Rearrange Q>=2N/(N+5) r_alg exp(-r_alg/lambda)-r_alg A_lambda-O(L^-1/200), i.e. (3.3). Infimum over layout, lower limit L→∞ then lambda→∞ gives liminf inf Q>=r_alg if common velocity laws indeed independent of lambda and layout. A_lambda→1. With candidate Section 2.5's mean score tending to analytic rank for those same laws, infimum <=mean gives r_alg<=r_an. The mean convergence invokes external ERH and arithmetic hypotheses; not independently proved here. In particular, this run does NOT establish Part I unconditionally. Part II (reverse inequality) is separate.

## 6. Source dependency check and historical boundary
- Historical CAT(0) squared geodesic inequality: K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature*, Contemporary Math.338 (2003), 357–390, Eq.(2.1), author copy https://www.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Karl-Theodor_Sturm/papers/paper41.pdf ; same use as audit 220. Metric interpolation lemma above directly follows from this inequality.
- Historical Chebyshev and Abel summation: Z. Rudnick, 2022 course Lecture 1 https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/elementary_primes_in_AP.pdf ; standard θ function and Chebyshev bounds. Independently derived explicit dyadic estimate and partial sums above. No RH needed for this portion.
- Public author BSD README (December 19) https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md checked, describes both inequalities using symmetric-powers and Sha papers; rank equality claim does not imply general leading coefficient formula. No erratum in this README as read today.
- Missing [34] alternative route: author README https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md lists December 25 correction to Prop.18.3 (station list moderate at S; generator logarithm bounded at Mid, High operation input size). This is a newer candidate correction, not historical result. Followed LaTeX source link https://github.com/openai/math/blob/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex ; 2.34 MB file not rendered by GitHub. This additional source access attempt does not provide verification of [34] exactness or legal degree rules (audit 221 raw PDF attempt also inaccessible). No other repository changes.
Historical baseline through December 18 retained separately; all [34],[36] and BSD manuscript results conditional.

## 7. Exact finite reproduction
Python 3 standard library. Synthetic rational label models (not actual arithmetic flags, primes are only formal scale factors), exact hinge integrals by independent trapezoid partition, cancellation with different layer coefficients, covariance for symmetric discrete velocity pair with shared jitter and independent centered layer grid, all finite activation patterns for given priority, exponent and round sums. No floating arithmetic or cryptographic targets.

```python
from fractions import Fraction as Q
from itertools import product

def clip(x,c): return max(-c,min(c,x))
def sig(v,c,eta,u): return clip(v,c)+eta*u*clip(v,c/eta)
def area(a,b): return (b*b-max(b-a,0)**2)/2
def integral_hinge(a,b,D):
    # Integrate (b-v)_+-(b-v-a)_+ on [0,2D] by exact trapezoids.
    knots=sorted({Q(0),2*D,max(0,min(2*D,b)),max(0,min(2*D,b-a))})
    fn=lambda v:max(b-v,0)-max(b-v-a,0)
    return sum((y-x)*(fn(x)+fn(y))/2 for x,y in zip(knots,knots[1:]))/(2*D)

n=0
for D,E,i,j in product(map(Q,range(1,5)),map(Q,range(1,5)),range(9),range(9)):
    a=D*i/4; b=E*j/4
    assert integral_hinge(a,b,E)==area(a,b)/(2*E)
    assert area(a,b)+area(b,a)==a*b
    assert 0<=area(a,b)/(D*E)<=4
    assert area(a,b)<=b*b/2
    n+=1
print('offset area cases:',n)

n=0
for P,D,K,J,N,v,u,xi in product((2,3,5),map(Q,(1,3)),(16,24),(16,31),(4,),map(Q,(-5,-1,0,1,5)),(Q(-1),Q(1,3),Q(1)),(Q(1,8),Q(3,8),Q(5,8),Q(7,8))):
    # Opposite velocities; distinct layer coefficients; shared jitter and bin.
    eta=Q(1,16); c=Q(2); b=Q(100)
    y=sig(v,c,eta,u)/b
    L1=2*c*N*(xi-Q(1,2))/(K*b)
    L2=2*c*N*(xi-Q(1,2))/(J*b)
    a=D*(-y+L1); a2=P*D*(y+L2)
    r=a-D*L1; r2=a2-P*D*L2
    U=1/D+1/(P*D); w=(1/D)/U
    assert w*r+(1-w)*r2==0
    assert w*r*r+(1-w)*r2*r2-w*(1-w)*(r-r2)**2==0
    n+=1
print('matched shifted-label cases:',n)

n=0
for v,v2,j,k in product(map(Q,range(-3,4)),map(Q,range(-3,4)),(Q(1,40),Q(1,60)),(Q(1,30),Q(1,70))):
    # Symmetrize the velocity pair (v,v2),(-v,-v2); common u,
    # independent centered midpoint layers on ordinary crossings.
    pts=list(product((-1,1),(Q(-1,2),Q(1,2)),(Q(-1,4),Q(1,4)),(Q(-1,4),Q(1,4))))
    lhs=rhs=Q(0)
    for sign,u,x,y in pts:
        a=sig(sign*v,Q(2),Q(1,8),u)/100
        b=sig(sign*v2,Q(2),Q(1,8),u)/100
        lhs+=(1+a-j*x)*(1+b-k*y)
        rhs+=1+a*b
    assert lhs==rhs
    n+=1
print('ordinary crossing covariance cases:',n)

n=0
for p,degree in product((Q(1,8),Q(1,4),Q(1,2)),range(1,5)):
    # Conditional on a given partner active, enumerate other neighbor activations.
    for priority in range(degree):
        conflict=Q(0)
        for others in product((0,1),repeat=degree-1):
            mass=p**sum(others)*(1-p)**(len(others)-sum(others))
            if any(others[:priority]): conflict+=mass
        assert conflict==1-(1-p)**priority
        assert conflict<=3*p
        if priority==0: assert conflict==0
        n+=1
print('conditional priority cases:',n)
# Column algebra exact powers.
assert Q(2,200)+Q(3,200)+Q(1,10)-1==Q(-7,8)
assert Q(2,200)-Q(1,10)==Q(-9,100)
for N in range(1,129):
    hs=[Q(j+2,N) for j in range(1,N+1)]
    assert 2*sum(hs)==N+5
print('column algebra cases:',130)
```

Observed output:
```
offset area cases: 1296
matched shifted-label cases: 1440
ordinary crossing covariance cases: 196
conditional priority cases: 30
column algebra cases: 130
```
Total 3,092 cases, all assertions passed. Not a formal proof of candidate joint laws.

## 8. Next proof obligation
Proceed Part II Chapter 8, pp.506 onward: order of vanishing as count of sections, mixed quaternionic profile mass/covariance, determinant and rank/degree kernel formula; trace [36] Theorems 9.1 and 11.4, distinguish Haar covariance on unit quaternions vs circle normalizer and derive conditional profile bound. Part I's final row/column arithmetic now conditionally reconstructed, but legal realizations/common laws/flag calibration/generalized subdegree, all-dimensional modular seed, AR/AH/SA, ERH and the rank inequalities remain unestablished independently. No decisive contradiction found here.
