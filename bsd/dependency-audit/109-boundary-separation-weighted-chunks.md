# 109 — Boundary separation and constructive weighted-chunk simulation

2026-12-26 Central. Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, latest log 3ee4260e20845db9346d025107a0c563cc9e9db2 and audit 108 (53556ca68d221c4eb60523674dfebb65c105ba94) at HEAD 3409583f565a42867d596c5287d8629c9b8d8872. Searched prior audits for Gordan, chunk weights, S-unit normalization, spectral lattice separation; no previous reconstruction of this A5 argument found. Uploaded BSD PDF SHA256 rechecked 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465, PDF pp.11–12 reference route [66,67] verified.

Source [AH] *Adelic comparison for tensors and Hodge filtrations*, Dec 11 2026, openai/math at commit 25d68c071b4859f800ddbe07a3d51f37830104d2, blob c9f3e651efefe398c041b98ee0825b394d040f81, path preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex . Lines 561–598 blocked definition and scalar rounding, 683–749 comparison and lattice separation, 846–905 A3, 1174–1301 A5 (Aboundary and Asim), 1302–1501 A6. [AR] *Arithmetic tensor geometry*, Dec 11 2026, same revision, blob 0a77d073455e0aad605714aed0fc009598b633a6, path preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex, lines 635–665 ordinary spectral comparison Proposition 3.1. URLs https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/ plus paths. These pre-Dec-19 sources are candidate manuscripts, not established baseline. Natural logarithms here, including conversion of AR base-two convention. Foundational Aplane/Asquare and blocked comparison premises remain conditional at this point.

Historical dependencies checked:
- Fili and Miner, *A generalization of Dirichlet's unit theorem*, Acta Arith. 162 (2014) 355–368, DOI 10.4064/aa162-4-3, author PDF https://math.okstate.edu/people/fili/dirichlet-aa.pdf p.2 classical S-unit theorem (not their infinite-rank extension). S finite and contains infinity. With their weighted absolute values the unit logs span the sum-zero hyperplane as a full lattice; equivalently with AH's normalized |.|_v the hyperplane has weights n_v.
- Wigderson and Zuiddam, *Asymptotic spectra: theory, applications and extensions* (2025 final), https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf , Definitions 3.20 and Thm 3.22 printed pp.38–39, duality for asymptotic preorder of a Strassen preorder. This does not justify exact comparison with no overhead for an arbitrary new relation. The ordinary tensor restriction semiring qualifies by rank bounds and exact order on integers (flattening); blocked preorder application remains conditional on the source comparison lemma.
- Bruns, *Lattice polytopes: Algebraic, geometric and combinatorial aspects*, Sedano notes, https://www.home.uni-osnabrueck.de/wbruns/brunsw/Sedano.pdf (historical 2007 notes), Gordan lemma (p.23 PDF): rational cone intersected with a lattice subgroup is finitely generated. The single-inequality version needed below is proved directly with an explicit bound.
- Scott Morrison, *Analysis 3: The Stone-Weierstrass theorem*, https://tqft.net/web/teaching/current/Analysis3/LectureNotes/12.Stone-Weierstrass.pdf (2017 course notes), Lemmas 12.6, 12.8 function-lattice criterion on compact Hausdorff spaces. The relevant approximation is reconstructed below.
Historical mathematics and candidate implications tracked separately.

## 1. A3 S-unit balancing with explicit margins (reconstructed)

Suppose contrary to Aheight that arbitrarily large m admit T0^m=E_v+Z_v at finite Sigma including all infinite/dyadic/nonintegral places, H(Z_v)<=m(H(T0)-delta), log F_v(E_v)<=m a_v, sum n_v a_v<0, F_v arch Frobenius and finite maximum norm. Approximate placements by rational positions; the movement cost on any power format is at most m times the sum of leg displacement times log dimension of the original leg. Choose this latter sum <=delta/4; then the gap after changing both H(T0) and H(Z_v) is >=m delta/2. Positive dilation to integral positions multiplies the gap and all spatial values by the same factor; translations leave them unchanged, conditional on H's stipulated laws. Denote the resulting positive gap by delta'.

