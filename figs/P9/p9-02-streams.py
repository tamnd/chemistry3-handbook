"""P9, Chapter 2: rate constants as the widths of streams, and the bucket with holes."""

from _p9_jab import DONE, FULL, GLOW, GREY, HEAT, INK, SPIN, TAU, K, bold, card, figure, page, tint, words
from _streams import split

COLOURS = "real"
UNIT = "$\\mathrm{s^{-1}}$"


@figure("p9-02-streams-with-widths", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A wide grey stream comes from the left out of the lowest rung of S1 and parts into three. A blue one for light, 2 times ten to the eighth per second, 39 percent. A grey one for heat, 3 times ten to the eighth, 59 percent. A thin orange one for the change of spin, 0.1 times ten to the eighth, 2 percent. The lifetime is 1.96 nanoseconds.")
def streams(c):
    """P9, Chapter 2, fig:jab-streams. One unit of 1e8 per second is 0.48 cm high."""
    page(c, FULL, 2.6)
    f, i, s = (K[k] / 1e8 for k in ("f", "ic", "isc"))
    split(c, 0.4, 3.3, 4.2, 8.4, [(f, GLOW, 5.3), (i, HEAT, 2.7), (s, SPIN, 0.7)], scale=0.48)
    words(c, 2.3, 3.55, bold("all that leaves S$_1$"))
    words(c, 2.3, 3.05, f"$5.1 \\times 10^8$ {UNIT}")
    for y, name, k, hue in ((5.3, "light", f, GLOW), (2.7, "heat", i, HEAT), (0.7, "other spin", s, SPIN)):
        words(c, 9.2, y + 0.25, f"{bold(name)}, ${k:g} \\times 10^8$ {UNIT}", pos="right", color=hue)
        words(c, 9.2, y - 0.25, f"{100 * k / (f + i + s):.0f} of 100", pos="right")
    words(c, 2.3, 0.9, f"lifetime {TAU:.2f} ns")


@figure("p9-02-check-two-ways-out", size=(0.9 * FULL, 2.0), aspect="auto", kind="drawing",
        alt="A stream comes from the left and parts into two. The upper one, light, is three times as wide as the lower one, heat.")
def two(c):
    """P9, Chapter 2, fig:jab-check-two-ways. The widths are 3 and 1."""
    page(c, 0.9 * FULL, 2.0)
    split(c, 0.4, 2.7, 4.2, 8.6, [(3, GLOW, 3.5), (1, HEAT, 0.85)], scale=0.55)
    words(c, 2.3, 2.7, bold("all that leaves"))
    words(c, 9.4, 3.5, "light, 3 units", pos="right", color=GLOW)
    words(c, 9.4, 0.85, "heat, 1 unit", pos="right", color=HEAT)


@figure("p9-02-two-holes-in-a-bucket", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three buckets at the same moment. The first has a hole on the left and is still more than half full. The second has an equal hole on the right and is as full. The third has both holes, and little water is left in it. A dashed line shows the start of each.")
def bucket(c):
    """P9, Chapter 2, fig:jab-bucket. The heights are drawn, and a real bucket empties by another law than a molecule."""
    page(c, FULL, 2.7)
    water, top, low = "#93C5FD", 5.1, 1.7
    for n, (name, holes) in enumerate((("one hole", (-1,)), ("one hole", (1,)), ("both holes", (-1, 1)))):
        m = 2.35 + 4.4 * n
        left = (0.61, 0.61, 0.33)[n]
        w = 1.05                              # half the width of the bucket
        h = low + left * (top - low)
        c.polygon([(m - w, low), (m + w, low), (m + w, h), (m - w, h)], fill=tint(water, 0.35), color=None)
        c.segment((m - w, h), (m + w, h), color=GLOW, width=1.2)
        c.segment((m - w, top), (m + w, top), color=GREY, width=1.0, dash="dashed")
        words(c, m, top - 0.3, "start", color=GREY)
        for s in (-1, 1):
            hole = s in holes
            c.segment((m + s * w, low + (0.62 if hole else 0.0)), (m + s * w, 5.75), color=INK, width=2.4)
            if hole:
                c.segment((m + s * w, low), (m + s * w, low + 0.3), color=INK, width=2.4)
                x = m + s * w
                pts = [(x + s * 0.55 * t, low + 0.46 - 1.05 * t * t) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.1)]
                c.path(pts, color=GLOW, width=4.0)
        c.segment((m - w, low), (m + w, low), color=INK, width=2.4)
        words(c, m, 6.3, bold(name))
    words(c, FULL * 1.27, 0.3, "all three at the same moment after the start")


@figure("p9-02-from-two-to-two", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="On the left two cards with what is measured: the yield of the glow and the lifetime. Arrows go from both cards to each of two cards on the right: the rate constant of the light is yield over lifetime, and the rate constant of the loss is one minus yield, over lifetime.")
def pair(c):
    """P9, Chapter 2, fig:jab-two-to-two."""
    page(c, FULL, 2.3)
    words(c, 2.6, 5.45, bold("measured"))
    words(c, 10.0, 5.45, bold("computed"))
    for y, s, a, hue in ((3.95, "yield $\\Phi_\\mathrm{f}$", "photons out for photons in", INK), (1.25, "lifetime $\\tau$", "time to fall to $1/\\mathrm{e}$", INK)):
        card(c, 0.2, y - 0.95, 5.0, y + 0.95, color=hue)
        words(c, 2.6, y + 0.3, s)
        words(c, 2.6, y - 0.3, a, color=GREY)
    for y, hue, s, a in ((3.95, GLOW, "$k_\\mathrm{f} = \\Phi_\\mathrm{f}/\\tau$", "how quickly it shines"), (1.25, HEAT, "$k_\\mathrm{nr} = (1 - \\Phi_\\mathrm{f})/\\tau$", "how quickly it loses")):
        card(c, 7.3, y - 0.95, 13.2, y + 0.95, color=hue, width=1.4)
        words(c, 10.25, y + 0.3, s, color=hue)
        words(c, 10.25, y - 0.3, a)
    for p in (3.95, 1.25):
        for q in (3.95, 1.25):
            c.arrow((5.1, p), (7.2, q + 0.25 * ((p > q) - (p < q))), color=GREY, width=1.3)


@figure("p9-02-summary-count-the-fates", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A hundred excited molecules on the lowest rung of S1. Three streams go out: light with the rate constant k f, heat with k ic, other spin with k isc. Below stand two boxes: the share of a way is its rate constant divided by the sum, and the lifetime is one divided by the sum.")
def count(c):
    """P9, Chapter 2, fig:jab-summary. The streams have the rate constants of the invented dye."""
    page(c, FULL, 3.0)
    f, i, s = (K[k] / 1e8 for k in ("f", "ic", "isc"))
    split(c, 0.4, 5.0, 4.0, 7.6, [(f, GLOW, 6.6), (i, HEAT, 4.6), (s, SPIN, 2.95)], scale=0.36)
    words(c, 2.2, 5.0, bold("100 molecules in S$_1$"))
    for y, name, k, n, hue in ((6.6, "light", "k_\\mathrm{f}", 39, GLOW), (4.6, "heat", "k_\\mathrm{ic}", 59, HEAT), (2.95, "other spin", "k_\\mathrm{isc}", 2, SPIN)):
        words(c, 8.4, y, f"{bold(name)}, ${k}$: {n} of 100", pos="right", color=hue)
    for x0, x1, head, form in ((0.4, 6.6, "its share", "$\\Phi_i = k_i/(k_\\mathrm{f} + k_\\mathrm{ic} + k_\\mathrm{isc})$"), (6.9, 13.1, "one lifetime for all", "$\\tau = 1/(k_\\mathrm{f} + k_\\mathrm{ic} + k_\\mathrm{isc})$")):
        card(c, x0, 0.2, x1, 2.2, color=DONE if x0 > 5 else INK)
        words(c, (x0 + x1) / 2, 1.65, bold(head))
        words(c, (x0 + x1) / 2, 0.8, form)
