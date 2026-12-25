"""The two model maps of Chapter 13 and the balls that roll on them. Only numbers here; the drawings are in _o3_13.py.

Units: angstrom, picosecond, g/mol, kJ/mol. One g/mol (A/ps)^2 is 0.01 kJ/mol.

Map 1, "the road": three atoms A, B, C of 12 g/mol each in a row, with the energy formula of London, Eyring, Polanyi and Sato
(the same numbers for all three pairs). All numbers are chosen, none belongs to a substance.
Map 2, "the fork": a pass at x = 0 and a ridge behind it. x is the way over the pass, y goes across it.

`python3 _o3_13_model.py` prints the numbers that the chapter uses.
"""

from math import asin, atan2, cos, degrees, exp, hypot, pi, radians, sin, sqrt, tanh

UNIT = 0.01                                   # kJ/mol for one g/mol (A/ps)^2
R = 8.314462618e-3                            # kJ/(mol K)

# ---------------------------------------------------------------------------------------------- map 1: the road
DEPTH, WIDTH, LENGTH, SATO, ATOM = 300.0, 1.9, 1.2, 0.05, 12.0     # kJ/mol, 1/A, A, none, g/mol
SCALE = sqrt(3) / 2                           # for three equal masses: q1 = a + b/2, q2 = b sqrt(3)/2
MASS = 2 * ATOM / 3                           # the mass of the ball on the (q1, q2) map


def _pair(r):
    """Coulomb and exchange part of one pair, and their slopes."""
    u = exp(-WIDTH * (r - LENGTH))
    k = 1 / (4 * (1 + SATO))
    j = DEPTH * k * ((3 + SATO) * u * u - (2 + 6 * SATO) * u)
    x = DEPTH * k * ((1 + 3 * SATO) * u * u - (6 + 2 * SATO) * u)
    dj = -WIDTH * DEPTH * k * ((3 + SATO) * 2 * u * u - (2 + 6 * SATO) * u)
    dx = -WIDTH * DEPTH * k * ((1 + 3 * SATO) * 2 * u * u - (6 + 2 * SATO) * u)
    return j, x, dj, dx


def road(a, b):
    """The energy above the separate A and BC, and its slopes with a (from A to B) and b (from B to C)."""
    p, q, s = _pair(a), _pair(b), _pair(a + b)
    root = sqrt(max(0.5 * ((p[1] - q[1]) ** 2 + (q[1] - s[1]) ** 2 + (s[1] - p[1]) ** 2), 1e-12))
    v = p[0] + q[0] + s[0] - root + DEPTH
    def slope(dj, dx, one):
        return dj - dx * one / (2 * root)
    ga = slope(p[2], p[3], 2 * p[1] - q[1] - s[1]) + slope(s[2], s[3], 2 * s[1] - p[1] - q[1])
    gb = slope(q[2], q[3], 2 * q[1] - p[1] - s[1]) + slope(s[2], s[3], 2 * s[1] - p[1] - q[1])
    return v, ga, gb


def roll(energy, angle, a0=3.4, step=0.0005, longest=1.2):
    """A ball that starts in the valley of BC at a = a0 with this energy of motion in kJ/mol.
    The angle in degrees says how the start is shared: 0 is straight along the valley, 20 has a part across it.
    Gives the path [(t, a, b)], and "through", "back" or "inside"."""
    b0 = LENGTH
    q1, q2 = a0 + b0 / 2, SCALE * b0
    speed = sqrt(2 * energy * UNIT ** -1 / MASS)
    v1, v2 = -speed * cos(radians(angle)), speed * sin(radians(angle))
    path, t, end = [(0.0, a0, b0)], 0.0, "inside"
    _, ga, gb = road(a0, b0)
    n = 0
    while t < longest:
        # dV/dq1 = Va, dV/dq2 = (Vb - Va/2) / SCALE
        f1, f2 = -ga / UNIT ** 1 / MASS, -(gb - ga / 2) / SCALE / UNIT / MASS
        v1, v2 = v1 + f1 * step / 2, v2 + f2 * step / 2
        q1, q2 = q1 + v1 * step, q2 + v2 * step
        b = q2 / SCALE
        a = q1 - b / 2
        _, ga, gb = road(a, b)
        f1, f2 = -ga / UNIT / MASS, -(gb - ga / 2) / SCALE / UNIT / MASS
        v1, v2 = v1 + f1 * step / 2, v2 + f2 * step / 2
        t += step
        n += 1
        if n % 4 == 0:
            path.append((t, a, b))
        if b > a0:
            end = "through"
            break
        if a > a0 + 0.05:
            end = "back"
            break
    return path, end


