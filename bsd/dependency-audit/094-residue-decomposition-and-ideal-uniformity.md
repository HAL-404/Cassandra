# 094 — Independent residue coordinates, triangular lattice uniformity and prime hypotheses

Date 2026-12-26 (America/Chicago). Continuation of audit 093. Private pure-mathematics research only; no historical baseline modification.

## Sources and status

Read RESEARCH_CHARTER.md 69cd9bb0086b34a0db82e7916852ed943cd0dada, log b26cda1d6a74d78cb41a396653d7523e9d91a683, audit 093 7f9173de6275ac6482924a311c5419672a348649. Rehashed uploaded BSD manuscript (SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465), extracted PDF pp.49–51: its ultrapower and rank/degree/local-length separation are still distinct from the comparator's finite probability and cone construction.

Pinned candidate [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/Lib/Probability/Independent.lean c97211b21d140e1ab25482633c3fb76e1ed9d44d, 85–90, 338–372 (located missing exists_mk_eq).
- src/Lib/Probability/LatticeBox.lean b592bced6d54e86625282e6a1fa24ebe366fb494, 137–184 (uniform_comp_pair).
- src/New/Lift/Residue/Supermodular.lean 4c99e88b87d444897b81d45577039c2e79a91a8f, 44–90, 149–195, 215–257.
- src/New/Lift/Residue/BoxPair.lean 30f5b6ac2d9f5a39088bbdc9fb7f6a951aad8f13, 61–107, 120–142, 151–183.
- src/New/Lift/Residue/Main.lean (blob 2953a8dfb5ec6aaa11c00f86029feddb42cef5b2), 85–104, 124–141, 171–216, 227–300, 307–412.
- src/New/Lift/FullNorm/Criterion.lean 0e558477321e860e069db737a55a015d5bcf0c97, 12–26, 43–93, 97–111. This consumer explicitly distinguishes unramified degree-one primes from rational-integer inputs.

Pre-cutoff literature separately checked: MIT 18.785, Fall 2019, [Lecture 3 (11 Sept. 2019)](https://math.mit.edu/classes/18.785/2019fa/LectureNotes3.pdf), Cor.3.17 and valuation rules pp.5–6, Cor.3.21 (finite approximation), Cor.3.22 (quotient ideals principal), Thm.3.26 (two generators), pp.6–7. MIT 18.785, Fall 2015, [Lecture 5](https://math.mit.edu/classes/18.785/2015fa/LectureNotes5.pdf), Def.5.2 ramification/residue degrees and examples in Z[i]. These are dated background, not proof of the newer candidate.

## 1. Independent coordinate lemma (proved)

Let G be an abelian group, A,B subgroups, H=A∩B and S=A+B; assume G/H finite. Define the two coset maps on G/H. The image of z↦(z+A,z+B) in G/A × G/B is precisely pairs with equal image in G/S. Indeed if x+A,y+B agree mod S, write y-x=a+b with a∈A,b∈B. Then z=x+a=y-b has both prescribed residues. Two such z differ by H. Thus G/H is in bijection with this fibre product.

The map G/A→G/S has fibres of cardinal h=[S:A]=[B:H]. Choose one enumeration of each fibre by a common h-element set T and denote its label by r. Then c↦(c mod S,r(c)) bijects G/A with (G/S)×T. The map
  z+H ↦ (r(z+A),z+B)
bijects G/H with T×G/B: given label u and coset b, first find the unique A-coset above b mod S with label u, then use the fibre-product bijection. For any random Z uniform on G/H, U=r(Z+A) is therefore uniform independent of Z+B, and the pair (Z+S,U) has exactly the same pointwise level sets as Z+A. No extra random bits need be appended. This proves Independent.exists_mk_eq under the actual finite-uniform premise. The enumeration need not be additive (e.g. the quotient Z/4→Z/2 has no group-homomorphic section). Thus one may not infer a splitting of G/A as groups.

Robustness: for any law P on G/H with TV distance δ from uniform (TV = half the l1 distance), the pushed law of (U,Z+B) is exactly δ from uniform on T×G/B since a bijection preserves TV. Each marginal is at most δ from uniform; distance to the product of the actual marginals is at most 3δ by triangle and the product TV bound. But this does not automatically extend the candidate cone inequalities: one would need a quantitative continuity bound in their particular geometry. Exact uniformity of the separate margins is insufficient. Example G=Z/4, A=0, B=2Z/4, Z uniform on {0,3}. Z+S (parity) and the natural label floor(Z/2) are both fair bits, but are perfectly correlated. No claim of independence from uniform margins alone.

Supermodular 77–90 now follows conditional on its geometric laws: write K=Z+S and E=Z+B, identify info(Z+A) with info(K,U), K factors through E and U is independent of E. Apply the source cone bound to info(K) and U using the opposite-info cap for (U,E). Then φ(A)+φ(B)<=φ(S)+m, equivalently d(S)<=d(A)+d(B), d(L)=m−φ(L). The set-theoretic argument alone does not prove reduced cone additivity or the opposite-info identity.

## 2. Triangular quotient uniformity (proved, including general ring case)

Let V,W take values in finite-rank free abelian lattices L,M; let F:L⊕M→D be an additive surjection. Write F(x,y)=f(x)+g(y), H=g(M)⊂D. Suppose V mod aL is uniform, W mod bM is uniform conditional on the full V, and:
(i) F(0,b y)=0 for every y; (ii) for every x there exists y with F(a x,y)=0.
Then g(W) is uniform on H conditional on V, since g factors through M/bM onto H. The map f mod H is onto D/H and kills aL by (ii), so f(V) mod H is uniform. Thus D is finite (both H and D/H are finite); conditioning on V, the distribution of f(V)+g(W) is uniform on f(V)+H. For d∈D, its probability equals Pr(f(V)+H=d+H)/|H|=1/(|D/H||H|)=1/|D|. This proves LatticeBox.uniform_comp_pair, and applies even when V,W themselves are not uniform on fixed box representatives.

Approximate version: if TV of V mod aL from uniform is ≤δ1 and the average over V of TV of W mod bM conditional law from uniform is ≤δ2, then TV of F(V,W) from uniform is ≤δ1+δ2. Replace conditional laws by uniform on H (pushforward contracts TV), incurring ≤δ2; then replace the coset law on D/H by uniform, incurring ≤δ1. This is a probability bound only. Full conditional independence cannot be dropped: take L=M=Z, a=b=2, D=Z/2, F(x,y)=x+y mod 2, and V=W a fair bit. Both marginal residues are uniform and both kernel conditions hold but F is constant.

Apply in any commutative ring R free of finite rank over Z, with q positive integer, Q_j=q^j R, I an ideal containing q, X uniform mod q^6, Y uniform mod q^4 independent of X (the source box property 92–107). For far intersection L_f=L(Q_7,q^3)∩L(Q_6,0), (q^6 x,-q^3 x) and (0,q^4 y) are in L_f because q∈I and q^6 x+q^3(-q^3 x)=0. Hence X,Y uniform modulo L_f. For near intersection L_n=L(Q_6,ϖ)∩L(K,0) with K=q^3 I, q^4∈K, swap X,Y. Then (-ϖ q^4 y,q^4 y) and (q^6 x,0) belong to L_n. The triangular criterion applies with swapped moduli; arbitrary multiplication by ϖ does not require principal I. These are precisely the missing uniformity claims in Supermodular 174–194. They also prove the far box uniformity in BoxPair 121–132 without assuming that addition of random representatives yields a rectangular fundamental region.

By audit 093's elementary sum identity, L(Q_7,q^3)+L(Q_6,0)=L(K,0), since Q_6⊆q^3 I. Next L(Q_6,ϖ)+L(K,0)=L(J,0), J=(q^3,ϖ)I. For ring maps π,ρ with kernels I,J, the associated sheared class maps are surjective (choose y of the required residue, choose x by subtraction from any representative of the first class). Uniformity descends from each intersection, hence these two components are independent uniform. Combining two conditional cone deficit inequalities gives a bound by the three original deficits. Replacing each joint pairing φ(U,πY) by its lower bound φ(U)+φ(πY) requires the source red_info_pair and cone superadditivity; these remain named premises. This reconstructs the number-field lattice part without assuming a PID.

## 3. One generator simultaneously modulo all powers (proved), and exact prime restriction

Let R be Dedekind, nonzero x∈I⊆R. For each prime P dividing (x), set e_P=v_P(I), so 0<=e_P<=v_P(x). Pick a_P∈P^e_P minus P^(e_P+1); such an element exists since consecutive powers are strictly nested by unique factorization. By CRT for the distinct prime powers P^(e_P+1), choose ϖ congruent to a_P modulo each P^(e_P+1). Then v_P(ϖ)=e_P at all P dividing (x); away from those primes v_P(I)=0, so ϖ∈I. For each k>=1, the valuation of (x^k,ϖ) is min(k v_P(x),v_P(ϖ))=e_P for P dividing (x), and 0 otherwise. Thus (x^k,ϖ)=I simultaneously for every k>=1. If x is a unit, I=R and choose ϖ=1. No dependence of ϖ on k, no principal-ideal assumption on I. This alternative proof of Main 88–104 uses the standard dated Dedekind valuation rules and CRT rather than Nakayama. It justifies holding the coordinate multiplication bound and house of ϖ fixed as q grows.

For integer ring R of a number field and prime P|p, the existence of unital ring maps π_j:R→Z/p^j with kernel P^j for all j is equivalent to e(P/p)=f(P/p)=1. Every such ring map is onto, since its image contains 1 and all integer residues. Necessity: j=1 gives R/P=F_p, hence f=1. If e>=2, p∈P², contradicting π_2(p)=p nonzero mod p². Sufficiency: v_P(n)=v_p(n) for nonzero rational integers n (because P∩Z=(p), e=1), so the natural integer map Z/p^j→R/P^j is injective. Also |R/P^j|=p^j when f=1, since consecutive factors P^i/P^(i+1) are 1-dimensional over R/P (localize at P, a DVR, and use that the factors are annihilated by P). Thus this map is an isomorphism; its inverse composed with quotient provides compatible π_j. This is a genuine restriction for R=O_F, not a disproof: Criterion explicitly assumes unramified degree one for number-field inputs. For R=Z and q=(p), π_j always exist, even when the prime of the larger F above p is ramified, since the assumption concerns R. Do not extrapolate to all primes of O_F.

## 4. Residue induction quantifier and error check (conditional)

In Main 237–265, independent noise (X,Y) and V factor through independent jointly uniform refinements B,G. If πY is uniform, the map B→πY is balanced (equal fibre sizes), so choose fibre labels g with b↦(πY(b),g(b)) bijective. With ρV uniform independent of B, translating first coordinate by ρX(b) preserves the joint uniform law; regroup to ((ρ(V+X),πY),g(B)). This finite-coordinate bijection proves the probabilistic premise of the blind bound. It requires the source definition of Independent via uniform refinements, not arbitrary probability variables without such a finite uniform representation.

Let N=profileNorm(a,c). Conditional on the cone norm, cancellation and distance laws in Main 267–300, the two distances to the intermediate lifted noise point are bounded by sqrt(2(ε+ηN)) and sqrt(2ε). Hence d² between target reduced points is at most (sqrt(2(ε+ηN))+sqrt(2ε))² <=4(2ε+ηN). The sharper bound retains the exact difference between these two terms; no negative radius is used. The source's schedule k→∞ uses q=p^k, i=k^21, η=k^-168 and χ=0, with ε=3/k. Its far/near box conditions hold eventually because the fixed V, fixed ϖ multiplication and fixed house bounds are eventually less than q. BoxPair 157–183 has the quantifier order eventually k, for every box pair, for every u; the independent noise T in the first coordinate stays independent of (V+uY,Y) for all u, so a fixed-u limit is not substituted. The claimed full-norm chain-rule dependency remains conditional. Then d²<=4(6+N)/k for a fixed d independent of k, whence d=0. The base r=0 has zero profile and singleton residue. Adding a period increments the count by exactly its interval indicator, preserving 0/1 interlacing, so arbitrary finite period stacks fit the induction. This checks the arithmetic/quantifier skeleton, not the geometry or the manuscript's model.

## 5. Exact executable checks

Python 3, standard library only; executed the following. Cyclic examples test the independent label map for all pairs m,n from 1..48. Gaussian integer experiments use reduced exponents (q=2, a=b=2, far modulus q^3, shear q; intermediate K=qI with I=(1+i)), not full HasScales. They test uniformity with and without carries depending on X and Y. Split p=5 tests the exact residue map and its kernel P^j for P=(2-i); p=3 inert and p=2 ramified obstructions checked by absence of roots of x²+1 modulo 3 and 4 respectively.

```python
from itertools import product
from math import gcd,lcm
from collections import Counter
pairs=checks=0
for m,n in product(range(1,49),repeat=2):
    g=gcd(m,n); L=lcm(m,n)
    C=Counter(((z%m)//g,z%n) for z in range(L))
    assert len(C)==(m//g)*n==L and set(C.values())=={1}
    assert len({(z%g,(z%m)//g) for z in range(L)})==m
    pairs+=1; checks+=L
print(pairs,checks)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def mod(x,n):return tuple(a%n for a in x)
def par(x):return sum(x)%2
def kmod(x):return (*mod(x,2),(x[0]//2+x[1]//2)%2)
for carry in (False,True):
    F=Counter(); N=Counter()
    for a,b,c,d in product(range(4),repeat=4):
        x=(a,b) if not carry else (a+4*(a-b),b+4*(a+b))
        y=(c,d) if not carry else (c+4*(a-c),d+4*(b+d))
        F[(mod(add(x,mul((2,0),y)),8),mod(x,4),par(y))]+=1
        N[(kmod(x),mod(add(x,mul((1,1),y)),4),par(y))]+=1
    assert len(F)==256 and set(F.values())=={1}
    assert len(N)==64 and set(N.values())=={4}
    print('gaussian',carry,len(F),len(N),set(N.values()))
for j in (1,2,3):
    n=5**j
    roots=[a for a in range(n) if (a*a+1)%n==0 and a%5==2]
    assert len(roots)==1
    root=roots[0]; g=(1,0)
    for _ in range(j):g=mul(g,(2,-1))
    bins=Counter()
    for a,b in product(range(n),repeat=2):
        residue=(a+root*b)%n
        norm=g[0]**2+g[1]**2
        divisible=(a*g[0]+b*g[1])%norm==0 and (b*g[0]-a*g[1])%norm==0
        assert (residue==0)==divisible
        bins[residue]+=1
    assert len(bins)==n and set(bins.values())=={n}
    print('split',j,root,n,n*n)
for n in (3,4):
    assert not any((a*a+1)%n==0 for a in range(n))
    print('no root',n)
```

Output:
```
2304 1005484
gaussian False 256 64 {4}
gaussian True 256 64 {4}
split 1 2 5 25
split 2 7 25 625
split 3 57 125 15625
no root 3
no root 4
```

1,005,484 cyclic joint-class enumerations, 512 Gaussian pairs (two carry variants), 16,275 split-prime kernel comparisons. Zero numerical rounding error. Gaussian K-key is a complete coset invariant because differences must have even components and the sum of their halves even. Integer coordinates represent the quotient lattice exactly, not complex floating-point approximations.

## Remaining / next

Independently established coset decomposition, triangular uniformity (and TV variants), simultaneous Dedekind generator, and the exact e=f=1 restriction. Residue Main is a conditional reconstruction, with full-norm chain rule, reduced-cone cancellation and opposite-info identities still dependent on prior source laws; Lean/lake unavailable here. Next audit WittVanishing/DigitHeight/OneMoreDigit (positive-height case), locate its consumer bound and verify whether χ*l and full-norm schedules hold jointly; then Criterion's vector test and PadicIntPoint kernel dependency. No verified bridge to the BSD manuscript, non-tree seed, ERH or full BSD; no decisive global disproof established.
