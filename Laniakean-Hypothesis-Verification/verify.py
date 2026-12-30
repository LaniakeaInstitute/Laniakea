"""Numerical and exact checks for The Laniakean Hypothesis. Python 3.9+.
Run with python3 verify.py, without -O. No non-standard packages are required.
All data are generated from the definitions. There is no observational data set.
"""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, pi, isclose

if not __debug__:
    raise RuntimeError("Run Python without optimisation so checks remain enabled.")

def primes_through(n):
    return [k for k in range(2, n+1) if all(k % j for j in range(2, k))]

def exact_masses(n):
    # b[integer] represents the mass at log(integer). Reconstruct the
    # primitive count recursively, in ascending length, by removing repeats.
    b = [Q(0) for _ in range(n+1)]
    for p in primes_through(n):
        a, k = p, 1
        while a <= n:
            b[a] += Q(1, k)
            a, k = a*p, k+1
    m = b[:]
    for a in range(2, n+1):
        v, k = a*a, 2
        while v <= n:
            m[v] -= m[a] / k
            v, k = v*a, k+1
    assert [i for i, v in enumerate(m) if v] == primes_through(n)
    assert all(v in (0,1) for v in m)
    print("Masses", [(j, str(b[j]), str(m[j])) for j in (2,3,4,5,6,7,8,9,10,11)])
    return b, m

def binary_orbits(d):
    canonical = set()
    for word in product("01", repeat=d):
        rotations = {word[i:]+word[:i] for i in range(d)}
        if len(rotations) == d:
            canonical.add(min(rotations))
    return len(canonical)

def degree_counts(n):
    # Monic degree d polynomial count minus contributions from smaller degrees.
    I = [0]
    for d in range(1, n+1):
        z = 2**d - sum(j*I[j] for j in range(1,d) if d % j == 0)
        assert z % d == 0
        I.append(z//d)
    return I[1:]

def points(p):
    # Direct enumeration of affine points and the point at infinity.
    return 1+sum((y*y-x*x*x+x) % p == 0 for x in range(p) for y in range(p))

def eta_coefficients(n):
    # Truncated q-series, multiplying by (1-q^k)^2, using a fresh copy.
    coeff = [0, 1]+[0]*(n-1)
    for step in (4,8):
        for k in range(step,n+1,step):
            c = coeff[:]
            for i in range(k,n+1):
                coeff[i] -= 2*c[i-k]
                if i >= 2*k:
                    coeff[i] += c[i-2*k]
    return coeff

def run():
    exact_masses(100)
    counts = [binary_orbits(d) for d in range(1,11)]
    assert counts == degree_counts(10)
    print("Binary counts", counts)
    a = eta_coefficients(97)
    rows = [(p, points(p), a[p]) for p in primes_through(97) if p != 2]
    assert all(p+1-n == ap for p,n,ap in rows)
    print("Curve checks", len(rows), rows[:7])
    print("First coefficients", [(j,x) for j,x in enumerate(a[:20]) if x])
    assert a[5]**2 - 2*5 == -6 and a[25] == a[5]**2-5 == -1
    for B in (10,100,1000):
        zsum = sum(1/(j*j) for j in range(1,B+1))
        zprod = 1.
        for p in primes_through(B):
            zprod /= 1-p**-2
        err = pi*pi/6-zsum
        assert 1/(B+1) < err < 1/B
        assert zsum < zprod < pi*pi/6
        print(f"B={B:4} sum={zsum:.9f} product={zprod:.9f} remainder={err:.9f}")
    r=log(3)/log(2)
    print("Period ratios", f"{r:.8f}",f"{1/r:.8f}",3/8)
    print("Predicted periods if T2=10",[(p,round(10*log(p)/log(2),3)) for p in [2,3,5,7]])
    print("Weighted log terms at s=2", [(i, 1/(i*4**i)) for i in (1,2,3)])
    assert isclose(exp(-log(4/3)),0.75)
    assert isclose(1-exp(-log(4)),0.75)
    for t in (0,log(4/3),log(2),log(4)):
        print(f"Ht={t:.8f} a={exp(t):.8f} reach={exp(-t):.8f}")
    # Exact recurrence for a Poisson expectation, summed through j=99.
    mean, r = 2., 0.5
    term = exp(-mean)
    total = term
    for j in range(1,100):
        term *= mean*r/j
        total += term
    assert isclose(total,exp(-mean*(1-r)),rel_tol=1e-14)
    print(f"Mean visibility={total:.9f}")
    print("All checks passed.")

if __name__ == "__main__":
    run()
