"""S14, Chapter 3, fig:brg-data-lab. The computed peaks of three crystals for rays of copper on a cube face."""

from _s14_03 import COPPER, MAGNESIA, SALT, STRUT, SYLVITE, bragg, curve, page, ph

from chb.figlib import FULL, figure

CRYSTALS = (("A", SYLVITE, ("14.2", "29.3", "47.3")), ("B", SALT, ("15.9", "33.1", "55.0")), ("C", MAGNESIA, ("21.4", "47.0")))


@figure("s14-03-data-lab-three-crystals", size=(FULL, 3.5), kind="graph",
        alt="Three curves over the angle from 0 to 60 degrees. Crystal A has peaks at 14.2, 29.3 and 47.3 degrees, crystal B at 15.9, 33.1 and 55.0, crystal C at 21.4 and 47.0.")
def three_crystals(c):
    page(c, FULL, 3.5)
    for k, (name, edge, words) in enumerate(CRYSTALS):
        y = 6.35 - 2.5 * k
        f = ph.Frame(c, (0, 60), (0, 130), box=(1.1, y, 12.8, y + 1.85))
        last = k == 2
        f.axes("", "", xticks=range(0, 61, 10), xticklabels=[f"{t}°" if last else "" for t in range(0, 61, 10)], yticks=(), over=(0.25, 0.15), grid=False)
        for t in range(61):
            c.segment(f(t, 0), (f(t, 0)[0], f(t, 0)[1] + (0.16 if t % 5 == 0 else 0.1)), color="ink", width=0.5)
        got = [bragg(edge / 2, n, COPPER) for n in (1, 2, 3)]
        got = [a for a in got if a is not None and a < 60]
        assert [f"{a:.1f}" for a in got] == list(words), (name, got)
        curve(c, f, list(zip(got, (100, 60, 35))), wide=0.25)
        for a, h in zip(got, (100, 60, 35)):
            c.label(f(a, h + 4), rf"{a:.1f}°", pos="above", gap=1)
        c.text((0.55, y + 1.0), STRUT + name, size="large")
    c.text((6.9, 0.35), STRUT + "angle between the beam and the layers")
