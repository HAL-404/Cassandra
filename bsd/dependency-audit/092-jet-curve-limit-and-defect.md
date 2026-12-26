# 092 — Jet-curve limit, degree closure, uniqueness and quantitative residue defect

Date 2026-12-26 (America/Chicago). Continued from 091. No historical baseline modification or BSD proof claim.

## Sources and provenance

Read charter (69cd9bb0086b34a0db82e7916852ed943cd0dada), research-log/2026-12-26.md (7f3461bf6d037ade0d47cf8f359a374f94e367dd), audit 091 (888bb08e000febeb78aa15481cc478f5ecca6412). Uploaded BSD manuscript SHA-256 rechecked: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Printed p.50 (end of §3.3 before §3.4) describes the longest feasible prefix in a nonprincipal ultrapower and invokes Łoś; later tangent-limit Def.6.6 uses an ultrafilter along dyadic epsilon. The ordinary metric ultralimit lemma below is not a proof of the manuscript's internal arithmetic saturation or its legal-family restrictions.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/FullNorm/Curve.lean da9ae43777f51b4f0945684554a7b0202fff8afe, 37–47, 73–193, 197–224.
- src/New/Lift/FullNorm/Rules.lean 47ec1f047f973731b082c1d0a9e4c2b660d65199, 71–89, 165–200 (norm, chart, local condition and HN contact).
- src/New/ModP/ParabolicBundle/ParabolicDegree.lean 662b098b4bc9b655c7d454a5fbf9a1581fbb2269, 76–88; Degree.lean 8a067b53c40d1eb7d34d0929033bc8434ad2827b, 48–73, 81–129.
- Found underlying closure theorem src/Lib/CatZero/Ultralimit.lean d82657346c2de8b3bf7d3b270111a46e29b65272, 298–328.
- src/New/ModP/ParabolicBundle/LimitBundleFiltration.lean 2f4b47672c1dd35db2d0eaf509b22e2bb83b6825, 151–218; src/New/Lift/FiltrationCone/Defs.lean 20da2755c5e6956b203ad27c168fd90350a17d62, 85–107, 135–139 (whole ultralimit as weight cone).
- src/New/ModP/ParabolicBundle/LocalParabolicDegree.lean 292768f4933f4fb97e49102fb287ad392f321a61, 88–94, 127–154; src/New/Lift/Pencil/Reduction.lean a91137b12cb8e545c25a9ae73b1a449f30139132, 59–120, 136–182.
- src/New/Lift/FiltrationCone/LocalPairing.lean b5a4722f1a317b0a466686a1172848f618e1f877, 235–248, 292–298; src/New/Foundations/Filtration/BusemannPairing.lean 065b2a1c06fd32f92652800b390e965ed7c14b8e, 101–177.

Pre-cutoff independent reference checked: Bruce Kleiner and Bernhard Leeb, *Rigidity of quasi-isometries for symmetric spaces and Euclidean buildings*, Publ. Math. IHÉS 86 (1997), 115–197, DOI [10.1007/BF02698902](https://www.numdam.org/articles/10.1007/BF02698902/), published 28 Dec 1997. §2.4, Lemma 2.4.2 p.132, [Oxford-hosted original PDF](https://people.maths.ox.ac.uk/drutu/tcc5/KleinerLeeb.pdf), establishes completeness of the pointed metric ultralimit along a free ultrafilter on N, even without completeness of each factor. The following relation-closure proof is independent; it does not identify either candidate rank model with ordinary finite-dimensional geometric objects.

## 1. Independent metric ultralimit closure with auxiliary real bound

Let U be an ultrafilter on I with a function n:I→N tending to infinity along U. Let X_i be pointed metric spaces and X_U their pointed ultralimit (bounded along U modulo zero distance). Let E be a metric space. Given arbitrary relations S_i ⊆ X_i×E, define S as pairs (xi,e) for which there is a representative x_i of xi and a_i→_U e with (x_i,a_i)∈S_i for every i. Then S is closed.

Proof: if S empty, trivial. Otherwise every S_i nonempty, with a fixed witness sequence in S. Let (xi,e) belong to closure of S and fix a representative x_i. On the factor product use max metric. Put delta_i=inf_{q∈S_i} dist((x_i,e),q) ≥0, finite since S_i nonempty. For any epsilon>0 choose (eta,e')∈S at distance <epsilon/2 from (xi,e) with representatives (y_i,b_i)∈S_i. Along U the max distances dist((x_i,e),(y_i,b_i)) tend to max(d(xi,eta),d(e,e'))<epsilon/2. Therefore {i:delta_i<epsilon}∈U, so delta_i→_U0. Choose q_i=(u_i,v_i)∈S_i within delta_i+1/(n(i)+1) of (x_i,e); strict inequality possible by infimum definition, no minimizing element needed. This distance tends to0 along U. Hence u_i represents xi and v_i→_U e. If the chosen ultralimit convention requires uniform boundedness everywhere rather than U-boundedness, use the fixed witness on the complement of the U-large set where d(u_i,x_i)≤1; its representative is bounded, and all memberships persist. Thus (xi,e)∈S. Choice of one q_i per index is permitted in ordinary set theory. No exchange of countably many U-large intersections is made.

