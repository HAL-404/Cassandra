"""Cassandra: exact checks of Frobenius traces on tiny educational curves.

Only arithmetic over small finite fields; no cryptographic targets or keys.
Uses Python standard library. Run: python3 experiments/frobenius_checks.py
"""
from collections import Counter

def mul(x, y, p, d):
    return ((x[0]*y[0] + d*x[1]*y[1]) % p,
            (x[0]*y[1] + x[1]*y[0]) % p)

def add(x, y, p):
    return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)

def count_fp(a, b, p):
    squares = Counter(y*y % p for y in range(p))
    return 1 + sum(squares[(x*x*x + a*x + b) % p] for x in range(p))

def count_fp2(a, b, p):
    # For these odd primes, choose a nonsquare d and work in F_p[t]/(t^2-d).
    d = next(x for x in range(2, p) if pow(x, (p-1)//2, p) == p-1)
    elems = [(u,v) for u in range(p) for v in range(p)]
    squares = Counter(mul(y, y, p, d) for y in elems)
    count = 1  # point at infinity
    for x in elems:
        cube = mul(mul(x, x, p, d), x, p, d)
        ax = mul((a % p, 0), x, p, d)
        rhs = add(add(cube, ax, p), (b % p, 0), p)
        count += squares[rhs]
    return count

def trace_power(ap, p, j):
    if j == 0:
        return 2
    prev, cur = 2, ap
    for _ in range(2, j+1):
        prev, cur = cur, ap*cur-p*prev
    return cur

def main():
    cases = [(a,b,p) for a,b in [(-34**2,0),(-1,0),(-2,1),(0,1),(2,3)]
             for p in [5,7,11,13,17,19] if (4*a**3+27*b*b) % p]
    for a,b,p in cases:
        n1, n2 = count_fp(a,b,p), count_fp2(a,b,p)
        ap = p+1-n1
        actual = p*p+1-n2
        predicted = trace_power(ap,p,2)
        assert ap*ap <= 4*p, (a,b,p,"Hasse")
        assert actual == predicted, (a,b,p,actual,predicted)
        if (a,b,p)==(-34**2,0,5):
            assert (n1,n2,ap,actual)==(8,32,-2,-6)
            print(f"Paper example p=5: #E(F5)={n1}, #E(F25)={n2}, A(5)={ap}, A(25)={actual}")
    print(f"PASS: {len(cases)} nonsingular curve/prime cases; independently counted both fields.")

if __name__ == "__main__":
    main()
