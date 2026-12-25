"""Numbers and paths for Chapter 10 of A3: ions between four rods, and ions in a race.

The model of the rods is the equation of Mathieu for perfect fields: x'' + (a - 2q cos 2s) x = 0 with s = (angular frequency)*t/2,
and the same with -a and -q for the other pair of rods. All voltages are between one pair of rods and the middle.
"""

from math import cos, pi, sin, sqrt

U_KG = 1.66053906660e-27
E = 1.602176634e-19
KB = 1.380649e-23
CAFFEINE = 195.0877
R0 = 4e-3  # m, from the middle to a rod
FREQ = 1.5e6  # Hz


def q_of(mz, v, r0=R0, f=FREQ):
    return 4 * E * v / (mz * U_KG * r0**2 * (2 * pi * f) ** 2)


def a_of(mz, u, r0=R0, f=FREQ):
    return 8 * E * u / (mz * U_KG * r0**2 * (2 * pi * f) ** 2)


def _step(x, v, s, h, a, q):
    def acc(s, x):
        return -(a - 2 * q * cos(2 * s)) * x

    k1x, k1v = v, acc(s, x)
    k2x, k2v = v + h / 2 * k1v, acc(s + h / 2, x + h / 2 * k1x)
    k3x, k3v = v + h / 2 * k2v, acc(s + h / 2, x + h / 2 * k2x)
    k4x, k4v = v + h * k3v, acc(s + h, x + h * k3x)
    return x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x), v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)


def trace(a, q, n=160):
    """Sum of the diagonal of the matrix for one swing: the motion stays small when it lies between -2 and 2."""
    h = pi / n
    out = 0.0
    for x, v, pick in ((1.0, 0.0, 0), (0.0, 1.0, 1)):
        s = 0.0
        for _ in range(n):
            x, v = _step(x, v, s, h, a, q)
            s += h
        out += (x, v)[pick]
    return out


def _bisect(fn, lo, hi, n=44):
    flo = fn(lo)
    for _ in range(n):
        mid = (lo + hi) / 2
        fm = fn(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def left_edge(q):
    """Largest a at this q before the steady voltage draws the ion to the second pair of rods."""
    return _bisect(lambda a: trace(-a, -q) - 2, 0.0, 0.5)


def right_edge(q):
    """Largest a at this q before the swing throws the ion to the first pair of rods."""
    return _bisect(lambda a: trace(a, q) + 2, 0.0, 0.9 if q < 0.45 else 0.95 - 0.9 * q + 0.15)


def path(mz, u, v, swings, start=0.1, n=60, phase=0.0, vx=0.0, vy=0.0):
    """Path in parts of R0: lists of swings, x, y. It ends when the ion touches a rod."""
    a, q = a_of(mz, u), q_of(mz, v)
    h = pi / n
    s = phase * pi
    x, wx, y, wy = start, vx, start, vy
    ts, xs, ys = [0.0], [x], [y]
    for i in range(int(swings * n)):
        x, wx = _step(x, wx, s, h, a, q)
        y, wy = _step(y, wy, s, h, -a, -q)
        s += h
        ts.append((i + 1) / n)
        xs.append(x)
        ys.append(y)
        if abs(x) >= 1 or abs(y) >= 1:
            break
    return ts, xs, ys


def flight(mz, metre=1.0, volt=20000.0):
    """Time in seconds for an ion with this m/z after one push."""
    return metre * sqrt(mz * U_KG / (2 * E * volt))


def mean_way(pascal, target=0.5e-18, kelvin=298.15):
    return KB * kelvin / (sqrt(2) * target * pascal)
