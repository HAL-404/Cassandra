from fractions import Fraction as F
from itertools import product

# Exact cubature checks for the moment identities used in the Chapter-8
# quaternionic profile.  These are finite symmetric test laws, not Haar
# samples; they check the algebraic identities and the positivity margin.

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def norm2(x):
    return dot(x, x)

def avg(xs, f):
    return sum((f(x) for x in xs), F(0)) / len(xs)

# Signed coordinate axes: E[q_i]=0 and E[q_i q_j]=delta_ij/4 exactly.
axes = []
for i in range(4):
    for s in (-1, 1):
        q = [F(0)]*4
        q[i] = F(s)
        axes.append(tuple(q))
assert all(avg(axes, lambda q: q[i]) == 0 for i in range(4))
assert all(avg(axes, lambda q: q[i]*q[j]) == (F(1,4) if i == j else 0)
           for i in range(4) for j in range(4))

# The normalizer N(T)=T union jT has two components.  A finite symmetric
# quadrature on each component has the same first/second moments as Haar:
# T-plane coordinates (1,i), jT-plane coordinates (j,k), each with mass 1/2.
normalizer = []
for plane in ((0, 1), (2, 3)):
    for k in plane:
        for s in (-1, 1):
            q = [F(0)]*4
            q[k] = F(s)
            normalizer.append(tuple(q))
assert all(avg(normalizer, lambda q: q[i]) == 0 for i in range(4))
assert all(avg(normalizer, lambda q: q[i]*q[j]) == (F(1,4) if i == j else 0)
           for i in range(4) for j in range(4))

# A fixed circle T alone does not have the same covariance.
circle = [q for q in normalizer if q[2] == 0 and q[3] == 0]
assert avg(circle, lambda q: q[0]*q[0]) == F(1,2)
assert avg(circle, lambda q: q[2]*q[2]) == 0

# Profile in the manuscript: e^(x/2)P=(b+4<gamma,q>)/L on an interval.
# b >= 8|q| gives a strict pointwise positivity margin.
for b, qv in ((F(8), (F(1),0,0,0)),
              (F(16), (F(1),F(1),0,0))):
    qv_norm = norm2(qv) ** F(1,2)
    # exact extrema use |gamma|=1 and Cauchy-Schwarz
    assert b - 4*qv_norm >= 0
    assert b + 4*qv_norm > 0

# Quadratic moment of the mixed term is determined by covariance:
# E <gamma,q>^2 = |q|^2/4.
qv = (F(2), F(-1), F(0), F(0))
assert avg(axes, lambda g: dot(g,qv)**2) == norm2(qv)/4
assert avg(normalizer, lambda g: dot(g,qv)**2) == norm2(qv)/4

print("axis first/second moments: PASS")
print("normalizer first/second moments: PASS")
print("fixed-circle covariance distinction: PASS")
print("profile positivity and quadratic mixed moment: PASS")
