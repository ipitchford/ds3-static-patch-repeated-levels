#!/usr/bin/env python3
"""Checks for "How should the repeated levels of the de Sitter static-patch spectrum be counted?"

Run from this folder:  python verify.py      (Python >= 3.9, mpmath 1.3)
Certified statements use exact rational or interval arithmetic; the remaining
floating-point diagnostics carry explicit tolerances.  Every failed check raises
SystemExit with a message (no assert statements, so -O does not disable them).
"""

import math
from fractions import Fraction as F

import mpmath as mp
from mpmath import iv


def check(condition, message):
    if not condition:
        raise SystemExit('CHECK FAILED: ' + message)



def mobius(n):
    result = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            result = -result
        p += 1
    return -result if n > 1 else result


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def coeff(n):
    return sum(d * mobius(d) for d in divisors(n))


def theta_finite_part(t):
    return 1 - 6 / mp.sqrt(t) + mp.fsum(
        coeff(k) * mp.exp(-mp.pi * k * k / t) for k in range(1, 30)
    ) / mp.sqrt(t)


def contour_series(t):
    return 6 / mp.sqrt(t) + mp.fsum(
        (-4 * mp.pi / t) ** k * mp.factorial(k - 1) / mp.factorial(2 * k)
        * mp.zeta(2 * k) / mp.zeta(2 * k + 1)
        for k in range(1, 100)
    )


def contour_quadrature(t_values):
    # Independent evaluation on u=1/4+i v, using conjugate symmetry.
    # Compare mesh spacings with a shared integrand table.
    h = mp.mpf(1) / 32
    cutoff = 32
    sums = {stride: [mp.mpf(0) for _ in t_values] for stride in (1, 2)}
    last = int(cutoff / h)
    for j in range(last + 1):
        u = mp.mpf(1) / 4 + 1j * j * h
        kernel = mp.gamma(u) * mp.zeta(2 * u) / mp.zeta(-2 * u)
        weight = mp.mpf('0.5') if j in (0, last) else 1
        values = [weight * mp.re(kernel * (mp.pi * t) ** (-u)) for t in t_values]
        for stride, accum in sums.items():
            if j % stride == 0:
                for i, value in enumerate(values):
                    accum[i] += value
    return {stride: [s * h * stride / mp.pi for s in values]
            for stride, values in sums.items()}


def arctan_bounds(q):
    # Successive partial sums of the alternating arctangent expansion.
    partial = sum(F((-1) ** j, (2*j+1)*q**(2*j+1)) for j in range(18))
    return partial, partial + F(1, 37*q**37)


def pi_bounds():
    a, b = arctan_bounds(5)
    c, d = arctan_bounds(239)
    return 16*a - 4*d, 16*b - 4*c


def sqrt_bounds(n):
    scale = 10**20
    lower = math.isqrt(n * scale**2)
    return F(lower, scale), F(lower + 1, scale)


