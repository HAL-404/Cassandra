# Audit 184 — register coordinates and centered probe updates

Run: 2026-12-30 (Central); continuation of audit 183. Pinned private starting main 8523bfc6adff3823ad2b82d919b7e96aad5377f5. Uploaded *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, §6.4.2, pp.399–400 through (6.12), with dependency checks at (4.3) p.126, Def.6.3 p.354, (6.2) pp.356–357, Prop.6.10 pp.359–360, Lemma 6.21 pp.375–376 and (6.10) pp.387–388. PDF SHA-256 unchanged: 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465.

**Status:** conditional proof reconstruction plus exact finite controls. Assume the legal modular-length flag category, candidate return laws, stable slot restrictions, length-preserving strictification isomorphisms and degree separation as in earlier audits; these are NOT independently established by this note. No inference of BSD or security exploitation.

## Historical baseline versus newer evidence

Historical: I. D. Berg and I. G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces*, Geometriae Dedicata 133 (2008), 195–218, DOI https://doi.org/10.1007/s10711-008-9243-3. University of Illinois bibliographic record and abstract checked at https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/ . Geodesically connected CAT(0) spaces satisfy the quadrilateral-cosine/Cauchy-Schwarz characterization for distinct pairs. Full original text not inspected; the particular estimate below is proved from the candidate CAT comparison, so no stronger hypothesis is imported from the abstract.

Newer candidate [34], separate: openai/math pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2, preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex, blob 3b3f90d44fd6e929c9b0eba93b8d7a18e15f6c52, lines 11840–12015 freshly inspected: pair law by lengths, concavity of supermodular degree on apartment, CAT comparison, formal four-point pairing and interpolation Lipschitz bound. Lines 12409–12595 checked in audit 183: fixed-addition and grading contractions via hinges. These are conditional on legal length/cut/degree systems. Sections 7.5.2–3 integral direct sum splitting and degree separation are used below as named manuscript premises, not independently revalidated here.

## 1. Tangent velocity — explicit shear error