Let eta=-(sum n_v a_v)/(2 sum n_v)>0. The vector b_v=-m(a_v+2eta) lies in the weighted product-formula hyperplane. Choose a lattice basis (log |u_j|_v)_v from Sigma units. Rounding real basis coefficients to nearest integers yields one unit u_m with |log|u_m|_v-b_v|<=C, C=(1/2)max_v sum_j |log|u_j|_v|, independent of m. T=u_m T0^m, tilde E=u_m E_v, tilde Z=u_m Z_v remain a decomposition, T integral outside Sigma, H scalar invariant. For m>=max(1,C/eta), log F_v(tilde E)<=-eta m. By norm multiplicativity and triangle inequality,
 log F_v(T)<=m(log F_v(T0)-a_v-2eta)+C,
 log F_v(tilde Z)<=m K0,
 K0=max(0,max_v(log F_v(T0)-a_v-2eta))+C+ln2.
Use zero constituents only at zero frequency. Choose rational 0<alpha<=min(1/2,eta/[2(eta+K0)]). For t<=alpha the mean log norm per copy of the tile is <=-eta m/2. For H, ordinary sum cost at the tile placement S is W(S)ln2, so H(tilde E)<=H(T)+W(S)ln2, H(tilde Z)<=H(T)-m delta'. For t>=alpha their mean H is <=H(T)-alpha m delta'+W(S)ln2. If W_*=1+4 times tree length, the two desired A3 gaps (100 in norm, 100W_* in value) follow for
 m >= max(1,C/eta,200/eta,(100W_*+W(S)ln2)/(alpha delta')).
These thresholds are independent of v and fit the arbitrarily-large-m counterexample subsequence. Zero products are omitted. This supplies explicit constants for normalization, not the contradiction.

## 2. Boundary values, type costs, and spectral separation

Assume A4 Asquare and its ordinary/full-modular extension premises, with fixed scaffold alphabet q, A=ln q, retained boundary mesh B, neighborhood U of H|_B, N=2A+H(T)>2. Let k_J be the number of tile origins. For integral offset coordinates with spans d_x,d_y and J>=max(d_x,d_y), k_J=(J+1-d_x)(J+1-d_y) exactly in the unshifted grid (each axis separately). In particular k_J/J²->1. If placements use a common shifted cell as in A4, the same asymptotic with O(J) discrepancy follows by discarding at most the outermost rows/columns. The formal hidden list remains separate from B even at coincident physical locations.

In R=G_J^m0 C^J there are a=m0 k_J tiles. A chunk of length l has count i of Z_v among l positions in each tile; type sum consists of binom(l,i) local-relabelled products with same p value. Thus from the ordinary sum bound at the tile of width <=W_*/J,
 p(type)<=((l-i)H(E_v)+i H(Z_v)+l e_x+W_* ln binom(l,i))/J.
The formula is an upper bound, not a claim that ordinary addition preserves equality; zero terms omitted. As in 108 the average e_x<=1 for the chosen common extension p. For product of closures of chunks of total length L and total nonnegative weight, the total Z fraction is >=alpha over all aL occurrences; the mean reference value <=H(T)-100W_* by §1. Summing the type bounds over the tiles, using ln binom<=l ln2 and e_x independent of the chunk weights, and adding scaffold and boundary gives
 p(product closures)/(JL)
 <=p(C)+m0[2A+1+(k_J/J²)(H(T)-100W_*+1+W_*ln2)].
Contraction cannot increase this value. Since W_*>=1, the bracket tends to at most N-97; in particular <N-10 for all sufficiently large J, uniformly over L, chunk counts, v, and the extensions satisfying the uniform A4 conditions. This deals with mixed-sign chunks before summing their weights; one cannot require every chunk individually to have nonnegative weight.

For an arbitrary ordinary boundary functional p of fixed width W(B)>0, first contract hidden points independently of the C factor. Only scaffold endpoint labels have nontrivial boundary legs: at most two incidences per grid line and two directions, <=4(J+1). Their total log dimension <=4(J+1)A per copy of G_J. The remaining tensor rank is bounded by the product of these boundary dimensions (coordinate expansion). The C factor contributes exactly JLp(C) before applying any final boundary maps, which only decrease values. Thus p(product closures)/(JL)<=p(C)+m0*8W(B)A for J>=1. One may use M=max(N+1,8W(B)A+1) as the source constant, independent of C,D,Y,m0,J,L. This argument uses the actual separate hidden/boundary map restriction, not an arbitrary operation jointly contracting C with hidden points.

Spectral approximation: on the compact ordinary spectrum on B, let p=w ln phi, w=W(B)>0. Functions (p(U1)-p(U2))/m for nonzero tensors and m positive integers form a rational vector space (combine denominators by products and powers), separate distinct spectral points, include all rational multiples of w ln2 via powers of the integer direct sum of two units, and their uniform closure is a real vector space containing constants. To show lattice closure, give two functions a common denominator and common subtraction Q, so f=(p(U)-p(Q))/m, g=(p(V)-p(Q))/m. For integer k>=1 take (p(U^k direct-sum V^k)-p(Q^k))/(km). Exact spectral direct-sum addition gives max(f,g) <= this <= max(f,g)+w ln2/(km), uniformly. Negation gives min. Hence classical real lattice Stone-Weierstrass applies. This argument is valid for the ordinary spectrum, without implicitly assuming every ordinary point is modular.

Let cutoff chi=1 at H|_B and 0 outside U, continuous and valued in [0,1]; exists by compact Hausdorff normality. Interpolate f_D between -1 and N-2, f_Y between M+1 and N-5, with weight chi on the latter values. Choose both approximations with uniform error <1/4. Write (p(D)-p(C))/m0, (p(Y)-p(C))/m0 by clearing denominators then multiplying numerators by the other's subtracted tensor. Integral scalar representatives do not change spectral values. Explicitly take common denominator m0, represent differences A1-B1,A2-B2, then C=B1 B2,D=A1 B2,Y=A2 B1. At reference H(D)-H(Y)> (5/2)m0, everywhere f_D approximation <N-1, f_Y approximation >N-10; outside U first <0 and second >M. With the two bounds above, the product closures have p strictly below Y^(JL) at every ordinary point. Inside U every modular full extension has p(G_J)>=(N-1)J; outside U the C contribution suffices by nonnegativity. A collapsed boundary gives D^J log value zero, while R nonzero of nonnegative value. Hence D^J preceq R follows **conditional on AH Acomparison**. No claim that the underlying modular preorder has been reconstructed anew.

## 3. Constructive one-inequality integer monoid (new, quantifies Gordan)

Let a finite list of chunk-closure types have lengths l_j>=1 and rational weights as in A5. Clear denominators to integer weights w_j, r types. Consider monoid M_w={c in N^r: sum c_j w_j>=0}. Put P=max(0,max w_j) and Q=max(1,max(-w_j)). If P=0, only zero-weight singleton types may occur. Otherwise every c is a sum of vectors in M_w with total multiplicity <=P+Q. Proof: treat c as a multiset of labelled weights; append exactly its total integer weight many copies of weight -1 (slack). The enlarged multiset sums to zero. Remove weight-zero singletons. Any nonempty remaining zero-sum multiset of nonzero integers in [-Q,P] can be ordered greedily: start with positive, whenever partial sum positive take negative next, and whenever negative take positive next; an opposite sign exists since remaining total is the negative of the current sum. If sum returns zero, stop. All partial sums belong to [1-Q,P], including zero. A repeated partial sum must occur within P+Q steps, yielding a nonempty zero-sum consecutive submultiset of length <=P+Q. Remove it and repeat on the rest (including unused prefix); each removed block has at least one original positive weight, since slack alone cannot sum to zero. On deleting slack from that block its weight is nonnegative. This partitions all original labelled occurrences, never splits an individual chunk, and proves the claim. There are at most binom(r+P+Q,r)-1 nonzero possible generators. For weights (+P,-Q) with gcd(P,Q)=1, the vector (Q,P) has total zero and no proper nonzero admissible decomposition: each component of a decomposition must itself have zero total, hence proportional to (Q,P). Thus the bound P+Q is sharp in general.

In the actual chunk list if alpha=c/d is reduced rational, a=m0 k_J, and max chunk length b fixed, integers w_j=d sum tile counts -c a l_j. Thus P<= (d-c)ab and Q<=max(1,cab), giving generator length <=b(P+Q) in original power positions, and <=d a b² when a,b,c are positive integers. The count/type bounds may grow with J and b, but both are fixed before n in A6. If a closure is zero, the whole product is zero and can be represented by no terms, so restrict to nonzero types.

### Simulation using only weaker established asymptotic duality

For any generator g with total length L_g, closure product X_g nonzero has phi(X_g)<phi(Y^(J L_g)) at every ordinary spectral point, by §2. Wigderson–Zuiddam 3.22 gives asymptotic restriction under exact tensor restriction: for j->infinity X_g^j is a restriction of exp(o(j)) direct copies of (Y^(J L_g))^j. The stronger bounded constant for every j asserted by AR Prop 3.1 is unnecessary for this batching step. Choose for each generator a fixed positive integer j_g with copy count m_g>=1 and ln(m_g)/(j_g L_g)<=epsilon/2. Group generator occurrences into batches of j_g, and at most j_g-1 remainder occurrences of each. Each direct-copy restriction expands into m_g separate terms from the corresponding power of Y by restricting to each block of its direct sum. A bounded remainder can be exactly formed by a finite sum of restrictions from the nonzero input (extract a nonzero coordinate and expand the target in elementary tensors). Taking products over batches gives <=C_epsilon exp(epsilon L/2) terms, with constants depending only on finite generator list and selected batches. Reindexing chunks uses only local permutations. Each final block is a union of whole chunks, bounded by max_g j_g L_g times any dimension conversion factor, hence coarsens every preexisting seed contained in a chunk. Maps are selected from a fixed finite list of K-matrices, up to permutations/orderings on bounded blocks. Clear their fixed denominators to positive integer B0; each product scalar has denominator dividing B0^O(L), and all archimedean magnitudes <=exp(O(L)), since number of blocks <=L and constants are fixed. Dyadic final rounding is deferred to A6 as stipulated. This proves the source Asim conclusion from ordinary asymptotic duality and §2, without requiring the stronger exact uniform-copy theorem or unbounded block regrouping.

## 4. Chunk-independent small-norm tail, sharpened finite bound

All choices of full expansion of R^n are indexed by individual E/Z decisions at K=a n tiles. Total chunk weight over a partition is exactly total #Z-alpha K, whether individual chunks have positive or negative weights. Expansion of a product of type sums therefore gives precisely the same polynomial sum of unrestricted choices with that total threshold. This is an algebraic grouping identity, even if distinct terms happen to coincide; not a probabilistic independence assumption.

For #Z<alpha K, A3 norm bound gives each product log norm <=-100K, before scaffold and C factors. There are at most sum_{i<=floor(alpha K)} binom(K,i) such choices. For 0<alpha<=1/2, from the binomial probability sum <=1 each included word has probability >=alpha^floor(alpha K)*(1-alpha)^(K-floor(alpha K)) under Bernoulli alpha; hence log count <=K h(alpha), h=-alpha ln alpha-(1-alpha)ln(1-alpha)<=ln2 (using floor decreases the bound). At finite places the ultrametric means no count factor is needed. At infinity a shared q-label has Frobenius sqrt(q), and #scaffold labels per G_J is O(J^1.5), uniformly finite J. Thus
 log F_v(F_small) <= K(-100+h(alpha)) + O(m0 n J^1.5 A) + Jn log F_v(C),
 with h(alpha) replacable by zero at finite places, where scaffold max norm is one. Constants fixed before n, finite Sigma uniform; since k_J/J²->1 and m0>=1, for all sufficiently large J this is <=-10J²n. Also R integral outside Sigma; individual E,Z need not be integral outside Sigma and that is not used. No loss in sign when local sums are regrouped. This reconstructs the terminal A5 estimate, with explicit entropy refinement.

## 5. Exact finite evidence (Python 3, no external targets)

The monoid test constructs explicit decompositions by the partial-sum algorithm; the tightness test covers coprime signs, the tail test checks the rational binomial inequality without logarithms, and the tile test enumerates small offset sets.

```python
from itertools import product
from fractions import Fraction as Q
from math import comb,gcd

def split(w,c):
    # Add -1 slack to make zero sum. Remove zero singletons.
    items=[(i,w[i]) for i,n in enumerate(c) for _ in range(n)]
    slack=sum(v for _,v in items)
    assert slack>=0
    items += [(-1,-1)]*slack
    out=[]
    zeros=[i for i,v in items if v==0]
    out += [tuple(int(j==i) for j in range(len(w))) for i in zeros]
    items=[(i,v) for i,v in items if v]
    P=max([v for _,v in items if v>0]+[0])
    N=max([-v for _,v in items if v<0]+[1])
    while items:
        # Arrange by opposite sign to cumulative sum until a repeat.
        seq=[]; seen={0:0}; s=0
        while True:
            j=next(j for j,(_,v) in enumerate(items)
                   if (v>0 if s<=0 else v<0))
            x=items.pop(j); seq.append(x);s+=x[1]
            if s in seen:
                k=seen[s]; block=seq[k:];items+=seq[:k]
                assert len(block)<=P+N and sum(v for _,v in block)==0
                g=tuple(sum(i==j for i,_ in block) for j in range(len(w)))
                assert any(g) and sum(a*b for a,b in zip(g,w))>=0
                out.append(g);break
            seen[s]=len(seq)
    assert tuple(sum(g[i] for g in out) for i in range(len(w)))==c
    return out

mon=0
for w in product(range(-3,4),repeat=3):
    for c in product(range(5),repeat=3):
        if sum(a*b for a,b in zip(w,c))<0:continue
        gs=split(w,c);bound=max(1,max(w)+max(1,-min(w)))
        assert all(sum(g)<=bound for g in gs)
        mon+=1

tight=0
for p,q in product(range(1,15),repeat=2):
    if gcd(p,q)!=1:continue
    assert split((p,-q),(q,p))==[(q,p)]
    tight+=1

tails=0
for n in range(1,61):
    for b in range(2,13):
        for a in range(1,b//2+1):
            t=Q(a,b); k=n*a//b
            count=sum(comb(n,j) for j in range(k+1))
            assert count*t**k*(1-t)**(n-k)<=1
            tails+=1

# Tile counts of integral offset sets containing the origin.
tiles=0
for x,y in product(range(-4,5),repeat=2):
    for u,v in product(range(-2,3),repeat=2):
        S=[(0,0),(x,y),(u,v)]
        dx=max(a for a,b in S)-min(a for a,b in S)
        dy=max(b for a,b in S)-min(b for a,b in S)
        for J in (8,12):
            count=sum(all(0<=i+a<=J and 0<=j+b<=J for a,b in S)
                      for i,j in product(range(J+1),repeat=2))
            assert count==(J+1-dx)*(J+1-dy)
            tiles+=1
print(mon,tight,tails,tiles)
```

Output: 23015 127 2160 4050. All 29,352 exact cases passed; zero rounding. Tests concern ordinary rational/integer algebra only, not the existence of a spectral plane. No Lean kernel run.

## Status and next obligation

Reconstructed A3 normalization and A5 boundary separation, closure simulation and tail error, conditional on Aplane/Asquare and blocked comparison; proved explicit generator bound with sharp two-weight example, using a weaker classical ordinary asymptotic comparison premise than the source. Next: A6 randomized integral lattice lift, mean-zero second moment, seed preservation and trace/CRT/dyadic errors (1302–1501), with explicit order of constants. Aheight, AR seed, SA, ERH and BSD remain independently unestablished. No decisive global gap proved.