def zeta_bounds(s):
    # Fixed-point lower summands, upper rounding error, integral-test tail.
    N, scale = 128, 10**24
    total = F(sum(scale // n**s for n in range(1, N + 1)), scale)
    return (total + F(1, (s-1)*(N+1)**(s-1)),
            total + F(N, scale) + F(1, (s-1)*N**(s-1)))


def series_enclosure(t, N=24):
    # Bound each of the first N terms with exact rational arithmetic.
    pil, piu = pi_bounds()
    sl, su = sqrt_bounds(t)
    low, high = 6/su, 6/sl
    last_upper = 0
    for k in range(1, N+1):
        zl, zu = zeta_bounds(2*k)
        dl, du = zeta_bounds(2*k+1)
        weight = F(math.factorial(k-1), math.factorial(2*k))
        lo = weight*(4*pil/t)**k * zl/du
        hi = weight*(4*piu/t)**k * zu/dl
        if k % 2:
            low, high = low-hi, high-lo
        else:
            low, high = low+lo, high+hi
        last_upper = hi
    # zeta(2k)/zeta(2k+1)=sum phi(n)/n^(2k+1) decreases with k.
    # Successive absolute terms have ratio less than pi/(t*k).
    q = piu/(t*N)
    check(q < 1, 'series tail ratio')
    tail = last_upper*q/(1-q)
    return low-tail, high+tail


def show_outward(lo, hi, digits=7):
    scale = 10**digits
    left = math.floor(lo*scale)/scale
    right = math.ceil(hi*scale)/scale
    return f'[{left:.{digits}f}, {right:.{digits}f}]'


def check_direct_dirichlet():
    # Test the genuine absolutely convergent double series before setting s=0.
    s, t, M = 4, 1, 180
    direct = sum(mobius(m)/m**s * sum(
        math.exp(-math.pi*t*(n/m)**2) for n in range(1, 5*m + 1)
    ) for m in range(1, M+1))
    poisson = ((1/(mp.sqrt(t)*mp.zeta(s-1)) - 1/mp.zeta(s))/2
               + mp.fsum(mp.exp(-mp.pi*k*k/t) * sum(
                   mobius(d)*mp.mpf(d)**(1-s) for d in divisors(k)
               ) for k in range(1, 25)) / mp.sqrt(t))
    # Denominator tail from decreasing Gaussian sum <= m/(2 sqrt(t)).
    # Numerator tail <= m integral_5^infty exp(-pi*t*x*x) dx.
    error = 1/(2*mp.sqrt(t)*(s-2)*M**(s-2))
    error += mp.zeta(s-1)*mp.erfc(5*mp.sqrt(mp.pi*t))/(2*mp.sqrt(t))
    # Fourier tail k>=25 is below 1e-840 at these parameters.
    check(abs(direct-poisson) < error, 'Poisson formula at s=4')
    print(f'Dirichlet s=4, t=1: direct truncation {direct:.12f}, '
          f'Poisson {float(poisson):.12f}, truncation bound {float(error):.3g}')


def check_fibres():
    s, K = 4, 1500
    for b in (1, 2, 4, 6):
        direct = mp.fsum(mp.mpf(mobius(b*k))/(b*k)**s for k in range(1, K+1))
        prime_divisors = [p for p in divisors(b) if p > 1 and len(divisors(p)) == 2]
        exact = (mp.mpf(mobius(b))/b**s/mp.zeta(s)
                 / mp.fprod(1-mp.mpf(p)**(-s) for p in prime_divisors))
        check(abs(direct-exact) < mp.mpf(1)/(b**s*(s-1)*K**(s-1)), f'fibre formula b={b}')
        print(f'Reduced denominator {b}, regulated weight at s=4: '
              f'{float(exact):.12f}; checked against {K} terms')


def check_density_and_reciprocity():
    # Directly sum the totient kernel, independent of the Taylor coefficients.
    cutoff = 100000
    phi = list(range(cutoff + 1))
    for prime in range(2, cutoff + 1):
        if phi[prime] == prime:
            for j in range(prime, cutoff + 1, prime):
                phi[j] -= phi[j] // prime
    x = 0.5
    # Use 2 sin^2 in place of 1 - cos (no cancellation).
    partial = 12 - (4/x)*math.fsum(
        phi[n]/n * math.sin(math.pi*x/n)**2 for n in range(1, cutoff+1)
    )
    analytic_tail = math.pi**2 * x * 4 / cutoff
    check(-2.608 < partial-analytic_tail <= partial < -2.607, 'totient sieve W(1/2)')
    print(f'Totient sieve W(1/2): partial {partial:.9f}, '
          f'analytic truncation error <= {analytic_tail:.6g} (floating arithmetic).')

    # Two equally populated levels at energies 0 and 1 in scaled time.
    # Use midpoint quadrature and a Lipschitz bound for |K(y)-K(1/y)|.
    L, N = 100, 200000
    step = L/N
    def discrepancy(y):
        return abs(math.cos(y) - math.cos(1/y))/2
    mean = math.fsum(discrepancy(L+(j+0.5)*step) for j in range(N))/N
    quadrature_error = step*(1+L**(-2))/4
    finite_window_bound = 0.25/(2*L**2)+1/L
    check(abs(mean-0.5) < finite_window_bound + quadrature_error, 'two-level discrepancy')
    print(f'Two-level mean discrepancy, L={L}: {mean:.8f}; '
          f'limit 0.5, analytic window bound {finite_window_bound:.7f}.')


def check_interval_sign():
    # Certified: W(x) <= 12 - (4/x) sum_{n<=N} (phi(n)/n) sin^2(pi x/n) < -0.441 on [0.29, 0.68].
    # Dropped terms are nonnegative; sin^2(pi x/n) is unimodal on each subinterval, so its
    # minimum there is at an endpoint.
    iv.dps = 30
    N, K = 400, 390
    phi = list(range(N + 1))
    for p in range(2, N + 1):
        if phi[p] == p:
            for j in range(p, N + 1, p):
                phi[j] -= phi[j] // p
    lo, hi = F(29, 100), F(68, 100)
    worst = None
    for k in range(K):
        x0 = lo + (hi - lo) * k / K
        x1 = lo + (hi - lo) * (k + 1) / K
        X0 = iv.mpf(x0.numerator) / x0.denominator
        X1 = iv.mpf(x1.numerator) / x1.denominator
        total = iv.mpf(0)
        for n in range(1, N + 1):
            s0 = iv.sin(iv.pi * X0 / n) ** 2
            s1 = iv.sin(iv.pi * X1 / n) ** 2
            low = min(s0.a, s1.a)
            total += iv.mpf(phi[n]) / n * iv.mpf([low, low])
        upper = (12 - 4 * total / X1).b
        worst = upper if worst is None or upper > worst else worst
    check(worst < mp.mpf('-0.441'), 'interval sign certificate')
    print(f'Interval certificate: W(x) < {float(worst):.5f} < -0.441 on [0.29, 0.68] '
          f'({K} subintervals, N={N}).')


def check_maloney_witten():
    # Exact identity in k: coefficients of pi^3/zeta(3) and pi/zeta(3) as (a + b k).
    def lin(a, b):
        return (F(a), F(b))
    def add(u, v):
        return (u[0] + v[0], u[1] + v[1])
    def scale(c, u):
        return (c * u[0], c * u[1])
    def w1(kappa_pair, kappa_spin):
        # E(kappa,0): 2 pi^3 kappa/(3 zeta3) y^(-1/2); E(kappa,+-1): 4 pi kappa/zeta3 each.
        pi3 = scale(F(2, 3), add(*kappa_pair))
        pi1 = scale(F(-8), kappa_spin)
        return pi3, pi1
    correct = w1((lin(F(-1, 12), 2), lin(F(-2) - F(1, 12), 2)), lin(F(-1) - F(1, 12), 2))
    printed = w1((lin(F(-1, 12), 2), lin(F(2) - F(1, 12), 2)), lin(F(1) - F(1, 12), 2))
    # Target (pi^3 - 6 pi)(24k + r)/(9 zeta3).
    def target(r):
        return (scale(F(1, 9), lin(r, 24)), scale(F(-6, 9), lin(r, 24)))
    check(correct == target(-13), 'corrected MW shifts give 24k-13')
    check(printed == target(11), 'printed MW shifts give 24k+11')
    # Godet (3.70), m=1, c=24k: 2 pi (c-13)(zeta2 - 1)/(3 zeta3) = (pi^3-6pi)(24k-13)/(9 zeta3).
    godet = (scale(F(2, 18), lin(-13, 24)), scale(F(-2, 3), lin(-13, 24)))
    check(godet == target(-13), 'Godet coefficient')
    # y^(-2) coefficient (times zeta(5)): polynomials in k stored as {power: Fraction}, separately for pi^6 and pi^2.
    def pmul(u, v):
        out = {}
        for i, x in u.items():
            for j, y in v.items():
                out[i + j] = out.get(i + j, 0) + x * y
        return out
    def padd(*ps):
        out = {}
        for p in ps:
            for i, x in p.items():
                out[i] = out.get(i, 0) + x
        return {i: x for i, x in out.items() if x != 0}
    def pscale(c, u):
        return {i: c * x for i, x in u.items()}
    def kap(shift):
        return {0: F(shift) - F(1, 12), 1: F(2)}
    def w2(s0, s2, s1):
        k0, k2, k1 = kap(s0), kap(s2), kap(s1)
        pi6 = pscale(F(4, 135), padd(pmul(k0, k0), pmul(k2, k2)))
        pi2 = pscale(F(-8, 3), padd(pscale(F(2), pmul(k1, k1)), {0: F(-1)}))
        return pi6, pi2
    printed2 = w2(0, 2, 1)
    correct2 = w2(0, -2, -1)
    mw_printed = ({0: F(265, 2430), 1: F(528, 2430), 2: F(576, 2430)},
                  {0: F(-4410, 2430), 1: F(-47520, 2430), 2: F(-51840, 2430)})
    godet_w2 = ({0: F(313, 2430), 1: F(-624, 2430), 2: F(576, 2430)},
                {0: F(-8730, 2430), 1: F(56160, 2430), 2: F(-51840, 2430)})
    check(printed2 == mw_printed, 'printed MW shifts reproduce printed y^-2 coefficient')
    check(correct2 == godet_w2, 'corrected MW shifts give Godet w_2')
    print('Cusp coefficients: corrected Maloney-Witten shifts give (pi^3-6pi)(24k-13)/(9 zeta(3)) and Godet w_2 (3.70); '
          'printed shifts give 24k+11 and the printed y^-2 coefficient.')


def check_atoms():
    iv.dps = 30
    for alpha in (10, 100, 1000):
        a = iv.mpf(alpha)
        lam = 2 / (a + iv.sqrt(a * a + 4))
        c = iv.sqrt(lam * (4 + a * a) / a)
        check(c.a > 1 and c.b < iv.mpf('1.016').a, f'c(alpha) bounds alpha={alpha}')
        for m in range(1, 50):
            pos = c / m
            check(pos.b < iv.mpf('0.36').a or pos.a > iv.mpf('0.48').b, f'atom in window alpha={alpha} m={m}')
        print(f'alpha={alpha}: c(alpha) in [{float(c.a):.6f}, {float(c.b):.6f}]; '
              f'atoms c/m avoid (0.36, 0.48).')


def W_taylor_coefficients(J=200):
    return [2 * (-1) ** j * (2 * mp.pi) ** (2 * j) * mp.zeta(2 * j) / (mp.factorial(2 * j) * mp.zeta(2 * j + 1))
            for j in range(1, J)]


def W_taylor(x, coeffs):
    return 12 + mp.fsum(cj * x ** (2 * j - 1) for j, cj in enumerate(coeffs, start=1))


def check_physical():
    # Theorem 4.1(i) at alpha=2, T=2 pi (y=1): t = 1/Qtilde^2 = (2+2i)/8.
    old = mp.mp.dps
    mp.mp.dps = 80
    alpha = 2
    t = mp.mpc(2, alpha) / (4 + alpha ** 2)
    series = contour_series(t)
    coeffs = W_taylor_coefficients()
    integral = mp.quad(lambda x: W_taylor(x, coeffs) * mp.exp(-mp.pi * t * x * x), mp.linspace(0, 9, 19))
    diff = abs(series - integral)
    # Independent of the Taylor coefficients: the vertical integral (original contour) at complex t,
    # s = 1/2 + i v, F(s) * (1/2)(pi t)^(-s/2) Gamma(s/2) / (2 pi), trapezoid on |v| <= 60.
    mp.mp.dps = 30
    h = mp.mpf(1) / 16
    total = mp.mpc(0)
    J = int(60 / h)
    for j in range(-J, J + 1):
        sv = mp.mpf(1) / 2 + 1j * j * h
        wgt = mp.mpf('0.5') if abs(j) == J else 1
        total += wgt * mp.zeta(sv) / mp.zeta(-sv) * (mp.pi * t) ** (-sv / 2) * mp.gamma(sv / 2) / 2
    contour = total * h / (2 * mp.pi)
    diff2 = abs(contour - series)
    mp.mp.dps = old
    check(diff < mp.mpf('1e-12'), 'physical-coupling representation (Taylor quadrature)')
    check(diff2 < mp.mpf('1e-8'), 'physical-coupling representation (vertical contour)')
    print(f'Physical coupling alpha=2, T=2pi: C(t) = {mp.nstr(series, 12)} from the series; '
          f'quadrature of truncated-Taylor W against the real-time exponential on [0,9] differs by {float(diff):.1e} '
          f'(tolerance 1e-12); vertical contour at complex t differs by {float(diff2):.1e} (tolerance 1e-8). Not certified.')


def main():
    mp.mp.dps = 35
    expected = [1,-1,-2,-1,-4,2,-6,-1,-2,4,-10,2]
    check([coeff(n) for n in range(1, 13)] == expected, 'A(k) table')
    # A finite grid character sum, evaluated directly rather than by divisors.
    for k in (1, 2, 6, 13, 17):
        M = 30
        value = sum(mobius(m)*sum(mp.exp(2j*mp.pi*k*r/m) for r in range(m))
                    for m in range(1, M+1))
        check(abs(value-coeff(k)) < mp.mpf('1e-29'), f'grid sum k={k}')
    print('Fourier coefficients k=1..12:', expected)
    print('Direct grid sums through denominator 30 passed for k=1,2,6,13,17.')
    check_fibres()
    check_direct_dirichlet()
    check_density_and_reciprocity()

    # Dropping n>5 gives an upper bound at x=1/2 since each term is nonpositive.
    rad2, rad5 = sqrt_bounds(2), sqrt_bounds(5)
    sign_bound = 12 - 8 - 2 - F(4,3) - (2-rad2[1]) - F(16,5)*(1-(1+rad5[1])/4)
    check(sign_bound < F(-5302,10000), 'five-term witness')
    print(f'Five-term witness: W(1/2) < {math.ceil(sign_bound*10**6)/10**6:.6f}.')

    ts = (1, 2)
    quadratures = contour_quadrature(ts)
    boxes = {}
    for i, t in enumerate(ts):
        c, d = contour_series(t), theta_finite_part(t)
        fine, coarse = quadratures[1][i], quadratures[2][i]
        check(abs(fine-c) < mp.mpf('1e-15') and abs(coarse-c) < mp.mpf('1e-9'), f'contour quadrature t={t}')
        boxes[t] = series_enclosure(t)
        lo, hi = boxes[t]
        check(lo <= F(mp.nstr(c, 30)) <= hi, f'enclosure t={t}')
        print(f't={t}: C (vertical contour, mesh 1/32) = {float(fine):.12f}; '
              f'C (independent power series) = {float(c):.12f}; D = {float(d):.12f}')
        print(f'     Coarser mesh 1/16 difference {float(abs(coarse-fine)):.3g}; '
              f'certified C(t) in {show_outward(lo,hi)}')
    diff_lower = boxes[2][0]-boxes[1][1]
    diff_upper = boxes[2][1]-boxes[1][0]
    check(diff_lower > F(10224,100000) and diff_upper < F(10273,100000), 'certified increase')
    print('Certified increase C(2)-C(1) in', show_outward(diff_lower,diff_upper))
    check_interval_sign()
    check_atoms()
    check_maloney_witten()
    check_physical()
    print('All checks passed.')


if __name__ == '__main__':
    main()
