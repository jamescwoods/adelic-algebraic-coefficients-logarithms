#!/usr/bin/env python3
# Audit program for "Adelic approximation of logarithms with coefficients in a number field" (Paper 7).
# Interpolation matrices for the chart (G2) of the section "Interpolation for algebraic coefficient rows",
#     Y_j = A_j^J (1 + t_j),   X_i = xi_{J,i} + u_i + c_{i1} log(1 + t_1) + c_{i2} log(1 + t_2),
# with two torus and two additive variables, for rational and irrational rows c_i = (-slope, 1).
# (U) The author's unweighted test (two centres, all monomials of degree <= 5, all jets of order <= 2, 30 x 126):
#     the rank is 30 for every choice of slopes, so that test cannot see the slopes at all.
# (W) A weighted test (torus jet weight below the additive jet weight, torus source weight above the torus jet weight, 56 x 175):
#     a repeated rational slope 1 loses rank, as an elementary count predicts, while irrational slopes give full rank.
# The weights of (W) are small and are not the separated weights of (G3). These are finite checks; they verify no theorem.
# Standard library, Python 3.8 or later; about three seconds.
# Arithmetic: exact modulo a prime p in which 2 is a square (sqrt(2) -> a root). A rank found mod p is a lower bound for the rank
# in characteristic zero, so "full rank mod p" is a proof of full rank; deficiencies are confirmed by the count stated in the output
# and, for rational rows, by a second run in exact rational arithmetic.
from fractions import Fraction as Fr
from itertools import product
from math import comb

def sqrt2_mod(p):
    for x in range(2, p):
        if x * x % p == 2:
            return x
    raise SystemExit('2 is not a square mod %d' % p)

class ModRing:
    def __init__(self, p): self.p = p; self.s2 = sqrt2_mod(p)
    def el(self, a, b=0):                     # a + b*sqrt2, a and b rational
        a, b = Fr(a), Fr(b)
        f = lambda q: q.numerator * pow(q.denominator, -1, self.p) % self.p
        return (f(a) + f(b) * self.s2) % self.p
    def add(self, x, y): return (x + y) % self.p
    def mul(self, x, y): return x * y % self.p
    def inv(self, x): return pow(x, -1, self.p)
    zero, one = 0, 1
    def iszero(self, x): return x % self.p == 0

class RatRing:                                 # exact rationals; sqrt2 not available
    def el(self, a, b=0):
        assert b == 0, 'irrational entry in the rational ring'
        return Fr(a)
    def add(self, x, y): return x + y
    def mul(self, x, y): return x * y
    def inv(self, x): return 1 / x
    zero, one = Fr(0), Fr(1)
    def iszero(self, x): return x == 0

def smul(R, a, b, D):
    out = {}
    for (i1, j1), x in a.items():
        for (i2, j2), y in b.items():
            if i1 + j1 + i2 + j2 <= D:
                k = (i1 + i2, j1 + j2)
                out[k] = R.add(out.get(k, R.zero), R.mul(x, y))
    return out

def build(R, centres, rows_c, omega, v0, w, theta, H):
    """centres: list of ((b1, b2), (xi1, xi2)); rows_c: two rows ((c11, c12), (c21, c22)), each entry a pair (a, b) = a + b sqrt2."""
    m = 2
    jetw_u = [Fr(wi) / Fr(theta) for wi in w]
    rows = []
    for lam in product(range(H + 1), repeat=2):
        for gam in product(range(H + 1), repeat=2):
            if v0 * sum(lam) + sum(g * j for g, j in zip(gam, jetw_u)) < H:
                rows.append((lam, gam))
    cols = []
    for xi in product(range(H + 1), repeat=2):
        for al in product(range(H + 1), repeat=2):
            if omega * sum(xi) + sum(a * wi for a, wi in zip(al, w)) <= H:
                cols.append((xi, al))
    D = max(sum(l) for l, _ in rows)
    amax = [max(al[i] for _, al in cols) for i in range(m)]
    xmax = [max(xi[j] for xi, _ in cols) for j in range(2)]
    logs = [{}, {}]
    for d in range(1, D + 1):
        c = R.el(Fr((-1) ** (d + 1), d))
        logs[0][(d, 0)] = c; logs[1][(0, d)] = c
    M = []
    for (b, xi0) in centres:
        P = []
        for j in range(2):
            base = {(0, 0): R.one, ((1, 0) if j == 0 else (0, 1)): R.one}
            t = [{(0, 0): R.one}]
            for _ in range(xmax[j]): t.append(smul(R, t[-1], base, D))
            P.append(t)
        G = []
        for i in range(m):
            L = {(0, 0): R.el(xi0[i])}
            for j in range(2):
                cij = R.el(*rows_c[i][j])
                for k, v in logs[j].items():
                    L[k] = R.add(L.get(k, R.zero), R.mul(cij, v))
            t = [{(0, 0): R.one}]
            for _ in range(amax[i]): t.append(smul(R, t[-1], L, D))
            G.append(t)
        cache = {}
        colvecs = []
        for (xi, al) in cols:
            vec = {}
            bpow = R.mul(R.el(Fr(b[0]) ** xi[0]), R.el(Fr(b[1]) ** xi[1]))
            for gam in product(range(al[0] + 1), range(al[1] + 1)):
                if sum(g * j for g, j in zip(gam, jetw_u)) >= H: continue
                key = (xi, al[0] - gam[0], al[1] - gam[1])
                if key not in cache:
                    s = smul(R, P[0][xi[0]], P[1][xi[1]], D)
                    s = smul(R, s, G[0][al[0] - gam[0]], D)
                    cache[key] = smul(R, s, G[1][al[1] - gam[1]], D)
                s = cache[key]
                f = R.mul(bpow, R.el(comb(al[0], gam[0]) * comb(al[1], gam[1])))
                for lam, v in s.items():
                    vec[(lam, gam)] = R.mul(f, v)
            colvecs.append(vec)
        for r in rows:
            M.append([cv.get(r, R.zero) for cv in colvecs])
    return M, len(rows) * len(centres), len(cols)