Use candidate form (4.3) at h=v=1 and equal column form: Q(theta)=A(theta)^T A(theta), A(theta)=[[1,0],[theta,1]], theta=z/sqrt(s). Congruence by A(theta)^(-1) reduces the pair to I,Q(h) where h=(z'-z)/sqrt(s). The latter has determinant 1, trace 2+h^2, hence positive eigenvalues exp(±2 asinh(|h|/2)). Write the unordered log pair as ±2 asinh(h/2); sign order is immaterial for the symmetric row law. The bound
|2 asinh(h/2)-h| <= |h|^3/24
follows by integrating 0<=1-(1+t^2)^(-1/2)<=t^2/2 on [0,|h|/2]. This is a uniform cubic, not a formal Taylor approximation.

Set z=x epsilon/N, z'=x' epsilon/N, delta=epsilon/(N sqrt(s*)), d=x'-x. Then
|2 asinh(h/2)/delta - d sqrt(s*/s)| <= |d|^3 epsilon^2 sqrt(s*)/(24 N^2 s^(3/2)).
For fixed positive band lower endpoint s0 and bounded d the bound tends uniformly to zero with epsilon. From Prop.6.10(1), row log pair (1,-1) and equal columns has N(0,2) score-difference law; scaling by a real coefficient scales that law, and Def.6.3 and Lemma 6.21 assert mixture and second moments on the ordinary slot. Thus after taking the inner limits at fixed epsilon the tangent law is d V, V=sqrt(s*/s) U(log s), with conditional U~N(0,2). To see second-moment convergence directly in this asserted mixture model, couple the scalings of a single variance-two normal at each s; the L2 error is <=sqrt(2) times the displayed uniform bound. With log s uniform on the band of log length L about log s*, E V^2=2 sinh(L/2)/(L/2), with limit 2 at L=0. In particular positive and finite. This law provides a metric line x -> X(x) with d2 distances ||V||_2 |x'-x|; uniqueness of geodesics in CAT(0) and audit 182 Cor.6.44 then give the velocity chart. No joint law at distinct frequencies is inferred from the one-axis Gaussian marginals.

**Limit order:** the inner o(1) estimates must be taken at fixed real epsilon (and fixed sector count) before division by delta. The explicit cubic handles the subsequent epsilon->0. An unspecified error o(1) along the outer tangent filter alone does not imply o(delta); e.g. sqrt(epsilon). No diagonal uniformity across sector counts claimed.

## 2. Slot suffix compatibility and phase labels

For suffix P_a, suppose the return restriction to the shorter slot is the asserted shorter-slot return, and P_z preserve kernels, with limiting quotient fraction a>0. The candidate p.399 uses these facts; compare Theorem 4.16(1) p.126 and (6.10) p.387, which invoke prescribed prefix proportions and spectator splitting. In ordinary-slot units, rounding up depth on the 1/n mesh changes the fraction by <=1/(nt) for t>0 (limit at fixed epsilon, nt infinite), provided the normalized length is proportional to thickness as asserted. No exact equality before taking standard parts is needed. At a=0 or a=1 use the literal whole/zero suffix.

Conditional on the same normalized quotient velocity law, the quotient relative trace on the x-line is zero (centered normal). The ambient trace on that line is also zero; by length additivity the suffix pairing is constant, hence compatible. Apply audit 182 to all L2 velocity labels: quotient relative trace equals a E f and suffix relative trace equals (1-a) E f. This uses identification of the projected velocity chart as in audit 182; no inference from length fractions alone. For each fixed jitter sector the same argument requires genuine simultaneous projectors respecting restrictions and identical normalized velocity laws, not merely matching weighted marginals. Candidate uses spectator invariance (Theorem 4.14(G), Lemma 6.21 and §6.3.3). Audit 183 supplies conditional chart extension to velocity, independent sector coordinate u and independent uniform layer xi.

Definition 6.51: let A(v,u)=(alpha+eta u)v. Translation f -> f-A on L2(nu x uniform variables) preserves monotonicity in xi, joins/meets, scalar shifts, relative traces and pair distances, since A is independent of xi. Marker M(k) must induce a length-preserving lattice isomorphism on strictification (not just preserve a norm), as presumed by the manuscript. Such an isomorphism preserves cut intersection lengths and hence pair laws, trace and interpolation. Thus the re-based chart is M(k) C(f-A), relative to M(k) C(-A); ideal marked input M(k) C(0) corresponds to label A. No corresponding degree preservation for marker asserted.

Equation (6.2) uses k=2 floor(B_s eta epsilon/(nN)) * (n alpha/(2 eta)+i+(1-n)/2). Put u_i=(2i+1-n)/n; then twice the parenthesis equals n(alpha/eta+u_i), and the floor error after dividing by B_s is <=n(|alpha|/eta+1)/B_s. For fixed alpha,eta,epsilon,N, B_s=n^(5+o(1)) makes this error o(delta) in the inner standard part (with positive finite s*). For any x, working label xV corresponds to packed interpolation at time (x-alpha-eta u)epsilon/N and then marker. At finite sector mesh, replacing u by its sector midpoint c gives L2 chart error <=eta ||V||_2 mesh/2 (mesh = full interval width), by independence or the pointwise bound; the exact marker rounding/packed time discretization must vanish after division by delta at fixed epsilon. Lemma 6.21/packed averaging supplies the asserted inner law for the nearest legal time. This is an explicit proof obligation if the legal time mesh is not negligible relative to delta; knowing only an outer o(1) does not suffice.

## 3. Definition 6.52: one centered update, degree and literal bounds

Let participating registers have equal length and total normalized probability one; the binary flag 1_P has score 1 on subobject P and 0 on quotient. With p0 the standard length fraction, U=1_P-p0, its norm-square tends to p0(1-p0) <=1/4. Before standard parts the fraction p may differ from p0; E U^2=p(1-2p0)+p0^2, so error <=|p-p0|. The absolute score bound is one. Addition of a U on an apartment in delta units is the operation T. Monotonicity, translation equivariance and fixed trace increment imply both oriented hinge contractions (see pinned [34] as in audit 183); integrating at representatives gives squared RMS contraction. Grading contracts aggregate RMS, with split comparator fixed. Temporary sector shifts are isometries between split flags; undoing cancels the shift. For a binary tree of alternatives of the same duration, CAT convexity gives contraction by weighted averaging of distances, yielding aggregate contraction of split inputs.

For degree assume actual integral projectors, split subbundle flags and degree superadditivity on common apartment: deg(F+a delta U)>=deg(F)+a delta deg(U); positive coefficient is essential. Grading cannot decrease degree by the candidate separation property; degrees of temporary shifts cancel because split relative sector lengths/degrees are fixed by the summands. If -deg(U)/mu<=H then loss is <=a delta H in units of mu for the chosen participating direct sum convention. Interpolation preserves the same lower bound by concavity. Literal old/new cut containment with threshold displacement a delta follows from F-a delta<=F+a delta U<=F+a delta (common apartment); grading is monotone and fixes split F, and interpolating objects within an order interval remains in it by monotonicity. Over finitely many steps the displacements and degree bounds add. This does not establish that the actual short probes meet the stated degree H; that is the next obligation.

## 4. Equation (6.12): squared-distance one-step bound

Use dimensionless scores in delta units, with normalization over the participating direct sum. Let D_P(F)-D_P(G)=<F,U>-<G,U> (relative pairing; subtract before taking standard parts). In the apartment of F,U,
||F+aU||^2=||F||^2+2a<F,U>+a^2||U||^2.
For a>=0, superadditivity and positive homogeneity of the fixed-G pairing on this apartment give <F+aU,G>>=<F,G>+a<U,G>. Expanding distance squared and subtracting d2(F,G)^2 yields
d2(F+aU,G)^2-d2(F,G)^2 <= 2a(D_P(F)-D_P(G))+a^2||U||^2.
The derivation uses finite representatives first, so large absolute norms cancel before tangent standard parts, and applies to negative centered score -p0 by the signed-score apartment definition (coefficient a still nonnegative). Grading only reduces new distance with split G; undoing shifts preserves both distances. For a convex tree of alternatives use convexity of squared distance to G and weighted averages of each bound, not a nonexistent global simultaneous apartment.

Four-point estimate: formal pairing Q(X,X';Y,Y')=1/2[d(X,Y')^2+d(X',Y)^2-d(X,Y)^2-d(X',Y')^2]. CAT comparison twice on the two segments gives 0 <= (1-t)^2 d(X,X')^2 + t^2 d(Y,Y')^2 -2t(1-t)Q for 0<t<1. Choose t=d(X,X')/(d(X,X')+d(Y,Y')) and reverse Y,Y' for the absolute bound; zero cases follow directly. Hence |D_P(F)-D_P(G)|<=d2(F,G)d2(U,0) <=(1/2)d2(F,G) in the centered limit, a sharpening of the manuscript's bound 1. With a single probe this gives a coarse squared-distance increase bound a d2(F,G)+a^2/4. The sum over two equal-size registers is twice the averaged squared distance; do not omit this factor if transferring a bound to the aggregate. Unequal lengths require actual mixture weights. All of these are conditional geometric inequalities independent of the unknown arithmetic probe construction.

## 5. Bounded clipping identity

For C>0, sign(0)=0, integral_{-C}^C sign(v-x) dx /2 equals clip_C(v): for |v|<=C split the interval at v, otherwise constant sign. With m equal subintervals and their midpoints x_i, C/m sum_i sign(v-x_i) differs uniformly by <=C/m: all intervals wholly on either side are exact; only the interval containing v can have a discrepancy, at most its half-width in the integrated normalization (including the midpoint tie). Thus L2 error <=C/m without moment or density assumptions. This identity does not establish that the candidate sorted updates implement the sign tests.

## 6. Exact finite controls

Ran Python 3, rational/integer arithmetic. 8,192 binary-flag centered update cases over all 16 subspaces of F_2^3, two positive durations and arbitrary noncommuting subspace triples; 4,815 clipping midpoint cases at rational heights and velocities. All passed. Finite subspaces are merely pure mathematical controls, not actual generalized-category flags. No cryptographic targets or Lean run.

```python
from itertools import combinations,product
from fractions import Fraction as Q
V=frozenset(range(8)); Z=frozenset([0])
S=[frozenset(c) for n in (1,2,4,8) for c in combinations(range(8),n)
   if 0 in c and all(a^b in c for a in c for b in c)]
def j(A,B):return frozenset(a^b for a in A for b in B)
def r(A):return len(A).bit_length()-1
def cut(A,t,lo=0,hi=2):return V if t<=lo else A if t<=hi else Z
def cells(F,G,fs,gs):
    for i,x in enumerate(fs):
        for k,y in enumerate(gs):
            X=F(x); Y=G(y)
            Xn=F(fs[i+1]) if i+1<len(fs) else Z
            Yn=G(gs[k+1]) if k+1<len(gs) else Z
            m=r(X&Y)-r(Xn&Y)-r(X&Yn)+r(Xn&Yn)
            assert m>=0
            yield x,y,m
def dist(F,G,fs,gs):return sum((x-y)**2*m for x,y,m in cells(F,G,fs,gs))
n=0
for A,P,B in product(S,repeat=3):
    for a in (3,6):
        F=lambda t:cut(A,t)
        G=lambda t:cut(B,t,-1,3)
        p=r(P); shift=a*p//3
        H=lambda t:j(F(t+shift),P&F(t+shift-a))
        fs=(0,2); gs=(-1,3); hs=sorted(set((-shift,2-shift,a-shift,2+a-shift)))
        U=lambda t:cut(P,t,-Q(p,3),1-Q(p,3))
        us=(-Q(p,3),1-Q(p,3))
        D=lambda X,xs:sum(x*y*m for x,y,m in cells(X,U,xs,us))
        rhs=2*a*(D(F,fs)-D(G,gs))+a*a*sum(y*y*m for x,y,m in cells(U,U,us,us))
        assert dist(H,G,hs,gs)-dist(F,G,fs,gs)<=rhs
        n+=1
print(n)
def sign(z):return (z>0)-(z<0)
n=0
for C in (Q(1,3),Q(1),Q(5,2)):
    for m in (1,2,4,8,16):
        pts=[-C+(2*i+1)*C/m for i in range(m)]
        for v in [Q(i,40) for i in range(-160,161)]:
            approx=C*sum(sign(v-x) for x in pts)/m
            assert abs(approx-max(-C,min(C,v)))<=C/m
            n+=1
print(n)
```

Expected stdout: 8192 then 4815. Zero floating error.

## 7. Next obligation

Continue §6.4.2 pp.400–402: short probe layout, batched threshold and mask q(xi), degree bound (6.8) and rounding, (6.10) transfer to sorted sectors, bin exchange and Lemma 6.55. Then path implementation, cumulative error and Theorem 6.8(1)–(3). Actual legal projector/return/deep-probe properties, all-dimensional modular seed, AR/AH/SA, ERH and BSD remain independently unestablished; no decisive global gap found. Historical baseline unchanged.
