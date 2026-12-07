#!/usr/bin/env python3
# Audit program for "Adelic approximation of logarithms with coefficients in a number field" (Paper 7).
# It recomputes, independently of the author's script, the numerical witnesses of the section
# "Quadratic examples and exact arithmetic":
#   (a) the inert place 2 of Q(sqrt5): the two valuations and the two heights displayed for log_2(phi);
#   (b) the two Gaussian witnesses, by rational enclosures of arctan and atanh;
#   (c) the norm of the cleared eight-row minor over Q(sqrt(-5)) and the height of the point (1 + sqrt(-5) : 2).
# Exact arithmetic only (integers and Fractions); floating point is used for display only.
# Standard library, Python 3.8 or later. Written from the statements in the paper.
# These are finite checks of printed numbers. They verify no theorem.
from fractions import Fraction as Fr
from math import gcd, log

def v2(n):
    assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

# ---- (a) inert place 2 of Q(sqrt5): log_2(phi) = c*sqrt5 with c in Q_2 --------------------------------------
# elements a + b*phi as pairs, phi^2 = phi + 1
def mul(x, y, M):
    a, b = x; c, d = y
    return ((a*c + b*d) % M, (a*d + b*c + b*d) % M)

PREC = 60
M = 2**(PREC + 12)
phi = (0, 1)
p6 = (1, 0)
for _ in range(6):
    p6 = mul(p6, phi, M)
assert p6 == (5, 8)                      # phi^6 = 5 + 8 phi
t = (4, 8)                               # phi^6 - 1 = 4 (1 + 2 phi) = 4 phi^3, valuation 2
assert mul(mul(phi, phi, M), phi, M) == (1, 2)
# log(1+t) = sum (-1)^(j-1) t^j / j. Here t^j has valuation 2j, so the terms with j >= 2*PREC have valuation above 230
# and are dropped; the powers are kept modulo 2^(4*PREC), which changes each term t^j/j by a multiple of 2^234.
# The sum below is therefore correct modulo 2^230; only K + 3 = 53 binary digits of it are used.
acc = [Fr(0), Fr(0)]
pw = (1, 0)
BIG = 2**(4*PREC)
for j in range(1, 2*PREC):
    pw = mul(pw, t, BIG)
    sgn = 1 if j % 2 else -1
    acc[0] += Fr(sgn*pw[0], j); acc[1] += Fr(sgn*pw[1], j)
# reduce the Fractions 2-adically
def red(q, k):
    """q in Z_(2) (odd denominator after cancelling) reduced mod 2^k"""
    num, den = q.numerator, q.denominator
    e = v2(den) if den % 2 == 0 else 0
    assert e == 0, 'not 2-integral'
    return num * pow(den, -1, 2**k) % 2**k