def rank(R, M):
    M = [row[:] for row in M]
    r = 0
    ncol = len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if not R.iszero(M[i][c])), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = R.inv(M[r][c])
        for i in range(r + 1, len(M)):
            if not R.iszero(M[i][c]):
                f = R.mul(M[i][c], inv)
                nf = R.mul(R.el(-1), f)
                M[i] = [R.add(x, R.mul(nf, y)) for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r

PRIMES = [10007, 99991]
RINGS = [ModRing(p) for p in PRIMES]
Q = RatRing()
S2 = (0, 1)
def row(a, b=0): return ((-a, -b), (1, 0))        # c_i = (-(a + b sqrt2), 1): slope a + b sqrt2 on the first torus variable

def run(tag, text, centres, rows_c, omega, v0, w, theta, H, rational):
    res = []
    for R in RINGS:
        M, nr, nc = build(R, centres, rows_c, omega, v0, w, theta, H)
        res.append(rank(R, M))
    line = '%-3s %-46s rows %3d, columns %3d, rank mod %d: %3d, mod %d: %3d' % (tag, text, nr, nc, PRIMES[0], res[0], PRIMES[1], res[1])
    if rational:
        M, nr, nc = build(Q, centres, rows_c, omega, v0, w, theta, H)
        rq = rank(Q, M); line += ', exact: %3d' % rq
        assert rq == max(res) == min(res)
    else:
        assert res[0] == res[1]
    print(line + ('   FULL' if res[0] == nr else '   DEFICIENT by %d' % (nr - res[0])))
    return res[0], nr

print('(U) the author\'s unweighted test: centres J = 0, 1 at (2^J, 3^J; J, 2J), all monomials of degree <= 5, all jets of order <= 2')
cU = [((1, 1), (0, 0)), ((2, 3), (1, 2))]
U = dict(omega=1, v0=2, w=(1, 1), theta=Fr(1, 2), H=5)
for tag, text, rc, rat in [('U1', 'slopes sqrt2, 1+sqrt2 (author, row 1)', (row(0, 1), row(1, 1)), False),
                           ('U2', 'slopes sqrt2, sqrt2 (author, row 2)', (row(0, 1), row(0, 1)), False),
                           ('U3', 'slopes 1, 1 (rational, repeated)', (row(1), row(1)), True),
                           ('U4', 'slopes 0, 0 (no torus-additive coupling)', (row(0), row(0)), True)]:
    r, nr = run(tag, text, cU, rc, rational=rat, **U)
    assert r == nr == 30
print('    => the rank is 30 whatever the slopes, also for a repeated rational slope, where hypothesis (G1) of the paper fails.')
print()
print('(W) weighted test: one centre (2, 3; 1/3, 2/5), omega = 2, v0 = 1, w = (1, 1), theta = 1/4, H = 8; volume ratio (omega/v0)^2 theta^2 = 1/4')
cW = [((2, 3), (Fr(1, 3), Fr(2, 5)))]
W = dict(omega=2, v0=1, w=(1, 1), theta=Fr(1, 4), H=8)
out = {}
for tag, text, rc, rat in [('W1', 'slopes 1, 1 (rational, repeated)', (row(1), row(1)), True),
                           ('W2', 'slopes sqrt2, sqrt2 (irrational, repeated)', (row(0, 1), row(0, 1)), False),
                           ('W3', 'slopes sqrt2, 1+sqrt2 (irrational, distinct)', (row(0, 1), row(1, 1)), False),
                           ('W4', 'slopes 1, 2 (rational, distinct)', (row(1), row(2)), True),
                           ('W5', 'slopes 3/2, 3/2 (rational, repeated)', (row(Fr(3, 2)), row(Fr(3, 2))), True),
                           ('W6', 'slopes 7/5, 7/5 (rational, repeated)', (row(Fr(7, 5)), row(Fr(7, 5))), True),
                           ('W7', 'slopes 0, 0', (row(0), row(0)), True)]:
    out[tag] = run(tag, text, cW, rc, rational=rat, **W)
# elementary count for W1: on the line t1 = t2 = s through the centre inside the leaf Y2/Y1 = const, with X constant, the polynomials restrict to
# the span of (1+s)^e, e <= H/omega = 4 (dimension 5), while the rows with gamma = 0 contain the 8 functionals [s^k], k < H/v0 = 8.
assert out['W1'][0] <= out['W1'][1] - 3, 'the count predicts a defect of at least 3 for the repeated slope 1'
assert out['W2'][0] == out['W2'][1] and out['W3'][0] == out['W3'][1]
print('    => repeated rational slope 1: defect at least 8 - 5 = 3 predicted by the count on the line in the leaf; irrational slopes: full rank.')
print('ALL CHECKS PASSED')
