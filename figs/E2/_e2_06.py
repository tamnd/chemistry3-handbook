"""Shared by the figures of E2, Chapter 6: rays of light, the light of a black body, the forcing of CO2, the last layer of the air
that light leaves from, the earth as a small ball, and molecules that bend.

Light of the sun is a straight yellow ray, and infrared light a wavy ray in orange red. The curves come from `planck`, `force`
and `last`, so a number in a figure is the number of the text.
"""

from _e2_03 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Plot,
    bubble,
    card,
    ch,
    cloud,
    drop,
    figure,
    flow,
    ground,
    house,
    lines,
    math,
    np,
    page,
    person,
    plant,
    rows,
    sign,
    spread,
    standard,
    sun,
    tint,
    words,
)

SUN, RAY, HEAT = "#A16207", "#E0A106", "#C2410C"          # words about the sun, its rays, the infrared light
YELLOW = "#FCD34D"
METHANE = "#7C3AED"
SIGMA = 5.67e-8                           # W/(m2 K4)


# ------------------------------------------------------------------------------------------------ the numbers
def kelvin(watts):
    """The temperature of a black body that sends so many W/m2."""
    return (np.asarray(watts, float) / SIGMA) ** 0.25


def planck(nu, t):
    """The light of a black body at the wavenumber nu in 1/cm: mW from each m2, into each steradian, for each step of 1/cm."""
    h, light, k = 6.62607015e-34, 2.99792458e8, 1.380649e-23
    n = 100 * np.asarray(nu, float)
    return 2 * h * light**2 * n**3 / np.expm1(h * light * n / (k * t)) * 1e5


def force(ppm, start=280):
    """The forcing of CO2 in W/m2: eq:ghg-log."""
    return 5.35 * np.log(np.asarray(ppm, float) / start)


def last(ppm, d):
    """The last layer of the small model of the text, at the distance d in 1/cm from the middle of the band: its height in km
    and its temperature. The light gets out where the air above it holds just enough CO2; tau grows with the square of the
    pressure. An air with less than this from the ground up is clear: height 0."""
    tau = 1.5 * 110 * math.exp(-d / 11.5) * ppm * 1e-6 * 44.01 / 28.97 * 101325**2 / (2 * 9.81 * 50000)
    if tau <= 1:
        return 0.0, 288.15
    p, low, high = 1013.25 / math.sqrt(tau), 0.0, 40.0
    for _ in range(50):
        mid = (low + high) / 2
        low, high = (mid, high) if standard(mid)[1] > p else (low, mid)
    return low, standard(low)[0]


def niger():
    """The measured spectrum over the Niger: wavenumbers and light."""
    r = rows("E2/iris-niger-1970/extract/spectrum.csv")
    return np.array([float(x["wavenumber_per_cm"]) for x in r]), np.array([float(x["radiance_mW_per_m2_sr_per_cm"]) for x in r])


def table(path, *columns):
    """Columns of a data file of E2 as arrays; an empty place becomes nan."""
    r = rows("E2/" + path)
    return [np.array([float(x[k]) if x[k] else np.nan for x in r]) for k in columns]


# ------------------------------------------------------------------------------------------------ light
def head(c, q, u, color, size=0.2):
    n = (-u[1], u[0])
    b = (q[0] - size * u[0], q[1] - size * u[1])
    c.polygon([q, (b[0] + 0.42 * size * n[0], b[1] + 0.42 * size * n[1]), (b[0] - 0.42 * size * n[0], b[1] - 0.42 * size * n[1])], color=color, fill=color, width=0.5)


def shine(c, p, q, width=1.8, color=RAY):
    """A ray of the sun from p to q."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment(p, (q[0] - 0.15 * u[0], q[1] - 0.15 * u[1]), color=color, width=width)
    head(c, q, u, color, 0.16 + 0.04 * width)


def heat(c, p, q, width=1.2, color=HEAT, amp=0.07, long=0.3, tip=True):
    """A ray of infrared light from p to q: a wave with a head."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    size = 0.14 + 0.05 * width if tip else 0.0
    run = d - 0.8 * size
    n = max(1, round(run / long))
    s = np.linspace(0, 1, 16 * n + 1)
    w = amp * np.sin(2 * math.pi * n * s)
    c.path([(p[0] + a * run * u[0] - b * u[1], p[1] + a * run * u[1] + b * u[0]) for a, b in zip(s, w, strict=True)], color=color, width=width)
    if tip:
        head(c, q, u, color, size)


# ------------------------------------------------------------------------------------------------ small drawings
def earth(c, x, y, r, sea="#93C5E8", land="#86A35A"):
    """The earth as a ball with some land."""
    c.circle((x, y), r, color=INK, fill=sea, width=1.0)
    for spots in (((-0.55, 0.55), (-0.15, 0.62), (0.0, 0.3), (-0.3, 0.12), (-0.35, -0.12), (-0.58, 0.2)),
                  ((-0.25, -0.12), (0.05, -0.25), (0.0, -0.5), (-0.18, -0.8), (-0.3, -0.45)),
                  ((0.3, 0.62), (0.6, 0.45), (0.75, 0.1), (0.62, -0.1), (0.55, -0.45), (0.38, -0.35), (0.25, 0.05), (0.22, 0.4))):
        c.path([(x + a * r, y + b * r) for a, b in spots], closed=True, smooth=True, color=None, fill=land)


def bent(deg):
    """The balls of a CO2 whose angle is deg, for `gas`."""
    a, d = math.radians((180 - deg) / 2), 0.78
    return [("C", 0.0, 0.0), ("O", -d * math.cos(a), -d * math.sin(a)), ("O", d * math.cos(a), -d * math.sin(a))]


def gas(c, x, y, name="CO2", r=0.2, turn=0.0, angle=180, show="none"):
    """A molecule at (x, y). A CO2 may be bent."""
    if name == "CO2" and angle != 180:
        ch.molecule(c, (x, y), name, r=r, turn=turn, show=show, shapes={"CO2": bent(angle)})
    else:
        ch.molecule(c, (x, y), name, r=r, turn=turn, show=show)


def cross(c, x0, y0, x1, y1, color="#B91C1C", width=2.2):
    """Two lines that strike a drawing out."""
    c.segment((x0, y0), (x1, y1), color=color, width=width)
    c.segment((x0, y1), (x1, y0), color=color, width=width)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "HEAT", "INK", "LIFE", "METHANE", "RAY", "SIGMA", "SOIL", "STUFF", "SUN", "WATER",
           "YELLOW", "Plot", "bubble", "card", "ch", "cloud", "cross", "drop", "earth", "figure", "flow", "force", "gas", "ground", "heat", "house",
           "kelvin", "last", "lines", "math", "niger", "np", "page", "person", "planck", "plant", "rows", "shine", "sign", "spread", "standard", "sun",
           "table", "tint", "words"]
