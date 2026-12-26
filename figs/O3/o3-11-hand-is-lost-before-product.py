"""O3, Chapter 11, fig:ipr-hand-is-lost. Two shares that fall with time, computed from two invented constants."""

from _o3_11 import INKS, OUT, STRUT, UNDER, graph, math, model, np, page, tint, words
from chb.figlib import FULL, figure


@figure("o3-11-hand-is-lost-before-product", size=(FULL, 2.45), kind="graph",
        alt="Two falling curves over 20 hours. The turning of light reaches one half after 3.9 hours, and the starting compound after 9.6 hours. The space between the curves is the compound that has come home without its hand.")
def views(c):
    page(c, FULL, 2.45)
    f = graph(c, (1.6, 1.35, 9.6, 5.1), (0, 20), (0, 1), "time, hours", "share of the start", range(0, 21, 5), (0, 0.25, 0.5, 0.75, 1), None, ["0", "0.25", "0.50", "0.75", "1"])

    def curve(k):
        return lambda t: math.exp(-k * 3600 * t)

    ts = np.linspace(0, 20, 60)
    c.path([tuple(f(t, curve(2e-5)(t))) for t in ts] + [tuple(f(t, curve(5e-5)(t))) for t in ts[::-1]], closed=True, color=None, fill=tint(OUT, 0.88), layer=UNDER)
    for k, ink, dash in ((2e-5, INKS[0], "solid"), (5e-5, INKS[3], "dashed")):
        f.curve(curve(k), 0, 20, color=ink, width=1.6, dash=dash)
        half = math.log(2) / k / 3600
        c.circle(tuple(f(half, 0.5)), 0.09, fill="white", color=ink, width=1.1)
        c.text((f(half, 0)[0] + (0.75 if k < 4e-5 else -0.05), f(0, 0.5)[1] + (0.12 if k < 4e-5 else -0.42)), f"{half:.1f} h", color=ink, pos="left" if k > 4e-5 else "center", gap=0)
    words(c, 9.85, f(0, 0.24)[1], "starting compound", INKS[0])
    words(c, 9.85, f(0, 0.06)[1], "turning of light", INKS[3])
    c.text(tuple(f(8.7, 0.36)), STRUT + "came home", color=OUT, size="footnotesize")
    model(c, 13.3, 0.25)
