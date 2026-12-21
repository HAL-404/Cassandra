# 017 — Correction-dose concentration, repacking and round-wise precision ledger
Date 2026-12-21 (Central). Continued audit 016; pure mathematics only.

## Sources and scope
Read charter, current research log, audit 016 first. Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Candidate [AR] *Arithmetic tensor geometry*, Dec 11 2026, revision 25d68c071b4859f800ddbe07a3d51f37830104d2, [main.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), blob 0a77d073455e0aad605714aed0fc009598b633a6; lines 3227–3307 restoration, 3308 onward dose bounds, repacking and halving (read through 3760). [ET] compressor and slots recovered in 015–016 at the same revision. Historical baseline unchanged. The following classical references are separately dated and were checked again:
- Hoeffding, *Probability inequalities for sums of bounded random variables*, JASA 58 (1963) 13–30, [journal DOI](https://doi.org/10.1080/01621459.1963.10500830), [university-hosted PDF](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf), Theorem 1, equation 2.3 (0–1 independent variables), yields two-sided bound for fair signs as used below.
- O'Donnell, *Analysis of Boolean Functions* (2014), [Cambridge DOI](https://doi.org/10.1017/CBO9781139814782), Ch. 1 orthogonal Boolean characters and Parseval; the particular identity below is also proved directly by finite character orthogonality.
No new source claim is accepted on date/availability alone; the conditional comparator, CAT(0) and port graph premises are those of audits 010, 013–016.

## 1. Correction-bearing degree restoration
At a high-degree D0 regular directed base layout take n positions, each arc mass p=1/(nD0), energy Y^2=sum w_e^2/p. D0 is a fixed power-of-two order of an already constructed port graph (audit 015); choose enough remaining lane bits. Split off log_2 D0 bits as port at each base; each old base/remaining-lane group has D0 original lane positions. Keep the same total position count n by taking D0 new ports per group. For each old base arc, concatenate its D0 fields in source port order, placing the outgoing trunk at the port corresponding to its outgoing slot, and incoming trunk at the port of its incoming slot. Source-to-target XOR translates the removed port bits by a fixed permutation; use this order at both ends. A trunk therefore enforces precisely the same D0 equalities, provided every old half-field is tied to its corresponding segment.

There is exactly one trunk out and one in at each new port because the old degree D0 slots are distinct. Each original half-field at original port u and arc slot v is either local (u=v), or becomes one tie between u and v. There are two copies, outgoing and incoming, of ordered distinct pairs of ports. Demand widths are the unchanged original half-field widths; their total energy, at mass p per tie, is <=2Y^2. For trunks at new mass p'=D0 p/d0=1/(n d0), Cauchy–Schwarz on each D0-tuple gives total energy <=d0 Y^2. This remains valid for zero widths.

The connected symmetric regular loopless port graph has fixed degree d_H and bound gamma_H. Its normalized one-map inequality gives tie comparison constant J=2 gamma_H d0/d_H for masses p,p' as in audit 015. Apply the norm-grid/template selector identity from audit 016 to each port-group tie occurrence, with fixed J'_f>J. Scale energy by 1/p (using relative masses) and add the trunks. The added coefficient for rounding and corrections is structural since D0,d0 and motif lists fixed. Number of groups n/D0=O(n), hence exactly
 Y_new^2 <= (d0+2J'_f)Y^2 + C_f(n^2 m^2+n sum f^2),
where m is the fixed template scale and each f its weighted correction count (both types). Degree d0>=max(4,d_H+1) a power of two: port graph arcs count d_H in and out, trunk one in and out, pad common deficit by empty arcs to next port cyclically (D0>=2). This is loopless: old trunks join distinct old bases, and port/padding arcs join distinct ports. The port part uses no unverified field transfer. The local operation is an identity of old half-field equalities, expanded by conditional templates, with all old factors plus their open/cut arguments assigned whole to the port corresponding to that factor. Translation in remaining lanes preserves ordering and slots.

Choose fixed number of shrink steps so rho^s(d0+2J'_f)<=1/4; choose successive enough large intermediate degrees and finally a sufficiently large order D0 from the unbounded port sequence. All choices precede the asymptotic h and template accuracy/m. The position count decreases by a constant factor >2 (shrinks reduce, restoration leaves n unchanged). This proves the leading coefficient of one compression block conditional on local comparator, not the round's correction budget.

## 2. Dose bounds under fixed incidence lists
Write ell(x)=m+sum incident active widths, M1=max base lane mean ell, M2=RMS of ell across positions. For fixed r consecutive blocks the source's finite local lists of contributing old positions can be made uniform as follows. At each slot operation all slices, concatenations, padding and template words at one new occurrence derive from boundedly many old field endpoints, by the fixed degrees and consumed lane bits. The width bound from audit 016 is C(m+sum contributing incident widths). Each old position occurs boundedly many times over the lists: each field has two ends, a bounded number of slices, each old table moves once; each template has fixed graph arity and its aggregate widths bounded by its input widths. The number of lattice lanes merged is constant for these r blocks, independent of h, m and numerical rates. Lists are indexed by unweighted slots and fixed shifts of remaining lane coordinates, hence do not require scanning actual lanes. This proves, for new loads and every correction count across those r blocks, a bound C(m+sum_{x in L_i} ell(x)) with list length <=s and use multiplicity <=b, constants C,s,b depending only on layouts and r. This bound is for replaced active fields, not inherited open or cut arguments.

Taking a larger single A_r if needed:
- maximum load multiplies by at most C(1+s) since ell>=m;
- sum squares of new loads <=C^2(s+1)(n' m^2+b sum ell^2) by Cauchy–Schwarz. Position counts change by a structural bounded factor, so M2'<=A_r M2;
- each averaged list contribution for a fixed new base varies over a translate of a slice of the old base lanes of proportion at least a structural constant. Nonnegative loads imply its slice mean bounded by reciprocal of that proportion times M1. Hence M1'<=A_r M1;
- for U>=m, f_i<=C(1+s)U+C sum_{x in L_i}(ell(x)-U)_+. With A_r>=C(1+s), summing squares gives
   sum_i(f_i-A_r U)_+^2 <= C^2 s b sum_x (ell(x)-U)_+^2 <= A_r sum_x(ell(x)-U)_+^2.
Here lists for earlier occurrences are pulled back to the initial positions by composition; bounded length and bounded incidence multiplicity are preserved for fixed r.

Composing squared-energy recurrences from section 1 and 016 for r blocks, using n_sub<=C_r n at each step, fixed finite number of substeps and (sqrt(a+b)<=sqrt(a)+sqrt(b)), gives
 Y' <= 2^(-r)Y + A_r(nm+sqrt(n sum f^2)).
No bound on sum f^2 from sum f alone is claimed: a single f=F has sum squares F^2. Constants here do not depend on D,R, accuracy or m. The proof uses uniform aggregate field bounds, not an expansion of each local coefficient into all its bit assignments.

## 3. Smoothing and common coordinate choice
Assume reference load X, n positions, x=X/n, sum ell<=X, M1,M2<=D x, m<=x, D>=1. All bases have common lane count L=H_hi H_lo; if considered across blocks, maintain this common count. R is fixed power of two >=max(2,D^2), H_hi>=R. Let mu_v=average ell over lanes at base v and a_v=average ell^2. On the undirected degree <=2d0 base graph put
 nu_v=max(x,max_u (4d0)^(-dist(v,u)) mu_u)
(within component), and t_v=2^floor(log_2(Rx/nu_v)).
Then x<=nu_v<=D x; 1<=t_v<=R; t_v mu_v<=Rx. At neighboring v,w, nu_v/nu_w between (4d0)^-1 and 4d0 by triangle inequality. Rounding to power of two loses <2, so t_v/t_w lies within factor 8d0. There are at most (2d0)^j vertices at distance j from any u. Bound max by sum of nonnegative values, sum over v and interchange finite sums to obtain
 sum_v nu_v <= x #bases + (sum_{j>=0} 2^-j)sum_v mu_v <=3x #bases.
Since 1/t_v<=2nu_v/(Rx), group count sum_v L/t_v lies in [n/R,6n/R]. At each base group lanes varying first log_2 t_v high bits, fix other high bits and low index. Promote remaining bits of first log_2 R into the base label; all new bases have common lane count H_hi H_lo/R even if t_v differs.

To choose a single coordinate transform for all graph blocks take uniform nonzero A, uniform B in F_(H_hi), and fixed-list uniform binary linear M from high to low coordinates. Old high=A g+B, old low=l+Mg (binary addition). Its invertible affine block-triangular form sends each high coset as a whole with a low translation. Need list of O_R(log H) maps for H=H_hi H_lo, satisfying |avg_M chi(Mg')|<=1/R for all g'!=0 and nontrivial low characters chi. For a uniformly random linear map, Mg' is uniform low vector for each fixed nonzero g' (choose basis extending g'). Thus for each test independent sampled maps give fair signs. Hoeffding 2.3 on (sign+1)/2 gives failure probability <=2 exp(-N_s/(2 R^2)); union bound over <=H tests, N_s=ceil(2 R^2 ln(4H)) suffices with probability >=1/2. Fix any such list once for given dimensions (allow repeats). If low dimension is zero, no nontrivial tests and the zero map suffices. This proves existence and length, not a polylog-time search for the advice; the candidate permits common advice and later finite lookup construction. Independently applying a separate affine transform at every base would break the common translation property.

For each base and a fixed first log_2 R setting, the remaining H_hi/R high indices sample old distinct indices under affine A,B with exact one- and two-point uniform marginals (given distinct g1,g2 and old h1,h2, unique A=(h1-h2)/(g1-g2)!=0, B=h1-A g1). Full low-coset means are unaffected by M. Let v_h be the mean of a row of load ell, population mean mu and variance sigma^2<=a_v. For s=H_hi/R, average over the s transformed rows has exact variance sigma^2 (H_hi-s)/(s(H_hi-1)) <=a_v/s (when H_hi>1). Derive by expanding the square: each distinct pair centered product has mean -sigma^2/(H_hi-1). Chebyshev and union bound over R slices show
 Pr(base exceptional: any slice mean>mu_v+x)<=a_v R^2/(H_hi x^2).
Since mean_v a_v=M2^2, expected exceptional base fraction <=D^2 R^2/H_hi. No independence across bases is asserted.

For group G at base v let S_G=sum old ell over its t_v lanes. Center each old row F_h(l)=ell(h,l)-mu_v. With normalized real Fourier coefficients on the low binary vector space, orthogonality gives for distinct new high g1,g2, conditional on distinct old h1,h2:
 avg_{l,M} F_h1(l+Mg1)F_h2(l+Mg2)
 =sum_chi hat F_h1(chi)hat F_h2(chi) avg_M chi(M(g1+g2)).
The trivial character is product of centered row means. By Cauchy–Schwarz and Parseval (finite orthogonality of characters) the absolute nontrivial contribution <=(1/R) sqrt(avg_l F_h1^2 avg_l F_h2^2). Averaging over distinct h1,h2 yields at most (a_v-mu_v^2)/R<=a_v/R by AM–GM and uniform marginal. The trivial contribution's mean is nonpositive since the centered row means have zero sum. For g1=g2 the exact average centered square is a_v-mu_v^2. Hence
 E sum_G (S_G-t_v mu_v)^2 <= sum_v (L/t_v)[t_v+t_v(t_v-1)/R]a_v <=2nM2^2.
The pair estimate averages over all low indices of each grouping family, not over a fixed l separately; the total sum includes those indices. Markov with factor four for each of the two statistics gives simultaneous passing choice (union failure <=1/2). If expectation bound is zero, the nonnegative statistic vanishes almost surely, so still select the first passing transform. In particular for chosen transform centered sum <=8nD^2 x^2 and exceptional fraction <=4D^2 R^2/H_hi, over all graph blocks. Advice enumerates candidates; reports for all candidates must later be verified.

Why shear cannot simply be omitted: take 16 high indices and two low indices, every row (1,3), t=R=16, x=2, a_v=5, n=32. Affine A,B and **no low shear** give two groups of loads 16,48 and center 32; total centered square 512 >2n a_v=320. This is a counterexample to the naive no-shear moment estimate, not to [AR] with its common biased-shear list.

## 4. Repacking and structural constants
Cut all incident active fields at exceptional bases and retain them as independent shared arguments to be summed later, with any padding forced to zero. This preserves the contraction, not the active graph alone; record total cut communication. The affine change is common across bases, so old arc translation c becomes T0^-1 c, T0 the invertible linear part. Each group is a coset of the binary subspace varying its first log t high bits. These subspaces are nested across adjacent bases, and t ratios are <=8d0. Therefore a translated source group intersects at most max(1,t_v/t_w)<=8d0 destination groups, and vice versa. Partition each arc into these intersections, concatenate in source order (use same translated order at target). At one group, number of such bundles in either direction <=8d0^2. Trees of bounded size split incoming and concatenate outgoing trunks (one per direction for the group table), using exact copy/slice/permutation equalities with one lift of any compatible arguments. Each auxiliary table has undirected valence <=3; add zero-width reverse arcs to balance indegree/outdegree, then pad to d0>=4: for each missing slot a directed three-cycle through two fresh bases and d0-1 parallel two-cycles between those fresh bases fills deficits. All such base/arc choices are uniform over remaining lanes. This gives a loopless regular XOR-slot graph with at most C_g new positions per group, C_g only d0 dependent. Auxiliary fields are subwords or concatenations of the widths incident to the group: at any resulting position, m+sum of its field widths <=2S_G, since S_G=t_v m+sum original incident widths, and empty padded/scalar positions have load m. Exceptional groups lose all incident active widths, so their active loads reduce to m, even though inherited cut arguments may be large. No claim about total work follows from active load alone.

Let bar n be position count after repacking. Then n/R<=bar n<=6C_g n/R. For a nonexceptional base, a given promoted base label fixes log R-log t_v high bits; averaging S_G across new lanes is sum of t_v old slice means, each <=mu_v+x. Consequently it is <=t_v(mu_v+x)<=2Rx, and any resulting load mean <=4Rx. Exceptional active loads m also satisfy this. Uniform maximum bar ell_max<=2R ell_max. For centered tail, t_v mu_v<=Rx and each result load obeys (bar ell-2Rx)_+ <=2|S_G-t_v mu_v|. Summing with bounded number of positions per group gives
 sum(bar ell-2Rx)_+^2 <=32 C_g nD^2 x^2.
Minkowski yields bar M2<=2Rx+sqrt(32C_g nD^2 x^2/bar n)<= (2+sqrt(32C_g))Rx because R>=D^2. Thus both bar M1,M2<=C0 X/bar n by bar n<=6C_g n/R. Active Y satisfies Y^2=n d0 sum w^2<=d0 n sum ell^2, so bar Y<=sqrt(d0) bar n bar M2<=C0 X after enlarging C0. Pick C0 uniformly depending only on d0 and C_g, not D,R,m. This proves the claimed moment and tail estimates when full group operations are counted in the active layout. Open and cut arguments stay attached to the group tables, not to the active width bound.

## 5. Halving with correction doses; quantifier order
Allow high and low weighted correction totals at most delta X per substitution substep, jointly over all graph blocks. For fixed r blocks the number of substeps s_r is structural, hence F=sum f<=2s_r delta X. Set u=A_r C0 R x where C0 covers the threshold in section 4. Pointwise f^2<=2u f+(f-u)_+^2 follows by evaluating f<=u and f>u separately. The dose bound from section 2 and repack tail give
 bar n sum f^2 <= bar n(2u F+A_r C0 nD^2 x^2)
 <= B_r(X F+D^2 X^2/R).
The last step uses bar n<=C0 n/R and x=X/n. Thus C_g, A_r, B_r independent of D,R,delta and m. This is the key replacement for a false uniform maximum bound on the doses.

After r blocks n'<=bar n and total active width <=Y' (Cauchy–Schwarz with unit total arc mass). Therefore sum ell'=mn'+2 sum w' obeys
 sum ell' <=2^(1-r) C0 X + C_r[X/R+sqrt(XF)+D X/sqrt(R)]
since mn<=X. Choose r fixed so first term <=X/4, then D>=max(1,2A_r C0), then power-of-two R>=D^2 sufficiently large that C_r(1/R+D/sqrt R)<=1/8 and bar n<=n, finally delta sufficiently small that C_r sqrt(2s_r delta)<=1/8. This produces sum ell'<=X/2. Also M'_1,M'_2<=A_r C0 X/bar n<=D(X/2)/n'. No circular dependence of the choices on accuracy or m. Later choose the two numerical rates in terms of delta, then template scale m. For example when m is fixed and starting width w grows, take h large enough w>=m so initial load bound is possible. If coefficients C0 or A_r had depended on accuracy/m, this selection order would not be justified; the fixed width-grid and structural selector length from audit 016 are exactly why independence matters.

## 6. Round-wise path/precision bookkeeping (conditional on exact history verification)
Check [AR] source's initial bundling and asymptotic exponents. Keep beta=.05, kappa0=.25, gamma=.002, w=2^floor(kappa0 log_2 h), S=sum H s_i, X0=C_S S, X_*=2^-N X0, N<=a log_2 h, 0<a<.001. Starting grouping by bottom log w bits of replicas yields O(S/w) positions, each active load O(w+m) from bounded valence plus identity/padding, so for fixed m sufficiently large h gives load O(w). Choose C_S structurally large for starting sums and moments. Initial high coordinates are floor(beta log_2 h), disjoint from bottom log w bits (K chosen large). Every round consumes a fixed number of high bits and can multiply base-count, maximum load and tree/list size by at most structural constants (R fixed before h); choose a smaller than gamma/log_2 of each such constant, with strict slack for the rounding factors. Then for all used rounds H_hi>=h^(beta-gamma), base count per graph block <=s_i h^gamma, maximum active load<=h^(kappa0+gamma) (constant factors absorbed by slack). Also n<=O(S/w) since each round repacks with bar n<=n then shrinks. Number of ancestor tree nodes per position <=h^gamma provided nodes are compact local operations, not term-by-term contraction expansion. This is the count needed for the later dictionary argument.

Cut ledger: at each round exceptional fraction <=4D^2R^2/H_hi, with common lane count so exceptional positions have same fraction. Degree bounded and pad each cut field to ceil(h^(kappa0+gamma)) bits (>=width), sum over N:
 cut width <=O(N(S/w)h^(-beta+gamma)h^(kappa0+gamma))
 =O(S log h h^(-.046)) <= S h^(-.03)
for sufficiently large h. Since X_*>=C_S S h^-a, total cut width=o(X_*). Pad bits must be constrained to zero; without that, extra summation multiplicity corrupts exactness. This estimate counts all padding, including cuts that later have both ends at one task.

At fixed substep, integer local factors obtained by summing a bounded number of fields of length O(h^(kappa0+gamma)) and multiplying ternary entries have coefficients <=2^O(h^(kappa0+gamma)). Expand each integer output table into signed binary digits at a common chosen level for the entire table, extracting the level's scalar 2^d; ceil(h^.3) levels eventually suffice because .3>.252. This preserves the value exactly and restores integer ternary factors. Per substep O(S/w) table/occurrence histogram or level choices each O(log h) bits: the lists of types are fixed after rates and m selected; maximum active widths polynomial in h. O(log h) substeps yield history-bit count O((S/w)(log h)^2)=o(X_*) since exponent a-kappa0<0. Exterior choices V^o(1) and signed sum multiplicities 2^o(X_*) are negligible compared to X_* if S>=V^.9 as stipulated. Deterministic layout, reports and cut decisions then must have a unique verification for each legal history; arbitrary extra witnesses not covered by this count. This remains a separate task obligation, not assumed proved.

For each original substep within a round, total active widths, widths opened at both ends, and total template multiplicity are O(X): use the bounded list incidence over fixed r blocks, starting sum ell<=X, normalized template ceiling overhead O(nm)<=O(X). This O(X) coefficient is independent of numerical accuracy and m, because structural width bound and weighted f<=mu_b<=B+m do not depend on them. Given fixed history, old integer path count is at most 2^O(X) from all active/cut bits and opened labels, with all exterior/history bits o(X_*). Thus conditional on histories giving exactly the claimed integer contraction and no redundant summation witnesses, choose common b independent of accuracy and m, >=2c_z, for audit 016's digit-substitution bound at level 2z, current U=X. Since z<=c_z X_*<=c_z X, hypothesis 2z<=bX met. Use weighted counts with weight d_grid (template multiplicity m/d_grid), so per-class cutoff delta X exactly as in section 5. Choose low/high rates from audit 016 and then fixed m. Comparing consecutive full external-coordinate tensors avoids amplifying errors from earlier substeps. There are O(log h) such comparisons, so total low <=O(log h)2^-2z<=2^-z for z>=h sufficiently large, high parts remain divisible by 2^z. New exponent after substitution O(X)<=O(S); after each digit-plane expansion adds at most O((S/w)h^.3), or over all levels O((S/w)h^.3 log h), still o(Sh). At final active load <=X_*, cut and history overhead o(X_*), giving <=2^(X_*+o(X_*)) paths in the formal contraction. The bound is not yet established for an implemented verifier: the reports/circuit tasks must preserve the exact number and sign of formal paths, even for variable tables, canonical padding and dictionary evaluations. Counts may depend on fixed parameters in their thresholds; no uniform finite h claimed.

## 7. Exact bounded tests
Standard-library Python, exact Fractions. Enumerate all 180 affine/shear candidates in F4 high and binary two-dimensional low indexing, using a list of 15 of the 16 maps (omitting zero, actual bias 1/15). This tests the finite mean identities, not the asymptotic small-list construction. Check smoothing/group counts on a small cycle and arbitrary nonnegative weighted-dose lists. Include the explicit no-shear counterexample.
```python
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import deque

rng=Random(17021)
Hh,Hl,R=4,4,4
def mul4(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return r
def shear(M,g):return (M[0] if g&1 else 0)^(M[1] if g&2 else 0)
Ms=list(product(range(Hl),repeat=2))[1:] # omit zero, bias = 1/15
for g,u in product(range(1,Hh),range(1,Hl)):
    assert abs(sum((-1)**((u&shear(M,g)).bit_count()) for M in Ms)) * R<=len(Ms)
transforms=list(product(range(1,Hh),range(Hh),Ms))
cases=0
for _ in range(12):
    L=[[rng.randrange(1,16) for l in range(Hl)] for g in range(Hh)]
    mu=F(sum(map(sum,L)),Hh*Hl); a=F(sum(v*v for row in L for v in row),Hh*Hl)
    x=F(4)
    for t in (1,2,4):
        total=F(0);bad=0; slice_var=[F(0) for _ in range(R)]
        for A,B,M in transforms:
            vals=[[L[mul4(A,g)^B][l^shear(M,g)] for l in range(Hl)] for g in range(Hh)]
            # Here slices fix both high bits, so each is one full row.
            rowmeans=[F(sum(row),Hl) for row in vals]
            bad+=any(v>mu+x for v in rowmeans)
            for k,v in enumerate(rowmeans):slice_var[k]+=(v-mu)**2
            for g0 in range(0,Hh,t):
                for l in range(Hl):
                    S=sum(vals[g][l] for g in range(g0,g0+t))
                    total+=(S-t*mu)**2
        assert total/len(transforms)<=2*Hh*Hl*a
        assert F(bad,len(transforms))<=a*R*R/(Hh*x*x)
        assert all(v/len(transforms)<=a*R/Hh for v in slice_var)
        cases+=1
# Exact smoothing calculation for a 9-cycle with arbitrary nonnegative means.
N=9;d=4;x=F(16);R2=64
depth=lambda v,u:min((v-u)%N,(u-v)%N)
smooth=0
for _ in range(100):
    mu=[F(rng.randrange(1,65)) for i in range(N)]
    x=max(F(1),sum(mu)/N)
    nu=[max([x]+[mu[u]/(4*d)**depth(v,u) for u in range(N)]) for v in range(N)]
    t=[]
    for v in range(N):
        k=1
        while 2*k<=R2*x/nu[v]:k*=2
        t.append(k)
    assert all(1<=k<=R2 for k in t)
    assert sum(nu)<=3*x*N
    assert all(t[v]*mu[v]<=R2*x for v in range(N))
    assert F(N,R2)<=sum(F(1,k) for k in t)<=F(6*N,R2)
    assert all(max(t[v],t[(v+1)%N])<=8*d*min(t[v],t[(v+1)%N]) for v in range(N))
    smooth+=1
# Tail-to-energy inequality on arbitrary synthetic weighted doses.
for _ in range(200):
    U=F(rng.randrange(1,10))
    f=[F(rng.randrange(30)) for i in range(20)]
    assert sum(z*z for z in f)<=2*U*sum(f)+sum(max(z-U,0)**2 for z in f)
print("bias tests", (Hh-1)*(Hl-1), "transforms",len(transforms), "moment cases",cases)
print("smoothing cases",smooth,"dose inequalities",200)
# No shear counterexample: 16 high lanes, low loads 1 and 3, t=16.
n=32;t=16;a=F(5);dev=2*t*t
assert dev>2*n*a
print("no-shear centered sum",dev,"claimed bound without shear",2*n*a)
```
Output:
```
bias tests 9 transforms 180 moment cases 36
smoothing cases 100 dose inequalities 200
no-shear centered sum 512 claimed bound without shear 320
```
All assertions passed. The finite tests corroborate the bounds and counterexample only.

## Next
Read [AR] “Dividing the computation into bounded tasks” (starting following the numerical ledger, through end of Lemma compressor); verify source's report aggregation, deterministic/canonical records and signed multiplicity, message counts, dictionary, and work estimates, with explicit distinction between uniform and varying tables. Then the acceleration/protocol/diagonal steps. The conditional moment halving and formal precision ledger do not establish that implementation or the modular-flat induction. General [36] comparisons, field-extension descent, packet law (4.108) and BSD remain open. No decisive global gap or professor decision required.