def pass_of_road():
    """The pass lies at a = b, because the atoms are equal. Gives (distance, height)."""
    d = min((0.9 + 0.0005 * i for i in range(2400)), key=lambda r: road(r, r)[0])
    return d, road(d, d)[0]


# ---------------------------------------------------------------------------------------------- map 2: the fork
HILL, NARROW, DROP = 40.0, 0.5, 60.0          # kJ/mol, A, kJ/mol: the pass, its width, the way down behind it
STIFF, RIDGE = 60.0, 80.0                     # kJ/mol/A^2: across the pass, and across the ridge
FLOOR = 25.0                                  # kJ/mol/A^4: closes both valleys
BALL = 14.0                                   # g/mol
END = 3.0                                     # A: where the side is read


def _step(x, at, wide):
    u = tanh((x - at) / wide)
    return (1 + u) / 2, (1 - u * u) / (2 * wide)


def fork(x, y):
    """The energy above the pass, and its slopes with x and y."""
    g = exp(-(x / NARROW) ** 2)
    d, dd = _step(x, 1.0, 0.7)
    s, ds = _step(x, 0.9, 0.35)
    k, dk = STIFF - (STIFF + RIDGE) * s, -(STIFF + RIDGE) * ds
    v = HILL * (g - 1) - DROP * d + DROP * _step(0, 1.0, 0.7)[0] + k * y * y / 2 + FLOOR * y ** 4
    vx = -2 * x / NARROW ** 2 * HILL * g - DROP * dd + dk * y * y / 2
    return v, vx, k * y + 4 * FLOOR * y ** 3


def fall(vx, vy, y=0.0, x=0.0, step=0.001, longest=3.0):
    """A ball that leaves the pass with these speeds in A/ps. Gives the path and the side where it ends: "left" is y > 0."""
    path, t, n = [(0.0, x, y)], 0.0, 0
    _, gx, gy = fork(x, y)
    while t < longest and x < END:
        vx, vy = vx - gx * step / (2 * UNIT * BALL), vy - gy * step / (2 * UNIT * BALL)
        x, y = x + vx * step, y + vy * step
        _, gx, gy = fork(x, y)
        vx, vy = vx - gx * step / (2 * UNIT * BALL), vy - gy * step / (2 * UNIT * BALL)
        t += step
        n += 1
        if n % 5 == 0:
            path.append((t, x, y))
    path.append((t, x, y))
    return path, "left" if y > 0 else "right"


def _normal(p):
    """The value below which the share p of a normal distribution lies (halving, enough digits for a drawing)."""
    from math import erf
    lo, hi = -6.0, 6.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if (1 + erf(mid / sqrt(2))) / 2 < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def starts(n, temperature=298.15, slant=0.0):
    """n starts on the pass that fill the warm distribution evenly, without chance: (vx, vy, y).
    vx is the speed over the pass, y and vy are the swing across it. slant is the mean angle of the start in degrees."""
    rt = R * temperature
    v0 = sqrt(rt / (UNIT * BALL))
    wide = sqrt(rt / STIFF)
    out = []
    for i in range(n):
        u, w, z = (i + 0.5) / n, ((i + 0.5) * 0.6180339887498949) % 1, ((i + 0.5) * 0.7548776662466927) % 1
        vx = v0 * sqrt(-2 * _log(1 - u))
        vy = v0 * _normal(w) + sin(radians(slant)) / cos(radians(slant)) * v0 * sqrt(pi / 2)
        out.append((vx, vy, wide * _normal(z)))
    return out


def _log(x):
    from math import log
    return log(x)


def share(n, temperature=298.15, slant=0.0):
    """The share of the balls that end on the left side."""
    return sum(fall(vx, vy, y, step=0.002)[1] == "left" for vx, vy, y in starts(n, temperature, slant)) / n


if __name__ == "__main__":
    d, h = pass_of_road()
    print("road: pass at a = b =", round(d, 3), "height", round(h, 2), "far valley", round(road(1.2, 6)[0], 3))
    for e in (h * 0.8, 36, 40, 50, 60, 80, 120):
        print(" energy", round(e), {ang: roll(e, ang)[1][0] for ang in range(-40, 41, 5)})
    print("fork: energies on the way", [(x / 2, round(fork(x / 2, 0)[0], 1)) for x in range(-3, 7)])
    for x in (1.5, 2, 3):
        y = min((i / 1000 for i in range(1500)), key=lambda q: fork(x, q)[0])
        print(" valley at x", x, "y", y, round(fork(x, y)[0], 1))
    for s in (0, 5, 10, 15, 20, 25, 30, 40, 60):
        print(" slant", s, round(share(1000, slant=s), 3))
    for t in (150, 200, 300, 400, 500):
        print(" T", t, [round(share(1000, t, s), 3) for s in (0, 20, 30)])
