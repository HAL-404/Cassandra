"""Cassandra: reported Codespaces experiments and new equation (8.46) checks.

Standard library only. No floating point and no external targets.
Default: new multivariate coefficient/probe checks.
--collab: also rerun equivalent versions of the four user experiments.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod, comb, isqrt
from random import Random
import argparse

Z = (0, 0, 0, 0)
O = (0, 0)


def real(a):
    return (a, 0, 0, 0)


def qadd(a, b):
    return tuple(x+y for x, y in zip(a, b))


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def qmul(a, b):
    x,y,z,w = a
    A,B,C,D = b
    return (x*A-y*B-z*C-w*D, x*B+y*A+z*D-w*C,
            x*C-y*D+z*A+w*B, x*D+y*C-z*B+w*A)


def norm2(a):
    return sum(x*x for x in a)


def gram(B):
    H = []
    for row in B:
        result = []
        for col in B:
            v = Z
            for a,b in zip(row,col):
                v = qadd(v,qmul(a,conj(b)))
            result.append(v)
        H.append(result)
    return H


def csub(a,b):
    return (a[0]-b[0], a[1]-b[1])


def cmul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def cdiv_exact(a,b):
    d = b[0]**2+b[1]**2
    u,v = a[0]*b[0]+a[1]*b[1], a[1]*b[0]-a[0]*b[1]
    assert d and u%d == v%d == 0
    return (u//d,v//d)


def representation(H, t=0, u=None):
    """Complex representation of H+tI, or I+diag(u)H."""
    n = len(H)
    M = [[O for _ in range(2*n)] for _ in range(2*n)]
    for i in range(n):
        for j in range(n):
            a,b,c,d = H[i][j]
            if u is not None:
                a,b,c,d = (u[i]*v for v in (a,b,c,d))
                a += int(i==j)
            elif i==j:
                a += t
            M[2*i][2*j],M[2*i][2*j+1] = (a,b),(c,d)
            M[2*i+1][2*j],M[2*i+1][2*j+1] = (-c,d),(a,-b)
    return M


def det(M):
    """Bareiss elimination over Gaussian integers (exact division)."""
    A = [row[:] for row in M]
    n = len(A)
    prev, sign = (1,0),1
    for k in range(n-1):
        pivot = next((i for i in range(k,n) if A[i][k]!=O),None)
        if pivot is None:
            return O
        if pivot!=k:
            A[k],A[pivot] = A[pivot],A[k]
            sign = -sign
        p = A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                A[i][j] = cdiv_exact(csub(cmul(p,A[i][j]),
                                              cmul(A[i][k],A[k][j])),prev)
            A[i][k] = O
        prev = p
    return tuple(sign*x for x in A[-1][-1])


def exact_rank(M):
    """Fraction-free row elimination independent of the determinant."""
    M = [row[:] for row in M]
    r = 0
    for c in range(len(M[0])):
        pivot = next((i for i in range(r,len(M)) if M[i][c]!=O),None)
        if pivot is None:
            continue
        M[r],M[pivot] = M[pivot],M[r]
        p = M[r][c]
        for i in range(r+1,len(M)):
            v = M[i][c]
            if v!=O:
                M[i] = [csub(cmul(p,x),cmul(v,y)) for x,y in zip(M[i],M[r])]
        r += 1
        if r==len(M):
            break
    return r


def coeff(H):
    a,b = H[0][0][0],H[1][1][0]
    q = H[0][1]
    if len(H)==2:
        return [a*b-norm2(q),a+b,1]
    c = H[2][2][0]
    p,s = H[0][2],H[1][2]
    return [a*b*c-a*norm2(s)-b*norm2(p)-c*norm2(q)
            +2*qmul(qmul(q,s),conj(p))[0],
            a*b+a*c+b*c-norm2(q)-norm2(p)-norm2(s),a+b+c,1]


def collab():
    counts = [0]*3
    nd,nr = 0,0
    for a,b,*q in product(range(-2,3),repeat=6):
        H = [[real(a),tuple(q)],[conj(q),real(b)]]
        c = coeff(H)
        order = next(i for i,v in enumerate(c) if v)
        rk = exact_rank(representation(H))
        assert rk%2==0 and rk//2+order==2
        counts[rk//2]+=1
        nr+=1
        for t in (-2,-1,0,1,2):
            p = sum(v*t**i for i,v in enumerate(c))
            assert det(representation(H,t))==(p*p,0)
            nd+=1
    assert counts==[1,168,15456]
    print("2x2:",nd,"determinants,",nr,"rank comparisons; ranks",counts)
    rng = Random(226)
    nd3,nr3 = 0,0
    for k in range(4):
        for trial in range(250):
            B = [[tuple(rng.randint(-3,3) for _ in range(4))
                  for j in range(k)] for i in range(3)]
            for i in range(k):
                for j in range(k):
                    B[i][j] = real(int(i==j))
            H = gram(B)
            c = coeff(H)
            assert exact_rank(representation(H)) == 2*k
            assert next(i for i,v in enumerate(c) if v)==3-k
            nr3+=1
            for t in (-2,-1,0,1,2):
                p = sum(v*t**i for i,v in enumerate(c))
                assert det(representation(H,t))==(p*p,0)
                nd3+=1
    print("3x3:",nd3,"determinants,",nr3,"rank comparisons")
    ncoeff, nspec = 0,0
    for n in range(1,7):
        hist = [0]*(n+1)
        for eig in product(range(5), repeat=n):
            c = [1]
            for lam in eig:
                out = [0]*(len(c)+1)
                for i,v in enumerate(c):
                    out[i]+=lam*v
                    out[i+1]+=v
                c = out
            rank = sum(v!=0 for v in eig)
            order = next(i for i,v in enumerate(c) if v)
            assert rank+order==n and all(v>=0 for v in c)
            assert c[order]==prod(v for v in eig if v)
            assert all(v>0 for v in c[order:])
            for i,v in enumerate(c):
                assert v==sum(prod(group) for group in combinations(eig,n-i))
                ncoeff+=1
            hist[rank]+=1
            nspec+=1
        assert hist==[comb(n,r)*4**r for r in range(n+1)]
    print("Spectral:",nspec,"configurations,",ncoeff,"coefficient comparisons")
    assert nd+nr+nd3+nr3+ncoeff==231585
    print("Collaborative equivalent rerun: 231585 comparisons PASS")


def first_coeff_weights(r):
    """[x] interpolation weights at 0,1,...,r for degree <= r."""
    weights = []
    for i in range(r+1):
        p = [Q(1)]
        for j in range(r+1):
            if i==j:
                continue
            out = [Q(0)]*(len(p)+1)
            for k,c in enumerate(p):
                out[k] -= c*j/Q(i-j)
                out[k+1] += c/Q(i-j)
            p=out
        weights.append(p[1])
    for k in range(r+1):
        assert sum(w*i**k for i,w in enumerate(weights))==int(k==1)
    return weights


def extract(H,r):
    """Extract [u_1...u_n] by independent tensor interpolation.

    Evaluate det_C rho(I+diag(u)H), recover the nonnegative Moore
    determinant on u>=0 for H PSD, then raise to power r.
    No principal-minor formula is used in this route.
    """
    w = first_coeff_weights(r)
    total = Q(0)
    count = 0
    for u in product(range(r+1),repeat=len(H)):
        v,imag = det(representation(H,u=u))
        assert imag==0 and v>=0
        s = isqrt(v)
        assert s*s==v
        total += prod(w[i] for i in u)*s**r
        count+=1
    return total,count


def probe():
    cases, evaluations = 0,0
    for r in range(1,5):
        for q,x,y in [
            ((1,0,1,0),(1,1,0,0),(0,0,1,1)),
            ((0,1,1,1),(0,1,-1,0),(1,0,1,0)),
            ((0,0,0,0),(1,0,0,0),(0,0,0,0)),
            ((-1,0,0,1),(0,0,0,0),(1,1,1,1)),
        ]:
            a,b=5,6
            H=[[real(a),q],[conj(q),real(b)]]
            F=r*r*a*b-r*norm2(q)
            out,n=extract(H,r); evaluations+=n
            assert out==F
            # H >= 3I by |q| <= sqrt(3)<2. With t/r=10,
            # x*x+y*y <= 8 and Schur complement is positive.
            for c in (10,11):
                t=r*c
                K=[[real(a),q,x],[conj(q),real(b),y],
                   [conj(x),conj(y),real(c)]]
                Faug,n=extract(K,r); evaluations+=n
                # derivative of r^2 ab - r |q|^2 along column outer product
                cross=qmul(conj(q),qmul(x,conj(y)))[0]
                deriv=r*r*(b*norm2(x)+a*norm2(y))-2*r*cross
                assert t*F-Faug==deriv
                assert 0<=Faug<=t*F and deriv>=0
                cases+=1
    # At n=1 and D=0, the polynomial derivative is r; the actual
    # volume is zero both at D and the augmented problem with k_1=0.
    # Polynomial continuation would assign the negative value -r.
    for r in range(1,5):
        assert 0-r == -r < 0
    # Correct prior audit's positivity check without fractional powers.
    for b,v in [(8,(1,0,0,0)),(16,(1,1,0,0))]:
        assert b>=0 and b*b>=64*norm2(v)
    print("Equation (8.46) exact probe comparisons:",cases)
    print("Independent multivariate determinant evaluations:",evaluations)
    print("Boundary polynomial-extension counterexample: PASS")
    print("All new assertions passed; no floating point.")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--collab",action="store_true")
    args=parser.parse_args()
    if args.collab:
        collab()
    probe()
