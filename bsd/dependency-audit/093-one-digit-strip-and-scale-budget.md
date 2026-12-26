# 093 — One-digit strip saturation, hub error and narrow-pencil reduction

Date 2026-12-26 (America/Chicago). Continuation of 092; private pure-mathematics track. No change to historical baseline or claim of BSD verification.

## Provenance and scope

Read charter 69cd9bb0086b34a0db82e7916852ed943cd0dada, log 459cb7c54b985189fc47f99d07088e3e702ceab5, audit 092 810ca7d1b8ee88477a563ac547b4ee36ce20bcba. Rehashed uploaded BSD manuscript SHA-256 3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465; extracted its text (including the shear and ultrapower discussions). The following comparator uses a different filtration construction; no identification with the manuscript's rank, legal coding or reduction model is established.

Candidate source pinned to [lsernau/abc-lean 6b1a33c1a32933e35fb9584b09ac00f74f4eea16](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16):
- src/New/Lift/Residue/OneDigit.lean 6a9693fa489eadb946bbcd5022abd25f6e049d71, lines 81–155, 170–225, 292–325, 346–385, 397–458, 472–480.
- src/New/ModP/DigitProfile/Integral.lean edf5ef17cf4bec98a32853856f97c02a4da4e71a, lines 109–123 (found missing period mass identity).
- src/New/Lift/Pencil/Pairs.lean 65a74ee104906d330bb08ae7adb34403f803c31c, lines 32–81 (local gain).
- src/New/Lift/FullNorm/Shear.lean 5d3f581d4bc9eca20ba5517ae138eb36fcee2539, lines 81–95, 135–246, 258–297.
- src/New/Lift/Residue/Supermodular.lean 4c99e88b87d444897b81d45577039c2e79a91a8f, lines 44–90 and 102–137.

