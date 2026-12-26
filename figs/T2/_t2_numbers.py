"""The shared numbers of T2 (docs/plan/volumes/T2.md, section 3.2). A chapter takes its numbers from this file. What can be
computed is computed here, and an `assert` compares it with the plan. "to source" means: the chapter prints the number only
after its writer has opened a source.
"""

import math

DAY, YEAR = 86400.0, 3.156e7                                        # seconds

# ------------------------------------------------------------------------------------------ table A, three fluids at 20 °C and 1 bar
# density in kg/m^3, viscosity in Pa s, heat capacity in J/(kg K), thermal conductivity in W/(m K)
WATER = {"rho": 998.0, "eta": 1.00e-3, "cp": 4180.0, "lam": 0.60}
AIR = {"rho": 1.20, "eta": 1.82e-5, "cp": 1006.0, "lam": 0.0257}    # to source
SYRUP = {"rho": 1286.0, "eta": 58.5e-3}                             # 60 % sugar by mass; to source
PR = {"water": WATER["eta"] * WATER["cp"] / WATER["lam"], "air": AIR["eta"] * AIR["cp"] / AIR["lam"]}
assert round(PR["water"], 1) == 7.0 and round(PR["air"], 2) == 0.71

# ------------------------------------------------------------------------------------------ table B, heat in solids; to source
CONDUCTIVITY = {"aluminium": 235, "stainless steel": 16, "glass": 1.0, "brick": 0.7, "wood": 0.15, "mineral wool": 0.04, "dry cloth": 0.05,
                "lime scale": 2.2, "still air": 0.026, "still water": 0.60}                       # W/(m K)
HEAT_SPREADS = {"aluminium": 9.7e-5, "stainless steel": 4.0e-6, "brick": 5e-7}                     # m^2/s

# ------------------------------------------------------------------------------------------ table C, the diffusion clock
D_SUGAR, D_VAPOUR = 5.2e-10, 2.5e-5                                 # m^2/s: sugar in water (bionumbers2026), water vapour in air (to source)


def clock(way, d=D_SUGAR):
    """The time in seconds after which the mean square of the way in one direction is way^2. The way is in metres."""
    return way * way / (2 * d)


def reach(seconds, d=D_SUGAR):
    """The way in metres that belongs to a time: the clock read the other way round."""
    return math.sqrt(2 * d * seconds)


assert [float(f"{clock(10.0 ** -k):.2g}") for k in (6, 5, 4)] == [0.00096, 0.096, 9.6]
assert round(clock(1e-3) / 60) == 16 and round(clock(1e-2) / 3600) == 27 and round(clock(0.1) / DAY) == 111 and round(clock(1) / YEAR) == 30
assert round(clock(1e-2, D_VAPOUR)) == 2 and round(clock(1, D_VAPOUR) / 3600, 1) == 5.6 and round(clock(0.08) / DAY) == 71

# ------------------------------------------------------------------------------------------ table D, one pipe and three fluxes
RE_PIPE, PIPE = 20000, 0.025                                        # m
F_PIPE = 0.316 * RE_PIPE ** -0.25                                   # a correlation
J_PIPE = 0.023 * RE_PIPE ** -0.2                                    # a correlation
NU_PIPE = {k: 0.023 * RE_PIPE ** 0.8 * PR[k] ** (1 / 3) for k in PR}
H_PIPE = NU_PIPE["water"] * WATER["lam"] / PIPE                     # W/(m^2 K)
assert (round(F_PIPE, 4), round(F_PIPE / 8, 4), round(J_PIPE, 4)) == (0.0266, 0.0033, 0.0032)
assert (round(NU_PIPE["water"]), round(NU_PIPE["air"])) == (121, 57) and round(H_PIPE, -2) == 2900 and round(1000 * PIPE / NU_PIPE["water"], 2) == 0.21

