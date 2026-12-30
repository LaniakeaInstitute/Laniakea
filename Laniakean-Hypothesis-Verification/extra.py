"""Additional finite checks for the Technical Paper. Use Python 3.9+ without -O."""
from fractions import Fraction as Q
from math import gcd, log, pi, prod, fsum, isclose
from verify import primes_through, eta_coefficients, points

if not __debug__:
    raise RuntimeError("Run without optimisation so all assertions are active.")

def divisor_product(bound=100):
    # Exponentiated divisor inversion using exact rational operations.
    D = {1: Q(1)}
    for n in range(2,bound+1):
        D[n] = Q(n,1) / prod(D[d] for d in range(1,n) if n % d == 0)
    expected = {n: Q(1) for n in range(1,bound+1)}
    for p in primes_through(bound):
        n = p
        while n <= bound:
            expected[n] = Q(p)
            n *= p
    assert D == expected
    print("Exponentiated masses", [int(D[n]) for n in range(1,13)])

def quotient_check():
    tests = 0
    for p in (2,3,5,7):
        for k in (1,2,3):
            size = p**k
            for b in range(1,13):
                if gcd(b,p) != 1:
                    continue
                table = {(b*r) % size: r for r in range(size)}
                assert len(table) == size
                for a in range(-12,13):
                    r = table[a % size]
                    assert (a-b*r) % size == 0
                    tests += 1
    print("Finite residue checks", tests)

def compare_local():
    a = eta_coefficients(97)
    for p in (3,5,7):
        ap = p+1-points(p)
        traces = [2, ap]
        series = [1, ap]
        for _ in range(2,5):
            traces.append(ap*traces[-1]-p*traces[-2])
            series.append(ap*series[-1]-p*series[-2])
        for k in range(1,5):
            # Log derivative times the ordinary series is its derivative.
            assert k*series[k] == sum(traces[j]*series[k-j] for j in range(1,k+1))
            if p**k < len(a):
                assert series[k] == a[p**k]
        if p == 5:
            print("Local power traces",traces[1:],"series",series[1:])
            assert traces[1:] == [-2,-6,22,-14]
            assert series[1:] == [-2,-1,12,-19]
    assert [(x**3-x) % 13 for x in range(13)] == [0,0,6,11,8,3,2,11,10,5,2,7,0]

def trace_check():
    for M in (10,100,1000,10000):
        value = .5+4/pi**2*fsum(1/m**2 for m in range(1,M+1,2))
        tail_bound = 4/(pi**2*M)
        assert 0 < 1-value <= tail_bound
        print(f"Trace M={M} sum={value:.10f} tail bound={tail_bound:.10f}")

def scales():
    intervals = [((y-.02)/log(p),(y+.02)/log(p)) for p,y in
                 [(2,10.),(3,15.8),(5,23.22)]]
    for a,b in intervals:
        print(f"Scale interval [{a:.6f},{b:.6f}]")
    def feasible(rows):
        return max(a for a,b in rows) <= min(b for a,b in rows)
    assert feasible(intervals[:2])
    assert feasible([intervals[0],intervals[2]])
    assert not feasible(intervals)

def observations():
    # Exact total variation and a noisy symmetric bit.
    p0,p1=[Q(9,10),Q(1,10)],[Q(1,10),Q(9,10)]
    variation=sum(abs(x-y) for x,y in zip(p0,p1))/2
    assert (1+variation)/2 == Q(9,10)
    for overlap in [0,.2,.5,.9,1]:
        ev=[(1+overlap)/2,(1-overlap)/2]
        assert isclose(sum(t*t for t in ev),(1+overlap**2)/2)
    print("Memory and purity checks passed.")

if __name__ == "__main__":
    divisor_product()
    quotient_check()
    compare_local()
    trace_check()
    scales()
    observations()
    print("All additional checks passed.")
