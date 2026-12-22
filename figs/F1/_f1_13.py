"""Shared by the figures of F1, Chapter 13: the colours, the balance of the charges of two acids, and the ways to its root.

h is the concentration of H3O+ as a pure number of mol/L. The constants are those of the dataset of IUPAC (iupac2026).
Each number that the text gives is checked here or in the figure with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
PLUS = "#B3471B"         # plus charge, or "too high"; red-brown
MINUS = "#2F6690"        # minus charge, or "too low"; blue
ROOT = "#0F6868"         # the answer; green
FOURTH = "#5B3E8C"       # a fourth thing; violet

KW = 1e-14
C_ACETIC, KA = 0.10, 10 ** -4.76                       # mol/L, ethanoic acid (iupac2026)
C_LEMON = 0.25                                         # mol/L of citric acid in lemon juice (penniston2008)
CITRIC = (2.96, 4.38, 5.68)                            # pKa, 20 C, 0.1 mol/L of salt (iupac2026)
assert f"{KA:.2e}" == "1.74e-05"


def halve(up, lo, hi, n):
    """n halvings of the interval lo to hi. up(x) says whether the answer lies above x. Gives (lo, hi, guess, verdict)."""
    out = []
    for _ in range(n):
        m = (lo + hi) / 2
        go = up(m)
        out.append((lo, hi, m, go))
        lo, hi = (m, hi) if go else (lo, m)
    return out


# ------------------------------------------------------------------------------- ethanoic acid, one proton
def minus_acetic(h):
    return KA * C_ACETIC / (h + KA) + KW / h


def over(h):
    """The plus charge less the minus charge, in mol/L."""
    return h - minus_acetic(h)


H_ACETIC = halve(lambda h: over(h) < 0, 1e-7, 0.1, 80)[-1][2]
PH_ACETIC = -math.log10(H_ACETIC)
assert f"{H_ACETIC:.4e}" == "1.3096e-03" and round(PH_ACETIC, 3) == 2.883


# ------------------------------------------------------------------------------- citric acid, three protons
def forms(h, pk=CITRIC):
    """The shares of the four forms, from the whole acid to the ion with three charges."""
    w, out = 1.0, [1.0]
    for p in pk:
        w *= 10 ** -p / h
        out.append(w)
    total = sum(out)
    return [x / total for x in out]


def charge(h, pk=CITRIC):
    """The mean charge of one citrate, without its sign: from 0 to 3."""
    return sum(j * x for j, x in enumerate(forms(h, pk)))


def lemon_ph(per_acid, c=C_LEMON, pk=CITRIC):
    """The pH with per_acid moles of sodium for each mole of citric acid, by halving."""
    def up(p):
        h = 10 ** -p
        return h + per_acid * c > c * charge(h, pk) + KW / h
    return halve(up, 0, 14, 60)[-1][2]


SODA = (0, 0.5, 1, 1.5, 2, 2.5, 3)
LEMON = [lemon_ph(n) for n in SODA]
assert [f"{p:.2f}" for p in LEMON] == ["1.79", "2.92", "3.67", "4.37", "5.03", "5.73", "9.54"]


# ------------------------------------------------------------------------------- tangents; here x is in mmol/L
def newton(f, slope, x, n):
    out = [x]
    for _ in range(n):
        x = x - f(x) / slope(x)
        out.append(x)
    return out


K, KC = 1000 * KA, 1e6 * KA * C_ACETIC                 # mmol/L and (mmol/L)^2


def quad(x):
    """Ethanoic acid without the hydroxide, x in mmol/L."""
    return x * x + K * x - KC


def quad_slope(x):
    return 2 * x + K


def cubic(x):
    """The whole balance, multiplied out."""
    return x ** 3 + K * x * x - (1e-8 + KC) * x - 1e-8 * K


def cubic_slope(x):
    return 3 * x * x + 2 * K * x - (1e-8 + KC)


ROOT_Q = (-K + math.sqrt(K * K + 4 * KC)) / 2
assert f"{K:.5f} {KC:.3f} {ROOT_Q:.4f}" == "0.01738 1.738 1.3096"
FROM_3 = newton(quad, quad_slope, 3.0, 5)
assert [f"{x:.4f}" for x in FROM_3[1:5]] == ["1.7845", "1.3725", "1.3110", "1.3096"]
for _a, _b in zip(FROM_3, FROM_3[1:]):                 # the error is squared, der:num-double
    assert abs((_b - ROOT_Q) - (_a - ROOT_Q) ** 2 / quad_slope(_a)) < 1e-12


# ------------------------------------------------------------------------------- one mole of carbon dioxide, van der Waals
RT, GAS_A, GAS_B = 0.08314462618 * 300, 3.66, 0.0428   # L bar; L^2 bar/mol^2; L/mol


def pressure(v):
    return RT / (v - GAS_B) - GAS_A / v ** 2


def pressure_slope(v):
    return -RT / (v - GAS_B) ** 2 + 2 * GAS_A / v ** 3


GAS = newton(lambda v: pressure(v) - 50, pressure_slope, RT / 50, 4)
assert [f"{v:.4f}" for v in GAS] == ["0.4989", "0.3346", "0.3632", "0.3644", "0.3644"]


# ------------------------------------------------------------------------------- steps in time: y' = f(t, y), y a number
RATE = 0.0900                                          # per minute, N2O5 at 55 C (data/P2/daniels-johnston-1921)


def euler(f, y, t, dt, n):
    """n steps along the slope at the start of each step. Gives all n + 1 values."""
    out = [y]
    for i in range(n):
        y = y + dt * f(t + i * dt, y)
        out.append(y)
    return out


def heun(f, y, t, dt, n):
    """n steps along the mean of the slope at the start and the slope at the first landing."""
    out = [y]
    for i in range(n):
        a = f(t + i * dt, y)
        b = f(t + (i + 1) * dt, y + dt * a)
        y = y + dt * (a + b) / 2
        out.append(y)
    return out


def order_four(f, y, t, dt, n):
    """n steps of the method of Runge and Kutta with four slopes in each step."""
    out = [y]
    for i in range(n):
        s = t + i * dt
        a = f(s, y)
        b = f(s + dt / 2, y + dt * a / 2)
        d = f(s + dt / 2, y + dt * b / 2)
        e = f(s + dt, y + dt * d)
        y = y + dt * (a + 2 * b + 2 * d + e) / 6
        out.append(y)
    return out


def decay(_t, y):
    return -RATE * y


def end(method, n, total=10.0):
    return method(decay, 1.0, 0.0, total / n, n)[-1]


EXACT = math.exp(-0.9)
assert f"{EXACT:.4f}" == "0.4066"
assert [f"{end(euler, n):.4f}" for n in (1, 2, 5, 10, 20, 40, 100)] == ["0.1000", "0.3025", "0.3707", "0.3894", "0.3982", "0.4024", "0.4049"]
assert [f"{end(heun, n) - EXACT:.5f}" for n in (5, 10, 20)] == ["0.00227", "0.00053", "0.00013"]
assert f"{end(order_four, 5) - EXACT:.1e}" == "3.7e-06"


# ------------------------------------------------------------------------------- A to B to C in steps, the numbers of Section 7.4
K1, K2 = 0.10, 0.15                                    # per minute


def chain(dt, n, a=1.0, b=0.0, c=0.0):
    out = [(a, b, c)]
    for _ in range(n):
        go, on = K1 * a * dt, K2 * b * dt
        a, b, c = a - go, b + go - on, c + on
        out.append((a, b, c))
    return out


def chain_exact(t):
    a = math.exp(-K1 * t)
    b = K1 / (K2 - K1) * (math.exp(-K1 * t) - math.exp(-K2 * t))
    return a, b, 1 - a - b


# ------------------------------------------------------------------------------- a slow and a fast step: A to R to P, per second
SLOW, FAST = 0.10, 100.0


def pair_exact(t):
    a = math.exp(-SLOW * t)
    r = SLOW / (FAST - SLOW) * (math.exp(-SLOW * t) - math.exp(-FAST * t))
    return a, r, 1 - a - r


def pair_forward(dt, n):
    out = [(1.0, 0.0, 0.0)]
    for _ in range(n):
        a, r, p = out[-1]
        go, on = SLOW * a * dt, FAST * r * dt
        out.append((a - go, r + go - on, p + on))
    return out


def pair_backward(dt, n):
    out = [(1.0, 0.0, 0.0)]
    for _ in range(n):
        a, r, p = out[-1]
        a = a / (1 + SLOW * dt)
        r = (r + SLOW * dt * a) / (1 + FAST * dt)
        out.append((a, r, p + FAST * dt * r))
    return out


_a, _r, _p = pair_forward(0.025, 40)[-1]               # one second in steps that are a little too long
assert round(_a, 3) == 0.905 and round(_r) == -11068 and round(_p) == 11068 and abs(_a + _r + _p - 1) < 1e-9
assert [f"{1000 * s[1]:.3f}" for s in pair_backward(1.0, 2)[1:]] == ["0.900", "0.827"]
assert [f"{1000 * pair_exact(t)[1]:.3f}" for t in (1, 2)] == ["0.906", "0.820"]