K = 50
log6 = [red(acc[0], K + 3), red(acc[1], K + 3)]        # log(phi^6) mod 2^(K+3)
# divide by 6 = 2*3
assert log6[0] % 2 == 0 and log6[1] % 2 == 0
logphi = [(x // 2) * pow(3, -1, 2**K) % 2**K for x in log6]   # a + b phi  mod 2^K (up to the lost bit)
# conjugation phi -> 1 - phi sends log to -log:  (a + b) - b phi = -a - b phi  =>  2a + b = 0 ; sqrt5 = 2 phi - 1 => log = c*sqrt5, c = b/2 = -a
a, b = logphi
assert (2*a + b) % 2**(K-2) == 0
c = (-a) % 2**(K-2)
print('c = log_2(phi)/sqrt5 mod 2^16 =', c % 2**16, ' v_2(c) =', v2(c))
print('coefficients of log_2 phi in (1, phi) mod 2^16:', a % 2**16, b % 2**16, '(Paper 6 printed 45370, 40332)')
assert (a % 2**16, b % 2**16) == (45370, 40332)
w1 = (13*c - 14) % 2**(K-2); w2 = (c + 314) % 2**(K-2)
print('v_2(13 c - 14) =', v2(w1), ' so v_2(log_2 phi - 14 sqrt5/13) =', v2(w1), '(paper: 17)')
print('v_2(c + 314)   =', v2(w2), ' so v_2(log_2 phi + 314 sqrt5)  =', v2(w2), '(paper: 12)')
assert v2(c) == 1 and v2(w1) == 17 and v2(w2) == 12
# heights: point (14 sqrt5 : 13): archimedean max is 14 sqrt5 at both real places; coordinate ideal is (1)
assert gcd(5*14**2, 13**2) == 1 and 5*14**2 == 980 and 5*14**2 > 13**2
assert 5*314**2 == 492980
print('H_K(14 sqrt5/13) = 980, weighted error 2^-34 ;  exponent realised here: log(2^34)/log(980) = %.3f' % (34*log(2)/log(980)))
print('H_K(-314 sqrt5) = 492980, weighted error 2^-24 ; exponent realised here: %.3f' % (24*log(2)/log(492980)))

# ---- (b) Gaussian witnesses: rational enclosures by alternating series ---------------------------------------
def atan_enc(x, terms=80):
    s = sum(Fr((-1)**j) * x**(2*j+1) / (2*j+1) for j in range(terms))
    e = x**(2*terms+1) / (2*terms+1)
    return s - e, s + e
def atanh_enc(x, terms=60):
    s = sum(x**(2*j+1) / (2*j+1) for j in range(terms))
    return s, s + x**(2*terms+1) / ((2*terms+1) * (1 - x*x))
# pi/4 = 4 atan(1/5) - atan(1/239) (Machin); log 2 = 2 atanh(1/3)
a5, a239 = atan_enc(Fr(1, 5)), atan_enc(Fr(1, 239))
pi4 = (4*a5[0] - a239[1], 4*a5[1] - a239[0])
hl2 = atanh_enc(Fr(1, 3))            # (1/2) log 2
def check(num, den, re_enc, im_enc, H, bound):
    (p, q), (r, s) = num, den
    nd = r*r + s*s
    x, y = Fr(p*r + q*s, nd), Fr(q*r - p*s, nd)
    assert gcd(p*p + q*q, nd) == 1 and max(p*p + q*q, nd) == H
    d2 = max(abs(re_enc[0]-x), abs(re_enc[1]-x))**2 + max(abs(im_enc[0]-y), abs(im_enc[1]-y))**2
    lo2 = min(abs(re_enc[0]-x), abs(re_enc[1]-x))**2 + min(abs(im_enc[0]-y), abs(im_enc[1]-y))**2
    assert d2 < bound**2 and d2 < Fr(1, H*H)
    print('  %s/%s: H_K = %d, |x - y|^2 in [%.3e, %.3e] < H^-2 = %.3e, |x - y| < %s' % (num, den, H, float(lo2), float(d2), 1/H**2, bound))
print('Gaussian witnesses:')
check((22, 86), (102, 17), hl2, pi4, 10693, Fr(26, 10**6))
# i*atan(4/3) = i * 2 atan(1/2)
h = atan_enc(Fr(1, 2), 120)
check((0, 51), (55, 0), (Fr(0), Fr(0)), (2*h[0], 2*h[1]), 3025, Fr(23, 10**6))

# ---- (c) the Q(sqrt(-5)) minor: norm of the cleared determinant  ----------------------------------------------
A, B = 186187776, 51511296
print('norm of 186187776 - 51511296 sqrt(-5) =', A*A + 5*B*B, '(paper: 47932956009824256)')
assert A*A + 5*B*B == 47932956009824256
# (H1) for (b0, b1) = (1 + s, 2), s = sqrt(-5): M_inf^2 = max(6, 4) = 6; the coordinate ideal has norm 2 and is not principal
# (x^2 + 5 y^2 = 2 has no integer solution), so H_K = 6/2 = 3
assert max(1 + 5, 4) == 6 and all(x*x + 5*y*y != 2 for x in range(-2, 3) for y in range(-2, 3))
gens = [(2, 0), (0, 2), (1, 1), (-5, 1)]      # 2, 2s, 1 + s and s(1 + s) = s - 5 in the basis (1, s): they span the ideal (2, 1 + s) over Z
idx = 0
for i in range(4):
    for j in range(i + 1, 4):
        idx = gcd(idx, abs(gens[i][0]*gens[j][1] - gens[i][1]*gens[j][0]))
assert idx == 2
print('coordinate ideal (2, 1 + sqrt(-5)): index', idx, 'and not principal, so H_K(1 + sqrt(-5) : 2) = 6/2 = 3 (paper: 3)')
print('ALL CHECKS PASSED')
