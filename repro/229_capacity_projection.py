"""Exact toy tests for the capacity estimate in BSD §8.13, p.549.

Only finite slope lists and coordinate subspaces, not arithmetic bundles.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random


def H(slopes,b):
    return sum((max(Q(0),b+s) for s in slopes),Q(0))


def conv(A,B,b):
    return H([a+c for a in A for c in B],b)


def run():
    scalar=0
    tensor=0
    projection=0
    values=[Q(i,2) for i in range(-4,5)]
    for b,lam,B in product((Q(1,2),Q(1),Q(2)),values,
                           product(values[:5],repeat=3)):
        rhs=max(0,b+lam)*H(B,b)/b+len(B)*max(0,lam)
        assert H(B,b+lam)<=rhs
        scalar+=1
    rng=Random(229)
    for _ in range(2000):
        b=rng.choice((Q(1,2),Q(1),Q(2)))
        I=[rng.choice(values) for _ in range(rng.randrange(1,6))]
        B=[rng.choice(values[:5]) for _ in range(rng.randrange(1,6))]
        assert conv(I,B,b)<=H(I,b)*H(B,b)/b+len(B)*H(I,0)
        J=[-b-rng.choice(values[4:]) for _ in range(rng.randrange(1,6))]
        W=[rng.choice(values) for _ in range(rng.randrange(1,6))]
        assert H(J,b)==0
        assert conv(J,W,b)<=len(J)*H(W,0)
        tensor+=2
    # Coordinate model of the two projections. A,B,U,N are subsets of
    # coordinate bases. L is a capacity-maximizing subset of A ∩ U,
    # I=A/L, J=(A ∩ U)/L. C satisfies the rectangle containment.
    for _ in range(5000):
        b=rng.choice((Q(1,2),Q(1),Q(2)))
        xs=[rng.choice(values) for _ in range(3)]
        zs=[rng.choice(values[:5]) for _ in range(3)]
        A,B,U,N=[{i for i in range(3) if rng.randrange(2)}
                 for _ in range(4)]
        # Allow positive slopes in the quotient Tz/N, while B∩N remains neutral.
        for j in set(range(3))-N:
            zs[j]=rng.choice(values)
        C={(i,j) for i in A for j in B if (i in U or j in N)
           and rng.randrange(2)}
        L={i for i in A & U if b+xs[i]>0}
        I=A-L
        J=(A & U)-L
        el=H([xs[i] for i in set(range(3))-U],0)
        er=H([zs[j] for j in set(range(3))-N],0)
        H_I=H([xs[i] for i in I],b)
        H_B=H([zs[j] for j in B & N],b)
        assert H_I==H([xs[i] for i in A],b)-H([xs[i] for i in A & U],b)
        assert H([xs[i] for i in I],0)<=el
        assert H([xs[i] for i in J],b)==0
        drop=H([xs[i]+zs[j] for i,j in C],b)-H(
            [xs[i]+zs[j] for i,j in C if i in U],b)
        bound=H_I*H_B/b+len(B & N)*el+len(J)*er
        assert 0<=drop<=bound
        projection+=1
    # Neutrality of the second list is indispensable:
    # b=1, lambda=-1, B has one positive slope 1, RHS=0.
    assert H([Q(1)],Q(0))==1
    assert max(0,1-1)*H([Q(1)],1)+max(0,-1)==0
    print("Scalar slope inequalities:",scalar)
    print("Tensor convolution inequalities:",tensor)
    print("Finite coordinate projection bounds:",projection)
    print("Positive-slope counterexample: PASS")
    print("ALL ASSERTIONS PASSED (exact rational arithmetic)")


if __name__=="__main__":
    run()