The n→∞ hypothesis cannot simply be discarded for arbitrary nonclosed S_i: principal ultrafilter on one point, X_i=R, E singleton, S_i=(0,1), gives nonclosed S. A free ultrafilter on N has the required n(i)=i. This independently verifies the core of Ultralimit 298–328.

DegreeLE in candidate Degree 48–50 is precisely such a relation, on scaled filtration representatives with finite degree steps and scaled quotientDegree<=D_i. Thus it is closed provided those stages and represented metric structure exist. For fixed xi, set {d:DegreeLE(xi,d)} is nonempty exactly at finite degree, closed and bounded below by 0; its infimum belongs to it. This is attainment of a bound for a fixed xi, not general minimization over all xi. Important: raw degree is defined by real sInf, with 0 by convention when no finite bound exists. Merely degree<=d without HasFiniteDegree does NOT prove a finite degree bound. The candidate uses the closed predicate including finiteness, correctly.

For a fixed finite family of local probes, A(xi)=sum local contacts is continuous by the Lipschitz bounds LocalParabolicDegree 88–94. The joint condition finite degree and parabolic degree>=b is equivalent to DegreeLE(xi,A(xi)−b). A continuous preimage of the closed set just proved is closed. This verifies ParabolicDegree 76–88 under the stage assumptions. In particular if (xi_n,b_n) converges with each joint constraint eventually true, the limit satisfies it. Every fixed finite family has its own eventual threshold; after obtaining a single limit independent of that family, universal quantification over finite families is valid, without a common threshold for all.

## 2. Full-norm curve: explicit rates and uniqueness (conditional)

Notation from Curve: rho=profileNorm(a,c), Delta=orbitDegreeBound(a,c)>=0, x_u=digitPoint of Taylor pair at integral u. Shared full norm and support/interlacing give ||x_u||=rho at every u; choose t>0 once with small gaps, so each (u,t x_u,t rho²) is a local condition. Rules 165–200 provides the required chart and full-norm contact transfer. Let I_n={n,...,2n}, M_n=(n+1)t, and zeta_n=HN of these weights divided by M_n, finite degree, norm<=rho. Source uses any off-node integer u since finite set cannot exhaust O_F, and all u have full norm. This is conditional on the full-norm, HN, and degree/contact lemmas previously audited.

For fixed finite family of distinct tests S with values b_w, norm sum Z, let n be large enough that I_n disjoint from S. The long norm inequality at an off-node integer is M_n rho²+sum b_w−Delta<=rho||HN of all weights||. Apply checkpoint 091's half-factor result, giving
    PD_S(zeta_n) >= sum b_w−Delta−Z²/(2 M_n).
Original Curve 126–149 has Z²/M_n. No requirement of uniformity in S for n; in particular take S empty for all n to obtain degree(zeta_n)<=Delta, with finiteness already known.

For S the anchor family at I_k, Z=M_k rho, disjoint as soon as n>2k. HN variational pairing with zeta_k gives
    <zeta_n,zeta_k> >= rho²−Delta/M_k−M_k rho²/(2 M_n).
Polarization implies the stronger explicit near inequality
    d(zeta_n,zeta_k)² <= 2Delta/M_k+ M_k rho²/M_n    (n>2k).
