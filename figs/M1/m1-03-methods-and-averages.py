"""M1, Chapter 3, fig:avg-methods. Six methods, what the signal grows with, and the average that comes out."""

from _m1_03 import FULL, FRACTIONS, GREY, MASS, NUM, STRUT, bold, figure, mark, page, say, table

OSM = [int(f["mn_osmometry_g_per_mol"]) for f in FRACTIONS]
assert len(OSM) == 9 and max(OSM) == 355_000              # the tenth fraction of Brown and Verdier had 7730 g/mol, the last had 355,300


@figure("m1-03-methods-and-averages", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A table of six methods. Osmotic pressure and the count of the ends give the number average. Scattered light and the balance in the centrifuge give the mass average. The viscosity gives an average between the two. The gel column gives the "
            "whole crowd. The last column has the molar masses that were measured in the works that the chapter cites.")
def methods(c):
    page(c, FULL, 3.0)
    rows = [[bold("method"), bold("the signal grows with"), bold("it gives"), bold("here, in g/mol")],
            ["osmotic pressure", "the number of chains", "number average", "7730 to 355,300"],
            ["counting the ends", "the number of ends", "number average", "18,700"],
            ["scattered light", ["the square of the mass", "of each chain"], "mass average", "19,100 to 688,000"],
            ["balance in a centrifuge", "the mass at each depth", "mass average", "288,100"],
            ["viscosity", ["the mass, and a power", "of the length"], "between the two", "none"],
            ["gel column", ["the mass that leaves", "at each moment"], "the whole crowd", "506 to 688,000"]]
    inks = {1: NUM, 2: NUM, 3: MASS, 4: MASS}
    hs = [0.72, 0.86, 0.86, 1.06, 0.86, 1.06, 1.06]
    mids = table(c, 0.1, 7.2, (3.35, 3.55, 3.15, 3.25), [[r[0], r[1], "", r[3]] for r in rows], h=hs)
    say(c, 7.12, mids[0], rows[0][2], pos="right")
    for k in range(1, 7):
        ink = inks.get(k, GREY)
        if k in inks:
            mark(c, 7.2, mids[k], "n" if ink == NUM else "w", 0.09)
        elif k == 5:
            mark(c, 7.12, mids[k], "n", 0.07)
            mark(c, 7.31, mids[k], "w", 0.07)
        else:
            for j, h in enumerate((0.08, 0.2, 0.32, 0.2, 0.08)):
                c.segment((7.07 + 0.07 * j, mids[k] - 0.15), (7.07 + 0.07 * j, mids[k] - 0.15 + h), color=GREY, width=1.8)
        say(c, 7.52, mids[k], rows[k][2], pos="right", color=ink if k in inks else "ink")
    assert STRUT
