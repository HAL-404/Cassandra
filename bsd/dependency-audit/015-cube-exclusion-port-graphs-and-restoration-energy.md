# 015 — Cube exclusion, uniform port graphs and degree-restoration energy
Date 2026-12-21 (Central). Continuation of audit 014. Pure mathematics only.

## Scope and source recovery
Read the charter, current log and audit 014 first. Rechecked uploaded BSD PDF SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465. Preserve the dated historical baseline and the candidate-vs-established distinction.

[AR] *Arithmetic tensor geometry* (Dec 11, 2026), pinned revision 25d68c071b4859f800ddbe07a3d51f37830104d2, main.tex blob 0a77d073455e0aad605714aed0fc009598b633a6, lines 3011–3307 (energy substitution, six-point shrink, port graph and degree restoration). [ET] *Euclidean geometry in the asymptotic spectrum of tensors* (Nov 24, 2026), same revision, directory `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/`. Recovered the previously missing source for [AR]'s Proposition 11.2/Lemma 11.3 citation: [port-graphs.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/port-graphs.tex), blob 418a2e0442817bb69cbbd22abbf8b3009624c289, and [ports-appendix.tex](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ports-appendix.tex), blob 2a796f6fa252feab37f094cf58f37f0d1c5bcabc, lines 33–109, 110–167, 168–end. The pinned main.tex inputs ports.tex (cube exclusion), but does not explicitly input port-graphs.tex; the latter does input ports-appendix.tex. Thus exact old section numbering is not inferred from the current assembled source. The recovered standalone proof is checked directly. Also compressor.tex blob a5368884147dca2dac0442f715ac8727ed60bd29 lines 146–255 and curvature.tex blob 9269654e26f361ff7b130ae3adcc8007db719a04 lines 230–242.

