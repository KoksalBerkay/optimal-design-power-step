"""Exact arithmetic replay; standard library only."""
from fractions import Fraction as Q
from random import Random

def diag(a, d):
    return ((Q(a), Q(0)), (Q(0), Q(d)))

def tr(a):
    return a[0][0] + a[1][1]

def dot(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def inv(a):
    (x, y), (z, w) = a
    det = x * w - y * z
    assert det > 0
    return ((w / det, -y / det), (-z / det, x / det))

def powm(a, k):
    acc = diag(1, 1)
    for _ in range(k):
        acc = dot(acc, a)
    return acc

def linear(weights, mats):
    return tuple(tuple(sum(w * a[i][j] for w, a in zip(weights, mats))
                       for j in range(2)) for i in range(2))

def outer(x, y):
    return ((Q(x*x), Q(x*y)), (Q(x*y), Q(y*y)))

def normalize(values):
    return tuple(Q(v) / sum(values) for v in values)

def diagonal_example():
    mats = (diag(1, 0), diag(0, 64))
    original = (Q(1, 2), Q(1, 2))
    b = inv(linear(original, mats))
    s = tuple(tr(dot(a, powm(b, 3))) for a in mats)
    assert s[0] / s[1] == 64**2
    assert 256**3 == (s[0] / s[1])**2
    assert 64**2 == s[0] / s[1]
    unsafe, end = normalize((256, 1)), normalize((64, 1))
    initial, bad, good = (tr(powm(inv(linear(w, mats)), 2))
                          for w in (original, unsafe, end))
    assert bad == Q(1122833, 65536) > initial == Q(4097, 1024)
    assert good == Q(4225, 2048) < initial
    assert linear(end, mats) == diag(Q(64, 65), Q(64, 65))
    print("Exact rational example: initial", initial, "unsafe", bad, "endpoint", good)

def replay():
    rng = Random(1977)
    cases = 0
    for _ in range(320):
        mats = [outer(1, 0), outer(0, 1)]
        for _ in range(rng.randint(1, 5)):
            x, y = 0, 0
            while not (x or y):
                x, y = rng.randint(-7, 7), rng.randint(-7, 7)
            mats.append(outer(x, y))
        w, wp = (normalize([rng.randint(1, 12) for _ in mats]) for _ in range(2))
        b, bp = (inv(linear(u, mats)) for u in (w, wp))
        by = [linear((wi,), (dot(dot(b, a), b),)) for a, wi in zip(mats, w)]
        r = [wi / wpi for wi, wpi in zip(w, wp)]
        c = linear(r, by)
        for q in (2, 3, 4):
            lhs = tr(powm(bp, q))
            middle = tr(powm(c, q))
            upper = sum(wi * ri**q * tr(dot(a, powm(b, q+1)))
                        for wi, ri, a in zip(w, r, mats))
            assert lhs <= middle <= upper
            if q == 2:
                gap = sum((r[i]-r[j])**2 * tr(dot(by[i], by[j]))
                          for i in range(len(r)) for j in range(i+1, len(r)))
                assert upper - middle == gap
            cases += 1
    print(cases, "exact matrix comparisons of the two bounds (q=2,3,4)")

if __name__ == "__main__":
    diagonal_example()
    replay()
