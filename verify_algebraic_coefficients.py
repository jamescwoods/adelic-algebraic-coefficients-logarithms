#!/usr/bin/env python3
"""Exact finite checks for Paper 7. Python 3.9+ and SymPy. Run without -O.

Large exponents in the parameter examples are certified symbolically with
Bernoulli's inequality. Finite examples do not certify an infinite family.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def binary_gain(base, exponent):
    """Certify base**exponent >= 2**gain without forming enormous integers."""
    assert base > 1 and exponent > 0
    step = base - 1
    length = (step.denominator + step.numerator - 1) // step.numerator
    assert 1 + length * step >= 2
    return exponent // length


def parameter_schedule(n, nu, A, kappa, C):
    """Direct torus schedule, including stronger singleton and block margins."""
    theta, eta = F(999, 1000), F(1, 10**7)
    t = 10**12
    m = n * t
    sigma = F(1, 100 * (m+n+4))
    gap = nu * (A*(1-eta)-theta) - (1-theta)
    assert 0 < theta < A < kappa < 1 < C
    assert A**(n+1) < theta**n and kappa < C*theta < 1
    assert C**n*kappa < 1 and A*C < 1 and gap > 0
    margin = gap/2
    trunc = 2**40
    assert trunc > 4/theta and nu/trunc < margin/16
    # J=floor(C**m), omega=kappa**(-t), u=2*(C*theta/kappa)**t.
    # J*(omega/u)**n*theta**m <= 2**(-n).
    assert binary_gain(C, m) > 512
    assert (m+n)*3*sigma < F(1,4)
    inflation = 1/(1-(m+n)*3*sigma)   # >= (1+3*sigma)**(m+n)
    assert inflation/2**n < 1 and (1+sigma)*theta < 1
    # After deleting j additive rows at one centre, even retaining all n
    # torus coordinates gives upper bound inflation/(2**n*C**m*theta**j).
    # For r<=n retained torus coordinates the bound decreases since omega/u>1.
    for j in range(1,n+1):
        assert inflation/(2**n * 2**512 * theta**j) < 1
    assert binary_gain(1/(C*theta), t) > 512
    assert 2**511 > (n+2)*(m+n+2)/sigma
    # Uniform smallness of J/omega, 1/u, the block capacity; largeness
    # of the labelled collision with its polynomial dimension loss.
    assert binary_gain(1/(C**n*kappa), t) > 512
    assert binary_gain(C*theta/kappa, t) > 512
    assert binary_gain(kappa/A, t) > 512
    assert binary_gain(1/(A*C), m) > 512
    assert F(2**n*(m+n)**n, 2**512) < eta
    majorant = 2**64  # Covers sample calculation; a general proof fixes its local constants first.
    assert majorant*(trunc*m+3)/F(2**512) < margin/16
    assert eta**2 * 2**512/(8*(m+n)) > majorant
    # Explicit abstract weights w_i=2**(width*3**i), 0<=i<m.
    # For the largest differing additive index, its excess over all earlier
    # weights in the logarithm is at least width. The right side below pays
    # even all denominator torus weights, theta**(-m), and the full frame
    # separation constant 2*P**P*(1+P/sigma)**P (Chudnovsky, Defs 4.1–4.2).
    P = m+n+3
    width = 1024 * P
    assert P < 2**43 and 1+P/sigma < 2**92 and C*theta/kappa < 2
    assert width > 1+135*P+n*(t+1)+m
    assert 2**512 > 16*majorant*(m+1)/margin and width > 512
    print(f"n={n}, nu={nu}, theta={theta}, A={A}, kappa={kappa}, C={C}, "
          f"eta={eta}, m={m}; gap={gap}; volume, singleton, height and collision pass.")


def certify_parameters():
    parameter_schedule(1,F(201,100),F(999499,10**6),F(9994994,10**7),F(2001001,2*10**6))
    parameter_schedule(2,F(31,10),F(999330,10**6),F(999331,10**6),F(1000332,10**6))
    parameter_schedule(3,F(41,10),F(999247,10**6),F(9992485,10**7),F(1000250,10**6))


def atan_interval(x, terms=55):
    """Consecutive partial sums bracket atan(x), for 0<x<1."""
    assert 0 < x < 1
    low = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(terms))
    high = low + (-1)**terms*x**(2*terms+1)/(2*terms+1)
    return min(low, high), max(low, high)


def half_log_two(terms=55):
    """log(2)/2=atanh(1/3); majorize the positive omitted tail."""
    x=F(1,3)
    start=sum(x**(2*j+1)/(2*j+1) for j in range(terms))
    return start, start+x**(2*terms+1)/((2*terms+1)*(1-x*x))


def gaussian_witness(numerator, denominator, real, imag, expected_height, bound):
    """Prove a height and an upper bound on ordinary complex distance."""
    a,b = numerator
    c,d = denominator
    NN, ND = a*a+b*b, c*c+d*d
    assert gcd(NN,ND)==1   # implies the Gaussian ideals are coprime
    height=max(NN,ND)
    assert height==expected_height
    x,y = F(a*c+b*d,ND), F(b*c-a*d,ND)
    squared_upper=sum(max(abs(l-t),abs(r-t))**2 for (l,r),t in [(real,x),(imag,y)])
    assert 0 < squared_upper < bound**2 < F(1,height**2)
    print(f"Gaussian numerator {numerator}, denominator {denominator}; "
          f"H_K={height}, ordinary error < {bound}, squared error < H_K^(-2).")


def gaussian_examples():
    t5,t239=atan_interval(F(1,5)),atan_interval(F(1,239))
    # Machin identity, with the quadrant fixed by 0 < 4 atan(1/5) < 1.
    z=(5+sp.I)**4*(239-sp.I)
    re,im=sp.expand(z).as_real_imag()
    assert re==im and re>0
    pi_quarter=(4*t5[0]-t239[1],4*t5[1]-t239[0])
    gaussian_witness((22,86),(102,17),half_log_two(),pi_quarter,10693,F(26,10**6))
    # Sharpness counterexamples: for a=-2 in Q, every branch has imaginary
    # part of magnitude >= pi > 1; the clipped real-place distance is one.
    assert 4*pi_quarter[0] > 1
    # With no denominator primes, the Gaussian integers are discrete. This
    # branch has modulus <1, hence |gamma|>=2 implies |gamma-log(1+i)|>1.
    assert half_log_two()[1]**2+pi_quarter[1]**2 < 1
    # (2+i)^2/5=(3+4i)/5, and 2 atan(1/2) is in (0,pi/2).
    assert sp.expand((2+sp.I)**2)==3+4*sp.I
    lo,hi=atan_interval(F(1,2))
    gaussian_witness((0,51),(55,0),(0,0),(2*lo,2*hi),3025,F(23,10**6))
    assert (sp.Integer(3)**2+4**2)==25
    # Q(i) has precisely {±1,±i} as roots of unity.
    torsion = {sp.I**j for j in range(12)}
    assert len(torsion)==4 and (3+4*sp.I)/5 not in torsion


def ord_two(n):
    assert n
    return (n & -n).bit_length()-1


def phi_product_mod(u,v,modulus):
    """(a+b*phi)(c+d*phi) in the integral basis, phi**2=phi+1."""
    a,b=u
    c,d=v
    return ((a*c+b*d)%modulus,(a*d+b*c+b*d)%modulus)


def inert_golden_ratio():
    precision=45
    modulus=2**(precision+1)
    # log(phi)=log(phi**6)/6, phi**6=5+8*phi. Terms of log(1+t)
    # at j>=precision+1 vanish modulo 2**(precision+1) since ord(t)=2.
    t=(4,8)
    extra=(precision.bit_length()+1)
    work=modulus*2**extra
    numerator=t
    total=[0,0]
    for j in range(1,precision+1):
        loss=2**ord_two(j)
        assert 2**extra>=loss and all(v%loss==0 for v in numerator)
        odd_inverse=pow(j//loss,-1,modulus)
        for i in range(2):
            total[i]=(total[i]+(-1)**(j-1)*(numerator[i]//loss)*odd_inverse)%modulus
        numerator=phi_product_mod(numerator,t,work)
    assert all(value%2==0 for value in total)
    logs=[(value//2)*pow(3,-1,2**precision)%2**precision for value in total]
    # Exact conjugation gives log(phi)=c*sqrt(5), sqrt(5)=2*phi-1.
    c=-logs[0] % 2**precision
    assert (2*c-logs[1])%2**precision==0 and ord_two(c)==1
    assert min(ord_two((13*logs[0]+14)%2**precision),
               ord_two((13*logs[1]-28)%2**precision))==17
    # 13 is a unit locally. Globally Norm(14*sqrt(5))=-980, coprime
    # to 13^2. Both archimedean absolute values of 14*sqrt(5) exceed 13.
    height=max(5*14**2,13**2)
    assert height==980 and gcd(height,13**2)==1 and F(1,2**34)<F(1,height**2)
    # An algebraic integer illustrates the smooth-denominator regime.
    assert ord_two((c+314)%2**precision)==12
    assert 5*314**2==492980 and F(1,2**24)<F(1,492980)
    # For the rational-subfield distance, the non-scalar coefficient of log
    # has v_2=2. The basis (1,phi) is integral with independent residues mod 2.
    assert ord_two(logs[1])==2 and all((u*u-u-1)%2 for u in range(2))
    phi=(1+sp.sqrt(5))/2
    assert sp.simplify(phi**2-phi-1)==0
    assert sp.expand((1+sp.I)*(1-sp.I))==2
    print("Inert Q_2(phi): v_2(log(phi)-14*sqrt(5)/13)=17, H_K=980; "
          "dist(log(phi),Q_2)=1/4. Integral witness -314*sqrt(5) has order 12 and H_K=492980.")


def non_principal_minor():
    """Two centres, four weighted jet rows per centre; a genuine original-column minor."""
    # The gcd ideal (2,1+s), s^2=-5, has index two by the minors of its
    # Z-module generators. x^2+5y^2=2 is insoluble, so it is nonprincipal.
    generators=[(2,0),(0,2),(1,1),(-5,1)]
    index=gcd(*(abs(a*d-b*c) for (a,b),(c,d) in combinations(generators,2)))
    assert index==2 and all(x*x+5*y*y!=2 for x,y in product(range(-2,3),repeat=2))
    # Minkowski representative norm <= 2 sqrt(20)/pi < 3; only one ideal
    # above 2 of norm 2 since (x^2+5) mod 2 has a unique root. Thus h_K=2.
    assert 80 < 81 and [z for z in range(2) if (z*z+5)%2==0]==[1]
    assert max(6,4)==6 and F(6,index)==3  # M_infty^2=6; H_K=3 exactly
    # At the unique prime above 2, ord_P(1+s)=1 and ord_P(2)=2
    # (squared absolute values are 2^{-ord_P}). Test a normalized unit log
    # x=log_2(9): on 1+8Z_2 the log is an isometry, so ord_P(x)=6.
    # Thus beta0+beta1*x has ord_P=1 and x-gamma has ord_P=-1.
    ord_beta0 = ord_two(6)       # residue degree one, unique prime over 2
    ord_beta1 = 2*ord_two(2)
    ord_log = 2*ord_two(9-1)
    assert ord_beta0 < ord_beta1+ord_log and ord_beta0-ord_beta1 < ord_log
    assert F(1,2**ord_beta0) <= min(1,F(2**(ord_beta1-ord_beta0)))
    K=sp.QQ.algebraic_field(sp.sqrt(-5))
    s=K.unit
    torus=(K.one+s)/K(3)
    beta0,beta1=K.one+s,K(2)
    gamma=-beta0/beta1
    rows=list(product(range(2),((0,0),(1,0),(2,0),(0,1))))
    # Reorder original columns so the minor actually sees the additive shifts.
    columns=[(0,2),(1,1),(0,1),(1,2),(0,3),(2,1),(0,0),(1,0),(2,0),(3,0)]
    def entry(J,ell,q,y_power,x_power):
        if q>x_power:
            return K.zero
        e=x_power-q
        shift=J*gamma
        additive=[shift**e,K.zero,K.zero]
        if e:
            additive[1]=e*shift**(e-1)
            additive[2]=-additive[1]/K(2)
        if e>=2:
            additive[2]+=comb(e,2)*shift**(e-2)
        coeff=sum((comb(y_power,j)*additive[ell-j]
                   for j in range(min(ell,y_power)+1)),K.zero)
        return torus**(J*y_power)*comb(x_power,q)*coeff
    raw=[[entry(J,ell,q,x,y) for x,y in columns] for J,(ell,q) in rows]
    mat=DomainMatrix(raw,(len(rows),len(columns)),K)
    reduced,pivots=mat.rref()
    assert len(pivots)==len(rows)
    minor=mat.extract(range(len(rows)),pivots)
    det=minor.det()
    # D_torus=3, beta1=2, lcm(1,2)=2; multiply column by 3^x*4^y,
    # row by 4^(-q). The second scaling clears the quadratic log coefficient.
    cleared=[[raw[i][j]*3**columns[j][0]*4**columns[j][1]/K(4**rows[i][1][1])
              for j in pivots] for i in range(len(rows))]
    for row in cleared:
        assert all(all(coef.denominator==1 for coef in val.to_list()) for val in row)
    Z=DomainMatrix(cleared,(len(rows),len(rows)),K).det()
    xsum=sum(columns[j][0] for j in pivots)
    ysum=sum(columns[j][1] for j in pivots)-sum(q for _,(_,q) in rows)
    assert Z and Z==det*3**xsum*4**ysum
    value=K.to_sympy(Z)
    norm=sp.expand(value*sp.conjugate(value))
    assert norm.is_Integer and norm>0
    print(f"Nonprincipal gcd ideal index {index}, H_K=3; 8x8 minor {K.to_sympy(det)}, "
          f"integral Z={value}, norm={norm}.")


# Quadratic entries are pairs (a,b) representing a+b*sqrt(2).
# All coefficients below are integral after the invertible substitution
# t_j -> 2 t_j, U_i -> 2 U_i in the local parameters.
def _jet_add(x, y):
    return x[0] + y[0], x[1] + y[1]


def _jet_mul(x, y):
    return x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def _jet_scale(c, x):
    return c*x[0], c*x[1]


def _jet_product(left, right):
    """Multiply two exact local series modulo total degree three."""
    out = {}
    for alpha, x in left.items():
        for beta, y in right.items():
            if len(alpha) + len(beta) <= 2:
                key = tuple(sorted(alpha + beta))
                out[key] = _jet_add(out.get(key, (0,0)), _jet_mul(x, y))
    return {key: x for key,x in out.items() if x != (0,0)}


def _jet_chart(bases, slopes, centre):
    """Genuine chart at (bases**centre, centre*(1,...,m)), both torus and shifts."""
    n = len(bases)
    factors = []
    for j,base in enumerate(bases):
        value = base**centre
        factors.append({(): (value,0), (j,): (2*value,0)})
    for i,row in enumerate(slopes):
        # log(1+2t_n) - sum r_ij log(1+2t_j), with distinct shifts.
        chart = {(): (centre*(i+1),0), (n+i,): (2,0)}
        for j, coefficient in enumerate([_jet_scale(-1,r) for r in row] + [(1,0)]):
            chart[(j,)] = _jet_scale(2,coefficient)
            chart[(j,j)] = _jet_scale(-2,coefficient)
        factors.append(chart)
    return factors


def _jet_matrix(bases, slopes):
    from itertools import combinations_with_replacement
    variables = range(len(bases)+len(slopes))
    # Same cutoff H=5 in the column and jet spaces. W=1 everywhere;
    # V=2 everywhere (torus jet weight 2, additive theta=1/2).
    columns = [alpha for degree in range(6)
               for alpha in combinations_with_replacement(variables, degree)]
    rows = [alpha for degree in range(3)
            for alpha in combinations_with_replacement(variables, degree)]
    result = []
    for centre in (0,1):
        chart = _jet_chart(bases, slopes, centre)
        expansions = {(): {(): (1,0)}}
        for alpha in columns[1:]:
            expansions[alpha] = _jet_product(expansions[alpha[:-1]], chart[alpha[-1]])
        result.extend([[expansions[alpha].get(label,(0,0)) for alpha in columns]
                       for label in rows])
    return result


def _certify_jet_rank(matrix):
    """Find an original full-row minor by exact reduction Z[sqrt(2)] -> F_1009."""
    import sympy as sp
    p = 1009
    root = int(sp.sqrt_mod(2,p))
    assert sp.isprime(p) and root*root % p == 2
    residue = [[(a+b*root)%p for a,b in row] for row in matrix]
    reduced = [row[:] for row in residue]
    pivots = []
    det = 1
    rows, cols = len(matrix), len(matrix[0])
    for col in range(cols):
        k = len(pivots)
        pivot = next((i for i in range(k,rows) if reduced[i][col]),None)
        if pivot is None:
            continue
        if pivot != k:
            reduced[k], reduced[pivot] = reduced[pivot], reduced[k]
            det = -det
        pivot_value = reduced[k][col]
        det = det*pivot_value % p
        inverse = pow(pivot_value,-1,p)
        for i in range(k+1,rows):
            factor = reduced[i][col]*inverse % p
            if factor:
                reduced[i] = [(a-factor*b)%p for a,b in zip(reduced[i],reduced[k])]
        pivots.append(col)
        if len(pivots) == rows:
            break
    assert len(pivots) == rows and det != 0
    # Verify the specified minor independently via SymPy's exact finite field.
    from sympy.polys.matrices import DomainMatrix
    field = sp.GF(p)
    minor = DomainMatrix.from_list([[residue[i][j] for j in pivots]
                                   for i in range(rows)],field)
    assert int(minor.det()) % p == det % p
    return rows, cols, root, det


def verify_irrational_jet_ranks():
    """Decoy 6. Characteristic-zero ranks certified by nonzero minor residues."""
    import sympy as sp
    s = sp.sqrt(2)
    case_a = [[(0,1)],[(1,1)]]
    case_b = [[(0,1)],[(0,1)]]
    case_c = [[(1,-t),(t,0)] for t in (1,2,3)]
    configs = [('distinct', (2,3),case_a),('coincident slopes',(2,3),case_b),
               ('K-hyperplane',(2,3,5),case_c)]
    for name,bases,slopes in configs:
        n = len(bases)
        row_operator = sp.Matrix([[-(a+b*s) for a,b in row]+[1] for row in slopes])
        rational_rows = []
        for row in row_operator.tolist():
            rational_rows.extend([[sp.expand(x).coeff(s,i) for x in row] for i in (0,1)])
        assert sp.Matrix(rational_rows).rank() == n  # common rational residue kernel zero
        if n == 3:
            assert row_operator.rank() == 2
            assert row_operator * sp.Matrix([1,s,1]) == sp.zeros(3,1)
        elif name == 'coincident slopes':
            assert row_operator.rank() == 1
        rows, cols, root, det = _certify_jet_rank(_jet_matrix(bases,slopes))
        print(f'{name}: {rows} x {cols}, rank {rows}, original minor {det} '
              f'mod 1009 (sqrt(2) -> {root}).')


def main():
    certify_parameters()
    gaussian_examples()
    inert_golden_ratio()
    non_principal_minor()
    verify_irrational_jet_ranks()


if __name__=="__main__":
    main()