# ------------------------------------------------------------------------------------------ table E, the column of the milestone
ALPHA, X_D, X_B, X_F = 2.5, 0.95, 0.05, 0.50


def vapour(x, alpha=ALPHA):
    """The share in the vapour that is in balance with the share x in the liquid."""
    return alpha * x / (1 + (alpha - 1) * x)


def liquid(y, alpha=ALPHA):
    """The share in the liquid that is in balance with the share y in the vapour."""
    return y / (alpha - (alpha - 1) * y)


def minimum_reflux(xd=X_D, xf=X_F, alpha=ALPHA):
    """For a feed of boiling liquid."""
    y = vapour(xf, alpha)
    return (xd - y) / (y - xf)


def minimum_stages(xd=X_D, xb=X_B, alpha=ALPHA):
    """The formula of Fenske."""
    return math.log(xd / (1 - xd) * (1 - xb) / xb) / math.log(alpha)


def steps(reflux, xd=X_D, xb=X_B, xf=X_F, alpha=ALPHA):
    """The steps from the top for a feed of boiling liquid: (number with one decimal part, liquid on each step, step of the feed)."""
    top = lambda x: reflux / (reflux + 1) * x + xd / (reflux + 1)                                 # noqa: E731
    slope = (top(xf) - xb) / (xf - xb)
    y, before, out, feed = xd, xd, [], None
    while len(out) < 300:
        x = liquid(y, alpha)
        out.append(x)
        if x <= xb:
            return len(out) - 1 + (before - xb) / (before - x), out, feed
        if x <= xf and feed is None:
            feed = len(out)
        y, before = (top(x) if x > xf else xb + slope * (x - xb)), x
    raise ValueError(f"reflux {reflux}: no end after 300 steps")


assert round(minimum_stages(), 2) == 6.43 and round(minimum_reflux(), 2) == 1.10
assert [round(steps(r)[0], 1) for r in (1.15, 1.2, 1.32, 1.5, 1.65, 2, 3, 5, 10)] == [20.2, 17.5, 14.7, 12.7, 11.7, 10.4, 8.8, 7.8, 7.1]
assert [round(v, 3) for v in steps(1.65)[1]] == [0.884, 0.799, 0.704, 0.611, 0.531, 0.470, 0.403, 0.317, 0.223, 0.139, 0.077, 0.037] and steps(1.65)[2] == 6


def boiling_pressure(kelvin, which):
    """The vapour pressure in bar of benzene or toluene, by the constants of the NIST WebBook (Williamham and others 1945)."""
    a, b, c = {"benzene": (4.01814, 1203.835, -53.226), "toluene": (4.07827, 1343.943, -53.773)}[which]
    return 10 ** (a - b / (kelvin + c))


# ------------------------------------------------------------------------------------------ table F, friction in a smooth pipe
def friction(re):
    """The friction factor of a smooth pipe: 64/Re below 2100, and the common formula above 4000."""
    if re < 2100:
        return 64 / re
    f = 0.02
    for _ in range(80):
        f = (2 * math.log10(re * math.sqrt(f)) - 0.8) ** -2
    return f


assert [round(friction(10.0 ** k), 4) for k in (4, 5, 6, 7)] == [0.0309, 0.0180, 0.0116, 0.0081]


# ------------------------------------------------------------------------------------------ table G, the exchanger with two directions
def log_mean(a, b):
    return a if abs(a - b) < 1e-9 else (a - b) / math.log(a / b)


HEAT = 1.0 * WATER["cp"] * 40                                       # W: 1.0 kg/s from 90 to 50 °C, 2.0 kg/s from 20 to 40 °C
assert round(HEAT / 1000) == 167 and round(log_mean(50, 30), 1) == 39.2 and round(log_mean(70, 10), 1) == 30.8
assert round(HEAT / 1500 / log_mean(50, 30), 2) == 2.85 and round(HEAT / 1500 / log_mean(70, 10), 2) == 3.62