Pre-cutoff established literature checked separately 2026-12-21:
- Reingold, Vadhan & Wigderson, *Entropy waves, the zig-zag graph product, and new constant-degree expanders*, Ann. Math. 155 (2002), 157–187, [journal](https://annals.math.princeton.edu/2002/155-1/p04), [PDF](https://www.math.mcgill.ca/goren/667.2010/Reingold.Vadhan.Wigderson.pdf), definition 6.6, p. 184. Balanced replacement product uses equal weights for within-cloud transitions and the external matching.
- Mendel & Naor, *Nonlinear spectral calculus and super-expanders*, [IAS author PDF](https://www.ias.edu/sites/default/files/math/csdm/12-13/mmendel_nonlinear_spectral_calculus_and_super_expanders.pdf), theorem 1.13(V), section 8, especially corollary 8.7, for related TWO-map gap bounds for metric kernels; not interchangeable with the one-map constants proved here.
- Mendel & Naor, *Spectral calculus and Lipschitz extension for barycentric metric spaces*, [author PDF](https://web.math.princeton.edu/~naor/homepage%20files/cat0-extension.pdf), corollary 1.9 p. 7: for CAT(0) spaces a Cesaro average of powers of a symmetric stochastic matrix has two-map gap bounded by universal constant times max(1, original two-map gap/t). The one-map argument below avoids assuming a two-map input bound.
- Bridson–Haefliger (1999) CAT(0) midpoint inequality and equality, as audit 011; audits 013–014 supply candidate spectral-geodesic/norm-rigidity premises within their stated assumptions. All sources above predating cutoff are kept separate from [AR]/[ET] candidate claims.

## 1. Metric-only lemma: uniform Grassmannian gap
Assumptions: class X consists of complete CAT(0) spaces, closed under positive rescaling, with a uniform maximum-norm separation of the distance arrays of the unit ell-cube corners from all realizable arrays, ell=k+1. It suffices to have the closure and cube filling established in audits 011, 013, 014 under their geometric premises. The result below is a conditional implication on this class, not an assertion that the next modular flat exists or does not exist.

Choose a fixed power of two m>ell, W=F_2^(2m), and G the finite set of m-dimensional subspaces of W. The binary field is purely an index set, unrelated to the coefficient field of a target spectral space. For a map x:G->X let B_r be the mean of squared distances on ordered pairs (U,V) of m-planes satisfying dim(U+V)=m+r.

CAT(0) gives the four-point bound AC^2+BD^2 <= AB^2+BC^2+CD^2+DA^2 (distances denoted by pair names). Indeed apply the squared midpoint inequality at the midpoint o of AC to B,D, then BD^2<=2(BO^2+DO^2). At equality both midpoint inequalities are equalities and o is also midpoint of BD by equality in triangle and Cauchy–Schwarz. Repeating with the diagonals exchanged shows that each adjacent pair of side squares sums to the same constant (AC^2+BD^2)/2. Thus opposite sides have equal lengths, including degeneracies.

For r,s>0 with r+s<=m choose independent spaces K,R0,R1,S0,S1 of dimensions m-r-s,r,r,s,s. Their total dimension m+r+s<=2m permits this choice. The four m-planes K+Ri+Sj give opposite sides of Grassmann distance r or s, diagonals r+s. GL(W) is transitive on ordered pairs with fixed intersection dimension (choose a basis of intersection and complete independently), so averaging all translates yields B_(r+s)<=B_r+B_s. Inductively B_r<=r B_1. If B_1=0 all distances vanish. Normalize B_1=1 otherwise.

If B_m=m then all B_r=r by splitting m into r and m-r. The finite mean deficit of each quadrilateral type is zero, so EVERY translate of each such configuration is an equality quadrilateral, with opposite sides equal. Here is an explicit proof that all pairs at distance r<m have the same image length, not just their means.

Fix independent 2r columns spanning two r-planes U,U'. Choose m-r further columns of span S, independent jointly. The length between S+U and S+U' is unchanged if one completion column is replaced by a vector outside the whole old span. The two completions share an (m-r-1)-plane, and their changed columns are independent modulo the common 2r columns and shared completion. The resulting four m-planes form the (r,1) equality quadrilateral described above.

Connectivity fact: for an independent tuple of length L<dim W with a prescribed fixed subtuple, any two independent tuples of the free columns can be connected by replacements of a single free column by a vector outside the current entire span. To align a target free column, if it lies outside the present span directly replace its slot. If inside, it has nonzero coefficient at some not-yet-aligned free column by independence of the target columns. Swap that column into the needed slot if necessary. A swap x,y is three legal moves x->w,y->x,w->y with w outside the span. Now the desired column has nonzero coefficient on the displaced column; replacing that column with an outside vector leaves the desired column outside the new span, so a second replacement realizes it. Already aligned and prescribed columns never move. Repeat. Over F_2 coefficients are 1, but the argument also works for nonzero coefficients over other fields. A spare vector exists because L<dim W. Apply this at L=m+r<2m to see independence of the completion S.

One can now replace any of the original 2r columns z by z' outside their span without changing the common length: choose a completion containing z+z', which is outside the original span, and extend independently to m-r columns. The same S is independent of the new 2r columns (their spans modulo S are identical and independent). The two resulting m-planes are unchanged since z+z' in S. Apply connectivity again with L=2r<2m; all independent ordered 2r-tuples give the same length. Every pair of m-planes of distance r has this presentation but not necessarily uniquely; the length is consequently sqrt(B_r)=sqrt(r). Choose ell independent pairs and m-ell common columns (m+ell<2m), and one column from each pair. The 2^ell planes have squared pair distances in X equal to the Hamming counts, all <=ell<m. They are exactly the forbidden Euclidean cube corners.

For a uniform gap, not just pointwise strictness: with N=|G| each individual squared distance in class r is at most (# ordered pairs in class r) B_r <=N^2 m. Hence the normalized distance arrays are bounded in a fixed finite-dimensional Euclidean box. If B_m approached m, choose a convergent subsequence of such arrays; a pointed ultralimit of complete CAT(0) targets at a marked image point realizes the limit distances (all representative distances bounded). Alternatively only the nonnegative quadrilateral inequalities need pass to the limit; equality, opposite-side equalities and connectivity still follow by passage to CAT(0) ultralimit. The limit gives a fixed choice of cube subset, whose approximating arrays in the original sequence tend to the exact unit cube distances, contradicting the uniform separation. This gives eta>0 with B_m<=(m-eta)B_1 uniformly in X and maps. No numerical eta inferred. This extends the [ET] finite-field-index construction to the modular metric class without scalar extension between ordinary and modular tensor spectra.

## 2. Sparse stochastic matrices at growing order
Write E_G(x)=N^(-1)sum G_uv d(x_u,x_v)^2 for symmetric stochastic G and V(x)=N^(-2)sum d(x_u,x_v)^2. A one-map bound gamma is V<=gamma E_G for every placement in every member of X. Reduce eta and fix eps>0 with 1<alpha=(m-eta)(1+eps)<m. Start with the uniform matrix on D vertices, D a power of two (gamma=1). Suppose a matrix on N (a power of two) has bound gamma and at most s row support. Let E=F_2^(log_2 N); new vertices Omega=E^m. A uniform linear map W->E defines a vertex from the images of each m-plane's fixed basis. Complementary planes give independent uniform vertices. For adjacent planes the two vertices are independent conditioned on the map on their intersection; each conditional fiber has N elements, and fiber weights are uniform. These claims follow by completing bases of the intersection and the two independent complementary directions; all images of independent columns are independent uniform in E.

For each ordered adjacency, biject the two corresponding fibers to define a permutation pi of Omega. Put the previous stochastic matrix on every source fiber (any fixed labeling), giving G_UV. Let P_pi=(Pi+Pi^T)/2. If a,b are the random vertices of the adjacent planes, pi^-1(b) and a are conditionally independent uniform source-fiber vertices. The inequality (u+v)^2<=(1+eps)u^2+(1+1/eps)v^2 gives
 E[d(x_a,x_b)^2] <= (1+eps)gamma E_GUV(x)+(1+1/eps) E_Ppi(x).
Average over the finite number of ordered adjacencies, and apply the uniformly strict Grassmannian bound from section 1; the complementary-pair expectation is exactly V. Normalize the weighted sum of these symmetric matrices into a symmetric stochastic matrix. Its one-map bound is
 gamma_new <= alpha gamma + B,  B=(m-eta)(1+1/eps).
Thus at step j order is D^(m^j), row support <= C_j D, gamma<=C' alpha^j with C'=1+B/(alpha-1) (solve the recurrence); C_j depends on fixed m,j but not D. This does not assume gamma_new controls two different maps.

For fixed j choose a power of two h between 2C_jD and 4C_jD (increase C_j>=1 if needed). Use symmetric arc multiplicities ceil(h G_uv/2), including diagonal arcs as one, and fill row deficits by loops. Each row before fill has sum <=h/2+C_jD<=h. New energy is >=old energy/2, so the bound is at most beta=max(1,2 C' alpha^j). Thus the small graph used below is a genuine regular symmetric multigraph of order Q=D^(m^j), degree h, not merely a stochastic kernel.

## 3. Direct one-map lazy-walk bound
For a symmetric stochastic G with one-map bound gamma>=1, put A=(I+G)/2 and S=(1/t)sum_{i=1}^t A^i, t even. Every finite probability measure in a complete CAT(0) space has a unique barycenter b minimizing sum p_j d(x_j,b)^2: the midpoint inequality makes minimizing sequences Cauchy (and the function continuous); applying the full squared convexity inequality along [b,z] and dividing by the interpolation parameter tending to zero gives the variance inequality sum p_j d(x_j,z)^2 >= sum p_j d(x_j,b)^2 + d(b,z)^2.

Define x_i^0=x_i, x_i^{g+1}=barycenter_j(A_ij;x_j^g). Let D_g=mean_i d(x_i^0,x_i^g)^2 and E_g=mean_i sum_j A_ij d(x_i^{g+1},x_j^g)^2. For a stationary walk i_0,...,i_l governed by A, condition on i_0,...,i_{l-1} and apply the variance inequality to the last point x^0_{i_l}, with test x^0_{i_0}. The mean variance term is E_0 by stationarity; repeat backwards with x^1_{i_{l-1}}, x^2_{i_{l-2}}, etc. This gives E_{A^l}(x)>=D_l+sum_{g=0}^{l-1} E_g. Sum for l=1,...,t and divide by t. Since D_0=0 and coefficients of E_g for g<t/2 are >=1/2,
 (1/t)sum_{g<t/2} D_g + (1/2)sum_{g<t/2} E_g <= E_S(x).
There exists g<t/2 with D_g+(t/2)E_g<=2E_S(x). Comparing through x_i^{g+1} and noting half the A-row is holding yields E_G(x^g)<=4E_g. The elementary three-segment squared estimate then gives
 V(x) <= 3(2D_g+V(x^g)) <= 6D_g+12gamma E_g <= max(12,48gamma/t) E_S(x).
This is a direct one-map estimate; it uses CAT(0) completeness and symmetry/stationarity, not Mendel–Naor's two-map hypothesis. It remains valid on the modular class. No assumption that an arbitrary CAT(0) target admits all expander families is made.

## 4. Uniform bounded-degree amplification, with constants
Fix j large (before D), and the small graph above, h, beta, Q. Put b=2h and t=m^j/4, an even power of two for j large. Because 2b<=16 C_jD and D can be any large power of two, take D so t(2b)^t divides Q=D^(4t): both are powers of two and for large D, t(16C_jD)^t<=D^(4t). No uniformity in j of C_j is needed. Starting with any b-regular symmetric graph G, the entries of S above are multiples of 1/[t(2b)^t]; QS is therefore integral. Replace each old vertex u by a cloud of Q ports. Partition its ports into blocks of size QS_uv. Symmetry ensures equal sizes for blocks corresponding to (u,v) and (v,u); match bijectively, with fixed points on the u=u block. Use h arcs of the small graph inside each cloud and h copies of each external matching arc (one per matched port with multiplicity h). Degree is b again; transition weights are exactly half/half. This is the balanced replacement construction, verified directly.

For a placement let y_u be the barycenter of cloud u, V0 the average squared distance of a port to its barycenter; let E_in, E_match be the normalized internal and matching energies. Since barycenters minimize, V0<=mean cloud pair variance<=beta E_in. Comparing the barycenters through a matched pair and using the port-uniform law gives E_S(y)<=3(2V0+E_match). Comparing any two ports through their barycenters gives V(x)<=3(2V0+V(y)). For old bound gamma, write g=max(12,48gamma/t). Hence
 V(x) <= (6+18g)V0+9g E_match
      <= (12+36g) beta (E_in+E_match)/2
      <= (444 beta + 1728 beta gamma/t) E_new,
where beta>=1, g<=12+48gamma/t, and E_new=(E_in+E_match)/2. This supplies explicit universal constants in the recurrence. As beta/t=O((alpha/m)^j), choose j so 1728 beta/t<=1/2, then choose D as above. Begin from one vertex with b loops and bound 1. Each iteration increases order by factor Q, retains degree b, and has bound gamma_next<=444 beta+gamma/2, so gamma<=max(1,888 beta) at every stage. This is uniform over ALL maps and all X; constants depend on fixed eta,m but not final order.

Orders Q^i are already powers of two and unbounded. To remove loops duplicate the entire graph, keeping non-loop arcs separately in each copy, replacing each old loop by a cross-copy matching arc, and add b parallel cross-copy arcs at every corresponding pair. The new graph is loopless symmetric of fixed degree 2b, power-of-two order. With copy 0 as representatives, uniform mean squared displacement to the representative is <=E_new (the added arcs alone supply that contribution); energy on the original representative graph is <=4 E_new (its non-loop arcs are contained, and loops cost zero). Thus the new pair variance is <=3(2 E_new+4gamma E_new)=(6+12gamma)E_new. Disconnected graphs cannot satisfy this bound on a target containing two distinct points: assign distinct constants to different components. Consequently the port graphs are connected. Only an unbounded sequence of powers-of-two orders is established, not every possible order. This suffices for [AR] choosing a sufficiently large final output degree at a later stage; care is required if an application demands a prescribed order.

## 5. Degree restoration and six-point shrinking: metric/energy layer
The six-point metric inequality used in [AR] 3154–3226 can be proved without a tensor assumption. For A,B,C,D,M,N write E for weighted squared lengths on AC,BC with coefficient 1/2, AM,BN with 1/4, CM,CN with 5/6, DM,DN with 1. Put U=[C,M]_(1/3), V=[C,N]_(1/3). CAT(0) convexity gives (1/2) AC^2+(1/4) AM^2 >=(3/4) AU^2+(1/6) CM^2, similarly for B,N. At midpoint O of M,N, the four residual terms CM^2+CN^2+DM^2+DN^2 >=2 CO^2+2 DO^2+MN^2 >=CD^2+MN^2. Consequently E >=(3/4)(AU^2+BV^2)+CD^2+MN^2. Busemann convexity gives UV<=MN/3. Thus (1/3)AB^2<= (25/27)[(3/4)(AU^2+BV^2)+MN^2] by weighted Cauchy–Schwarz (the coefficient is (1/3)(4/3+4/3+1/9)). Each group AC,AM,CM,DN and BC,BN,CN,DM has effective mass 31/12. Dividing by J=31/16 gives supply masses of total 4/3 per group and yields the stated demand inequality with masses 1/3 for AB and 1 for CD.

Independently check the norm-to-width reduction in [AR] 3011–3153: suppose sum p_e d_e^2<=J sum q_e d_e^2 at each modular point, p,q fixed positive edge masses. Demand widths are measured by ||v||_p=(sum v_e^2/p_e)^(1/2); supply norm analogously. For J'>J choose sqrt(J)<lambda<lambda'<sqrt(J'), rational upward grid for nonnegative demand unit vectors so sqrt(J)||v||_p<=lambda-2eps. Supply nonnegative q-ball of radius lambda has support value lambda t, t=(sum q d^2)^(1/2), attained at u_e=lambda q_e d_e/t if t>0. Finite rational epsilon-net inside that ball (existence by compactness) gives some u with value >=(lambda-eps)t; Cauchy–Schwarz for demand gives <=(lambda-2eps)t. For t=0 both zero. Clear all finite grid denominators by one integer. Thus at every spectral point some alternative supplies the demand in value, a finite uniform list with slack for t>0. This is the needed metric premise for [AR]'s template comparison, conditional on the modular comparator and template lemma. It is not yet an implementation of the signed correction selectors.

At degree D0 on n positions, mass p=1/(nD0) per old arc and energy Y^2=sum w_e^2/p. Regroup D0 lane fields by a port number per incoming/outgoing slot, preserving source order and bijective matching. The new bounded degree d0 has p'=D0 p/d0. Each concat of D0 fields costs (sum w)^2/p'<=D0 sum w^2/p'=d0 sum w^2/p, so total concat energy <=d0Y^2. Old half-fields on either incoming or outgoing side require equality with their now-concatenated local segment at a slot port. Each nontrivial ordered (u,v) tie occurs once for each side, with original field width; self ties are local. Therefore tie demand energy <=2Y^2. Port Poincare yields for each port set
 2p sum_{u,v} d(u,v)^2 <= (2p gamma_H D0/d_H) sum_{arc} d(u,v)^2
 = (2 gamma_H d0/d_H) p' sum_{arc} d(u,v)^2.
This gives exactly J=2 gamma_H d0/d_H for the tie motif, independent of selected port order D0. Choosing d0>=max(4,d_H+1) a power of two allows padding with zero-width edges (degree/port combinatorics require the exact [ET] slot layout). If the uniform-width replacement bound J'_f>J with rounding/correction losses is proved as in [AR] (not completely certified here), restoration energy coefficient is d0+2J'_f. This is independent of D0. For six-point shrink, assuming one common consistent slot layout with the two local edge lists partitioning the supply, choosing the smaller of the two retained global energies keeps at most half. For fixed J'_s<2 and sufficiently small positive delta_0, rho=J'_s/(2(1-delta_0))<1. Under the asserted rounding/slot construction this is the leading shrink coefficient. Since rho<1 and restoration factor finite, choose fixed r with rho^r(d0+2J'_f)<=1/4 before choosing sufficiently large successive degrees ending in an allowed port order. This arithmetic does not bound the high/low corrections or prove the compression theorem. Still needed: independently reconstruct [ET] slot assignment, [AR] template selectors and correction energy, repacking, size/instruction bounds, downstream acceleration and diagonal contradiction.

## 6. Bounded exact checks (not evidence for asymptotic comparison)
Python 3 standard library, exact integer/Fraction arithmetic. Enumerates four finite independent tuple components, complete Grassmannian of 2-planes in F_2^4 (small case below m>ell premise; checks combinatorial and averaged inequality only), and weighted motif on fixed-seed Euclidean and three-ray tree points.
```python
from collections import deque
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def span(cols):
    s={0}
    for c in cols: s |= {x^c for x in s}
    return frozenset(s)

# Connectivity under single-column replacement by a vector outside
# the entire present span. Prescribed columns cannot change.
def component(dim, fixed, free):
    start=tuple(free)
    seen={start}; queue=deque([start])
    while queue:
        a=queue.popleft()
        S=span((*fixed,*a))
        for j in range(len(a)):
            for c in range(1,2**dim):
                if c not in S:
                    b=a[:j]+(c,)+a[j+1:]
                    if b not in seen: seen.add(b); queue.append(b)
    expected=1
    for r in range(len(fixed),len(fixed)+len(free)):
        expected *= 2**dim-2**r
    assert len(seen)==expected
    return expected
sizes=[component(4,(),(1,2)),component(4,(1,2),(4,)),
       component(6,(1,2),(4,8)),component(6,(1,2,4,8),(16,))]

# Complete small Grassmannian; test pair-distance mean inequality
# on fixed random maps to the Euclidean plane and a three-ray tree.
P=sorted({span((a,b)) for a,b in combinations(range(1,16),2)},
         key=lambda x:tuple(sorted(x)))
assert len(P)==35
pairs={r:[] for r in (1,2)}
for i,j in product(range(len(P)),repeat=2):
    if i!=j:
        r=2-(len(P[i]&P[j]).bit_length()-1)
        pairs[r].append((i,j))
assert [len(pairs[r]) for r in (1,2)]==[630,560]
rng=Random(15021)
cases=0
for typ in ('plane','tree'):
    for _ in range(40):
        points=[(rng.randrange(3),rng.randrange(5)) for p in P]
        def dist2(i,j):
            a,b=points[i];c,d=points[j]
            if typ=='plane': return (a-c)**2+(b-d)**2
            return (b-d if a==c else b+d)**2
        B={r:Q(sum(dist2(i,j) for i,j in pairs[r]),len(pairs[r])) for r in (1,2)}
        assert B[2]<=2*B[1]; cases+=1

# Six-point metric bound, including repeated points. Exact squared
# Euclidean distances or squared distances in a three-ray tree.
motif=0
for typ in ('plane','tree'):
    for _ in range(1000):
        p=[(rng.randrange(3),rng.randrange(5)) for i in range(6)]
        def s(i,j):
            a,b=p[i];c,d=p[j]
            return (a-c)**2+(b-d)**2 if typ=='plane' else (b-d if a==c else b+d)**2
        # A,B,C,D,M,N = 0,1,2,3,4,5
        E=Q(1,2)*(s(0,2)+s(1,2))+Q(1,4)*(s(0,4)+s(1,5))+Q(5,6)*(s(2,4)+s(2,5))+s(3,4)+s(3,5)
        assert Q(1,3)*s(0,1)+s(2,3)<=E; motif+=1
print('column components',sizes,'pair counts',[len(pairs[r]) for r in (1,2)])
print('Grassmannian mean checks',cases,'six-point checks',motif)
```
Output:
```
column components [210, 12, 3360, 48] pair counts [630, 560]
Grassmannian mean checks 80 six-point checks 2000
```

## Next / status
Uniform port graph consequence now reconstructed conditional on the CAT(0) modular class and uniform cube exclusion; no need to transfer ordinary finite-field scalar comparisons. The quantitative degree-restoration metric and energy factors are independently derived, subject to the exact regrouping/selector hypotheses. Next inspect [AR] 2867–3009 digit substitution, 3011–3153 explicit template/selector width bounds and 3154–3226 common slot layouts (compare [ET] compressor.tex 344–510 and compressor-appendix.tex). Then correction-dose/repacking and the acceleration theorem, not yet the entire dimension induction. General [36] comparisons, packet law (4.108), BSD remain open. No decisive global gap proved; no decision needed from Professor James.
