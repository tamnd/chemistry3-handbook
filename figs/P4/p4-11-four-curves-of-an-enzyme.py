"""P4, Chapter 11, fig:hel-four-curves. E, ES, S and P from the three steps, with no approximation. Invented constants."""

from _p4_11 import FORMED, FULL, HIDDEN, NEW, USED, frame, np, page

from chb.figlib import figure

K1, KM1, K2, S0, E0 = 1e6, 50.0, 50.0, 1e-4, 1e-7


def run():
    """Times in s and (ES, S) in mol/L, with short steps in the first 40 ms and longer ones after it."""
    f = lambda v: np.array([K1 * (E0 - v[0]) * v[1] - (KM1 + K2) * v[0], -K1 * (E0 - v[0]) * v[1] + KM1 * v[0]])
    ts, vs, t, v = [0.0], [np.array([0.0, S0])], 0.0, np.array([0.0, S0])
    while t < 120:
        h = 5e-5 if t < 0.04 - 1e-9 else 5e-3
        a = f(v)
        b = f(v + h * a / 2)
        d = f(v + h * b / 2)
        v = v + h * (a + 2 * b + 2 * d + f(v + h * d)) / 6
        t += h
        ts.append(t)
        vs.append(v)
    return np.array(ts), np.array(vs)


T, V = run()
ES, S = V[:, 0], V[:, 1]
P = S0 - S - ES
assert abs(np.interp(0.040, T, ES) / (E0 / 2) - 1) < 0.01 and round(float(np.interp(0.005, T, ES) / (E0 / 2)), 1) == 0.6
assert round(float(np.interp(-S0 / 2, -S, T))) == 24
assert (KM1 + K2) / K1 == 1e-4


@figure("p4-11-four-curves-of-an-enzyme", size=(FULL, 3.55), kind="graph",
        alt="Four graphs. Top left, the first 40 milliseconds: the empty enzyme falls from 100 to 50 nanomoles in a litre and the full enzyme rises "
            "from 0 to 50, and both are level after 20. Below it S and P hardly change. On the right, two minutes: the full enzyme falls slowly, "
            "the empty one rises, S falls and P rises.")
def four(c):
    page(c, FULL, 3.55)
    ms = np.linspace(0, 0.04, 200)
    s = np.linspace(0, 120, 241)
    for i, (t, end, scale, unit, ticks) in enumerate(((ms, 40, 1000, "ms", range(0, 41, 10)), (s, 120, 1, "s", range(0, 121, 30)))):
        x = 1.25 + 6.5 * i
        for j, (one, two, k, name) in enumerate((((E0 - ES, HIDDEN), (ES, NEW), 1e9, "nmol/L"), ((S, USED), (P, FORMED), 1e6, "µmol/L"))):
            y = 5.15 - 4.35 * j
            f = frame(c, (0, end), (0, 100), (x, y, x + 4.7, y + 3.0))
            f.axes("t", "", unit, "", xticks=ticks, yticks=(0, 50, 100), over=0.25)
            c.text((x, y + 3.0), name, pos="above right", gap=5, color="muted", size="footnotesize")
            for v, colour in (one, two):
                f.curve((t * scale, k * np.interp(t, T, v)), color=colour)
            if i == 0 and j == 0:
                c.label(f(6, 82), "\\mathrm{E}", pos="right", gap=3, color=HIDDEN)
                c.label(f(6, 22), "\\mathrm{ES}", pos="right", gap=3, color=NEW)
            elif j == 0:
                c.label(f(75, 88), "\\mathrm{E}", pos="above left", gap=5, color=HIDDEN)
                c.label(f(75, 12), "\\mathrm{ES}", pos="below left", gap=1, color=NEW)
            elif i == 0:
                c.label(f(20, 98), "\\mathrm{S}", pos="below", gap=4, color=USED)
                c.label(f(20, 2), "\\mathrm{P}", pos="above", gap=4, color=FORMED)
            else:
                c.label(f(75, 90), "\\mathrm{P}", pos="above left", gap=2, color=FORMED)
                c.label(f(75, 10), "\\mathrm{S}", pos="below left", gap=2, color=USED)
