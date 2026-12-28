"""E3, Chapter 4, fig:egg-flours. Wet gluten against protein for 32 wheats of fiore2019, and the protein of five kinds of flour."""

from _e3_04 import FULL, GREY, MEASURED, Plot, figure, page, table, tint, words

FLOURS = (("cake", 6, 7), ("pastry", 7.5, 9.5), ("all-purpose", 9.5, 11.5), ("bread", 11.5, 13.5), ("hard", 13.5, 16))


@figure("e3-04-flour-and-gluten", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Thirty-two dots of wet gluten in percent against protein in percent. The protein goes from 8.5 to 17 percent and the "
            "wet gluten from 14 to 45, rising together with much scatter. Below, five bars for the protein of flours: cake 6 "
            "to 7, pastry 7.5 to 9.5, all-purpose 9.5 to 11.5, bread 11.5 to 13.5 and hard 13.5 to 16.")
def flours(c):
    rows = [(float(r["protein_percent"]), float(r["wet_gluten_percent"])) for r in table("gluten-of-wheat", "wheats")]
    assert len(rows) == 32
    page(c, FULL, 3.2)
    p = Plot(c, (1.3, 2.75, 13.0, 7.3), (5.5, 19), (0, 50))
    assert all(p.xs[0] < x < p.xs[1] and y < 50 for x, y in rows), (min(rows), max(rows))
    p.axes((), range(0, 51, 10), ylabel="wet gluten / percent")
    p.dots([x for x, _ in rows], [y for _, y in rows], 2.4, MEASURED)
    p.text(9.5, 33, "32 wheats, ground whole", color="mutedtext")
    q = Plot(c, (1.3, 1.15, 13.0, 2.6), (5.5, 19), (0, 3))
    q.axes(range(6, 20, 2), xlabel="protein / percent", left=False)
    for k, (name, a, b) in enumerate(FLOURS):
        (x0, y0), (x1, y1) = q.at(a, 0.35), q.at(b, 1.35)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=GREY, fill=tint("#B45309", 0.85 - 0.15 * k), width=0.9)
        words(c, (x0 + x1) / 2, y1 + 0.32, name)