It retains a norm slack of 2rho²−||zeta_n||²−||zeta_k||² which can be subtracted from RHS, if desired. Even without the half-factor the Cauchy conclusion holds.

For epsilon>0 choose k so 2Delta/M_k<epsilon²/8; then choose N>2k and M_k rho²/M_N<epsilon²/8. All n,m>=N are within epsilon/2 of zeta_k, so triangle gives d(zeta_n,zeta_m)<epsilon. This is Curve 37–47's eventual fixed-anchor argument, not compactness of bounded balls. Completeness gives Omega. Taking n→infinity in the anchor inequality at fixed k yields the explicit rate
    d(Omega,zeta_k)² <= 2Delta/M_k   for EVERY k.
Thus d(zeta_k,zeta_l)<=sqrt(2Delta/M_k)+sqrt(2Delta/M_l), no relative-size restriction. Degree and all finite PD tests pass to the unique limit by section 1. No minimizer assumed before construction.

For a fixed integer u off I_n, the same contact lower bound yields <x_u,zeta_n.fibre(u)> >=rho²−Delta/M_n, giving squared distance <=2Delta/M_n by the norm bounds. Fibre continuity proves Omega.fibre(u)=x_u. The proof gives full norm for jets at infinity but does not explicitly assert the corresponding fibre equation at infinity. Also note that general WeightCone fibres are projections and may shorten norm (LimitBundleFiltration 169,196). Here Defs 85–107 identifies the entire ultrapower as the weight cone, so the specialized norm_fibre equality is legitimate. Distinguish these hypotheses; otherwise the argument's norm equality can fail.

NEW uniqueness and restricted optimal degree bound. Let xi have norm<=rho, finite degree, and meet the same tests with ANY finite budget d' (not necessarily Delta). For every anchor I_k, PD>=M_k rho²−d'. The HN variational principle and polarization give d(xi,zeta_k)²<=2d'/M_k. Since d' is fixed, xi=Omega. Thus at most one norm-bounded filtration can meet all conditions with a finite uniform budget. The common norm bound plus IsJetCurve ensures uniqueness of the source curve (not just sequence uniqueness). For that Omega, define d*=sup over all distinct finite test families of (sum b_w−PD_S(Omega)); the empty family gives deg(Omega)>=0 and all values <=Delta. Then it meets every condition with budget d*, and no smaller budget works. Combined with uniqueness this establishes the infimum is attained among the norm<=rho class, under source hypotheses. Does not assert uniqueness or compactness for arbitrary norm, or that d*=Delta. If Delta=0, the rate gives zeta_k=Omega for every k, hence degree 0; no assertion that every degree-zero limit is constant is needed.

## 3. Quantitative same-residue stability, even without exact good reduction

Assume the curve Omega exists, small gaps for unscaled profiles (necessary for unscaled y_s=x_s to be a test of value rho²), at prime v let D=deg Omega, Dbar=deg(red Omega). From empty-test bound and reduction, 0<=Dbar<=D<=Delta. Put E=Delta−Dbar>=0, comprising BOTH unspent original budget Delta−D and actual reduction loss D−Dbar. At any integer s source gives
    rho²−Delta <= local_s(y_s,Omega)−D
    local_s(y_s,Omega)+Dbar <= B_s(Omega,const y_s)+D.
Hence B_s>=rho²−E. Both arguments have norm rho, so Busemann defect delta_s=rho²−B_s lies in [0,E] by BusemannPairing 83,106–108. The source uses E=0; this implies exact SamePairing. For general E use the verified conditional mixed-difference inequality 118–130 with first probes w and 0 in both orders:
    |B_s(w,Omega)−B_s(w,const y_s)| <= ||w|| sqrt(2 delta_s).
