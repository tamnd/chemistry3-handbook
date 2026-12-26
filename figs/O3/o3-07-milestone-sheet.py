"""O3, Chapter 7, fig:ham-milestone-sheet. The sheet of the data lab: squared paper and a table with two empty columns."""

from _o3_07 import CENTRE, FULL, GREY, RATE_NAME, SIGMA_NAME, figure, graph, name, page, say, tint
from _o3_numbers import ACIDS, nine

ROWS = [("", "H"), ("m", "CH3"), ("p", "CH3"), ("p", "OCH3"), ("p", "F"), ("m", "Cl"), ("p", "Cl"), ("m", "NO2"), ("p", "NO2")]


@figure("o3-07-milestone-sheet", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Left: squared paper with the axes sigma from minus 0.4 to 0.8 and the logarithm of the rate from minus 1 to 2.25, without points. "
            "Right: a table with the nine guests, the acid constants and the rate constants. The columns for sigma and for the logarithm are "
            "empty, but for the zeros of the ester without a guest.")
def milestone_sheet(c):
    page(c, FULL, 2.75)
    f = graph(c, (0.95, 1.2, 5.95, 6.2), (-0.4, 0.8), (-1, 2.25), SIGMA_NAME, RATE_NAME, [-0.4, 0, 0.4, 0.8], [-1, 0, 1, 2], yd=0, grid=False, low=0.75)
    for k in range(13):
        c.segment(tuple(f(-0.4 + 0.1 * k, -1)), tuple(f(-0.4 + 0.1 * k, 2.25)), color="muted", width=0.6 if k % 2 == 0 else 0.3)
    for k in range(14):
        c.segment(tuple(f(-0.4, -1 + 0.25 * k)), tuple(f(0.8, -1 + 0.25 * k)), color="muted", width=0.6 if k % 4 == 0 else 0.3)
    xs = (6.65, 8.2, 9.55, 10.95, 12.1, 13.3)
    top, high = 6.6, 0.58
    data = {(p, g): k for p, g, _, k in nine()}
    head = ("guest", r"$10^5 K_\mathrm{a}$", "$10^5 k$", SIGMA_NAME, RATE_NAME)
    for i, t in enumerate(head):
        say(c, (xs[i] + xs[i + 1]) / 2, top - high / 2, t, "mutedtext")
    for r, (p, g) in enumerate(ROWS):
        y = top - high * (r + 1.5)
        k = data[p, g]
        cells = (name(p, g), f"{ACIDS[g][0 if p != 'p' else 1]:#.3g}", f"{k:,.0f}" if k >= 1000 else f"{k:g}", "0" if g == "H" else "", "0" if g == "H" else "")
        for i, t in enumerate(cells):
            if t:
                say(c, (xs[i] + xs[i + 1]) / 2, y, t)
    c.polygon([(xs[3], top - high * 10), (xs[5], top - high * 10), (xs[5], top), (xs[3], top)], fill=tint(CENTRE, 0.92), color=None, width=0)
    for r in range(11):
        c.segment((xs[0], top - high * r), (xs[-1], top - high * r), color=GREY, width=1.0 if r in (0, 1, 10) else 0.4)
    for x in xs:
        c.segment((x, top), (x, top - 10 * high), color=GREY, width=0.4)