Independent pre-cutoff reference: T. H. Chan & R. W. Yeung, *On a Relation Between Information Inequalities and Group Theory*, IEEE Trans. Inf. Theory 48(7) (July 2002), 1992–1995, DOI 10.1109/TIT.2002.1013138, [University of Adelaide archive](https://digital.library.adelaide.edu.au/items/6111c2c1-b167-4183-a739-358e89da1b84), [MIT-hosted article](https://www.mit.edu/~6.454/www_fall_2002/dslun/chan_yeung.pdf), §III, Theorem 3.1 and equations (1)–(4) checked: joint cosets of uniform finite group elements have uniform distribution on their attainable tuples, entropy log(index of intersection). It does not establish the candidate cone pairing inequality.

## 1. Independently proved: exact one-digit strip budget

Let p>1, l>0, Unit coordinate, a,c be period profiles of r+1 and r intervals (v,pv], v>0, as in IsOneDigitExtension. At each mu>0 they are initial strings of 1s followed by 0s, and interlace: c_k<=a_k and a_{k+1}<=c_k. If A(mu),C(mu) count their ones, then C<=A<=C+1 (including C=0). Therefore G(mu)=sum_k(a_k-c_k) is 0 or 1. The gap condition implies G vanishes off (l,pl]. For each period its log-measure is log p. By finite summation, integral G(mu)dmu/mu=(r+1-r)log p=log p, the whole strip's log-measure. Nonnegative 1-G has integral zero on the strip, so G=1 there almost everywhere. Since mu bounded away from zero this holds also Lebesgue-a.e. This uses neither uniform box distributions nor a cone theorem.

Consequently the integrated gap D=int G dmu is exactly (p-1)l. With g(s)=int min(s,mu) G(mu)dmu/mu for s>=0, splitting the integral gives
- 0<=s<=l: g(s)=s log p;
- l<=s<=pl: g(s)=s-l+s log(pl/s);
- s>=pl: g(s)=D.

The candidate's orbit degree bound Delta is described as D; even if only Delta<=D is used (as supplied by orbitDegreeBound_le_gapWeight at pl), the following upper loss estimates hold. For 0<theta<=p-1 set t=l/(1+theta), s=pt. Then l<=s<pl, and
D-g(pt)=pt(theta-log(1+theta)).
Since theta-log(1+theta)=int_0^theta x/(1+x) dx, it lies between theta^2/[2(1+theta)] and theta^2/2. Thus the bound in OneDigit 117–155 can, for this hub regime, be improved from pt(r+1)theta^2 to pt theta^2/2; independent of r. This is exact apart from the displayed elementary inequality. It does not assert a Lean theorem replacement.

In the count at OneDigit 421–458, for normalized meeting error epsilon>=0, division by l-t>0 gives
L=(D+l epsilon-g(pt))/(l-t)=p[1-log(1+theta)/theta]+epsilon(1+1/theta)
<=p theta/2+epsilon(1+1/theta).
At theta=1/i, p>=2, i>=1: L<=p/(2i)+(i+1)epsilon. If theta is chosen independently of i, and epsilon>0 with sqrt(2epsilon/p)<=p-1, choose theta=sqrt(2epsilon/p) to obtain L<=sqrt(2p epsilon)+epsilon. All weights still lie within the source condition bound pt<=pl. For epsilon=0 take theta down to zero; do not divide by zero. For fixed epsilon>0 the expression diverges as theta->0, so a small hub gap alone does not guarantee a small local error.

## 2. Independently checked explicit error and limit schedule

Write N=profileNorm(a,c)<=B^2, B>=10, i>=1, p<=B, eta<=i^-8, chi*l<=i^-18, q=p^B and 2i^8<=q. Retain the entire (slightly conservative) e from OneDigit 372–374:
e=N^2/(2i^2)+i^6 eta N+B^7/i^2+B^8/i^2
  +chi*l*4(i^6+B+1)^2 log(4q^3)(i^2 N+B^4)^2.
Use i^6+B+1<=(B+2)i^6<=2B i^6, log(4q^3)<=4+3Bp<=4B^2, i^2N+B^4<=2B^4 i^2. The height term is <=256 B^12/i^2. The four remaining terms sum to <= B^12/i^2, since dividing by B^12 bounds their sum by 1/(2B^8)+1/B^10+1/B^5+1/B^4<1. Hence e<=257 B^12/i^2<=B^15/i^2, already sharper than B^19/i^2 (source bound). This is conditional on all the stated scale inputs; it is not an independent proof of existence of cheap lifts.

At fixed B, i cannot tend to infinity (2i^8<=p^B). A consistent numerical cofinal schedule for fixed prime p, r, rank is B->infinity through integers, i=B^16, with eta<=B^-128 and chi*l<=B^-288, eventually 2B^128<=p^B. The latter follows from log B/B->0. Under these assumptions the source error B^20/i does NOT vanish, but the reconstructed e bound and exact hub give L<=p/(2B^16)+(B^16+1)B^-17 ->0. If using the original source bounds unmodified choose i=B^21 instead, eta<=B^-168, chi*l<=B^-378; 2B^168<=p^B eventually and B^20/i=1/B. These schedules only demonstrate consistency of numerical requirements: upstream constructions must actually supply eta, chi*l and full-norm/box data along the schedule. No passage to an internal manuscript model is inferred.

## 3. Narrow-pencil closure (conditional reconstruction)

Use Shear 135–246 with gaps in [l,pt], 0<t<l, alpha=mass(a), gamma=mass(c). Its hub gains at least Delta since min(pt,mu)=mu on the gap; linear weights l gain l alpha because min(l,mu)=l there. The pair (V+U,V) is uniform modulo p^m when (V,U) is: the change of coordinates is invertible over any ring (inverse U=(V+U)-V). This verifies the independence premise for the cap; the reduced cone pairing property still depends on the source's opposite-information and addition laws.

Let v be the reduced fibre at residue 1. The local count with zero meeting/hub defect gives <v,z(V+U)> >= alpha. The cap implies <v,z(V)> <= gamma. The condition at residue 0, with weight x=pt z(V), gives pt gamma+Delta<=localDegree(0,x). The local/global bound and constant-to-fibre comparison yield localDegree(0,x)<=<v,x>+degree(reduced Omega)<=pt gamma+degree(reduced Omega). Therefore Delta<=degree(reduced Omega). Combined with the degree upper bound this gives equality, conditional on the previous source lemmas audited in 090–092.

Quantitative variant: let d=Delta+delta_m and d'=Delta-delta_h be the meeting and hub degree budgets, delta_m,delta_h>=0. Write E=delta_m+delta_h and J=l E/(l-t). If all linear and target conditions retain the original nominal gains, the same local count loses at most J per condition. Then <v,z(V+U)> >= alpha-J/l, <v,z(V)> <= gamma+J/l, and the target lower bound is pt gamma+Delta-J. Thus Delta-degree(reduced Omega)<=J(1+pt/l)<=J(1+p). This shows precisely how fixed l-t matters. No assertion of arbitrary approximate pencils satisfying the exact source premises.

For the closing shear step (258–297), cut a down to c for mu<=s with s>t. The cut is between c and a, preserves interlacing and the small-gap bound, and leaves all gaps in (s,pt]. The narrow proof applies for each s>t; even s>=pt leaves an empty gap (zero degree). The points over -p and 0 reduce to the same residue. Source uses full-norm profile-cut continuity and local pairing Lipschitz continuity to pass to s down to t. For bounded gap H and J0 finitely many sheet/digit entries, the squared profile-norm change is <=J0 H^2 log(s/t), tending to zero; conditional on the full-norm digit-point distance law and nonexpansive cone addition this explicitly controls each pairing change by 2||probe|| H sqrt(J0 log(s/t)). This is a continuous-limit argument, not exact equality for a positive cutoff error separately.

## 4. Independently proved lattice addition and exact small test

For ideals K subset K', I in a commutative ring R, L(K,s)={(x,y): x+sy in K, y in I}. Then L(K,s)+L(K',0)=(K'+sI)×I. Forward: x=(x+sy)-sy. Reverse: write x=k+sv, k in K', v in I, and (x,y)=(sv,-v)+(k,y+v). For R=Z, q=p^B, p^r divides q, first adding L(q^7,q^3) to L(q^6,0) (writing integer ideal generators) gives K'=gcd(q^6,q^3 p^r)=q^3 p^r. Then adding L(q^6,p) to L(K',0) gives gcd(K',p^(r+1))=p^(r+1). This proves the sum identity directly. It does not guarantee uniformity modulo intersections.

Exact local toy enumerations (not HasScales examples): choose q=p=2,3; r=0,1, independently uniform x in [0,q^6), y in [0,q^4). Far intersection key ((x+q^3 y) mod q^7,x mod q^6,y mod p^r) has all q^10 possible quotient classes once: x fixed, y uniquely determined modulo q^4. Near intersection after adding far and unshifted lattices has key (x mod q^3 p^r,(x+p y) mod q^6,y mod p^r). For fixed second and third coordinate, varying y produces exactly q^3/p possibilities in the first because its step is p^(r+1) and modulus q^3 p^r. Each represented count is q^4/(p^r q^3/p). Contrast adding near directly to unshifted: key (x mod q^6,(x+p y) mod q^6,y mod p^r) admits q^12/p quotient classes in the full lattice (y mod p^r redundant for r<=1), but only q^10 in the finite box. For these primes q^10<q^12/p. Thus uniformity on full quotient fails for the naive order, even in this exact integer example. No cryptographic target involved.

Reproduction (Python 3 standard library; executed equivalent exact JS integer loops):
```python
from collections import Counter
for p in (2,3):
    q=p
    for r in (0,1):
        I=p**r; Q=q**6; Y=q**4; K=q**3*I
        F=Counter(); N=Counter(); Bad=Counter()
        for x in range(Q):
            for y in range(Y):
                F[( (x+q**3*y)%q**7,x,y%I )]+=1
                N[( x%K,(x+p*y)%Q,y%I )]+=1
                Bad[( x,(x+p*y)%Q,y%I )]+=1
        assert len(F)==Q*Y and set(F.values())=={1}
        assert len(N)==Q*I*q**3//p and set(N.values())=={q*p//I}
        assert len(Bad)==Q*Y<Q*Q//p
        print(p,r,len(F),len(N),min(N.values()),len(Bad),Q*Q//p)
```
Observed rows (p,r,far classes,near classes,near multiplicity,naive classes,naive full index):
2 0 1024 256 4 1024 2048
2 1 1024 512 2 1024 2048
3 0 59049 6561 9 59049 177147
3 1 59049 19683 3 59049 177147

Total 120,146 samples across four experiments. Exact integer arithmetic, zero numerical error. r=1 with q=p need not satisfy p^(r+1)|q and B=1 violates HasScales; these examples target only the elementary lattice/interface claims, not the entire theorem or its number-field generalization.

## Status / next

New independently proved local strip identity and sharpened budget, elementary lattice sum and counterexample to naive uniformity; narrow reduction argument is conditional on audited geometry laws. No Lean/lake in this environment, so did not kernel-check source or integrate these sharper inequalities into candidate code. Next: verify Supermodular.lean's conditional independent-coordinate decomposition (exists_mk_eq), number-field box intersection uniformity and residue Main/OneMoreDigit induction, including all uniformity and parameter quantifiers. The arithmetic bridge to manuscript rank construction, non-tree seed, ERH and BSD remain unestablished; no decisive global disproof established.