The reverse inequality swaps the first probes, not the second arguments, since the defect need not be symmetric. Take w=const eta, exploit B_s on constants = beta_v and disc pairing depends only on residue. If s≡s' mod v then
    |beta_v(eta,y_s)−beta_v(eta,y_s')|
      <= ||eta||(sqrt(2 delta_s)+sqrt(2 delta_s'))
      <= 2||eta||sqrt(2E).
This extends samePairing_fibre 197–224 to a quantitative bound conditional on the exact same pairing and reduction laws, with no need for extra assumptions about geometry of the disc.

Independent parallel consequence within these hypotheses: singleton semicontinuity gives
    local_(sbar)(red y_s,red Omega)−Dbar >= local_s(y_s,Omega)−D >=rho²−Delta.
Since local term <= inner(fibre(red Omega,sbar),red y_s) (LocalParabolicDegree 127), and both norms <=rho (reduction preserves norms, fibre is contraction), polarization gives
    d(red y_s,fibre(red Omega,sbar))² <= 2E.
For congruent s,s' both reduced points are near the same reduced fibre, hence
    d(red y_s,red y_s')² <=8E.
The sharper first bound subtracts the norm slack 2rho²−||f||²−||red y_s||². For E=0 the result is actual reduced fibre equality as well as equality of beta pairings; it is NOT equality of original y_s. If Dbar=D<Delta, E may still be positive and exact conclusion not justified from this argument. This is a new explicit defect bound to use downstream; neither exact nor near good reduction is proved for a prime merely by invoking it.

## 4. Exact finite corroboration and sharpness in a metric model

Ordinary Euclidean special case B=inner, rho=1. Use rational unit directions u(t)=((1−t²)/(1+t²),2t/(1+t²)), fixed base e=(1,0). For symmetric u(t),u(−t), E=1−<u(t),e>=2t²/(1+t²), d²=16t²/(1+t²)², so d²/(8E)=1/(1+t²)→1 for nonzero t→0. This proves constant 8 is sharp given just shared centre, unit norms and contact defect, not that it is sharp for the candidate geometry. Cauchy–Schwarz gives the corresponding probe bound; choosing eta=(0,1) gives the same squared ratio. All computations below exact rational, not a test of real keys or targets, no Lean kernel verification.

Python 3.12.16, stdlib. 23 distinct directions, 13,225 probe inequalities, 2,116 reduced-centre comparisons (each verifies two pointwise bounds and shared distance), 3,174 exact anchor identities; largest finite ratio 16/17. Code:

```python
from fractions import Fraction as F
from itertools import product
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def norm2(x):return dot(x,x)
def unit(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
U=[unit(F(i,j)) for i,j in product(range(-4,5),range(1,5))]
U=list(dict.fromkeys(U))
base=(F(1),F(0))
probes=[(F(a),F(b)) for a,b in product(range(-2,3),repeat=2)]
pair=red=anchor=0
maximum=F(0)
for u,v in product(U,repeat=2):
    E=max(1-dot(base,u),1-dot(base,v))
    assert norm2(sub(u,v))<=8*E
    if E:maximum=max(maximum,norm2(sub(u,v))/(8*E))
    for q in probes:
        assert dot(q,sub(u,v))**2<=8*norm2(q)*E
        pair+=1
    for r in [F(0),F(1,3),F(2,3),F(1)]:
        f=tuple(r*a for a in base)
        E=max(1-dot(f,u),1-dot(f,v))
        assert norm2(sub(u,f))<=2*E and norm2(sub(v,f))<=2*E
        assert norm2(sub(u,v))<=8*E
        red+=1
for u,v,m in product(U,U,range(1,7)):
    delta=m*(1-dot(u,v))
    assert norm2(sub(u,v))==2*delta/m
    anchor+=1
print("unit directions, probe inequalities, reduced fibre inequalities, anchor identities:",len(U),pair,red,anchor)
print("largest positive-error ratio dist^2/(8E) on finite symmetric-angle test:",maximum)
```

## Status and next

Independently proved ordinary ultralimit relation closure, and reconstructed candidate degree preservation and quantifiers; derived explicit convergence rate and uniqueness/restricted optimal budget conditional on HN/full-norm laws, plus new quantitative congruent-fibre stability. No unrestricted degree attainment, full rank-module construction, or geometric proof of E=0. Lean/lake unavailable; source inspection, not kernel validation. Next: inspect src/New/Lift/Residue/OneDigit.lean (locate exact filename if necessary) and FullNorm/Shear.lean, in particular hub/linear conditions, narrow pencil and parameter selection making E or the meeting-budget error vanish; propagate 091 and 092 bounds if applicable. Non-tree seed, ERH and BSD remain independently unestablished; no decisive global contradiction proved.
