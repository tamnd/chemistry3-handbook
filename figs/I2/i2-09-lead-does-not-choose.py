"""I2, Chapter 9, fig:hsb-lead. Lead(II) in three tables, with mercury(II) in grey."""

from _i2_09 import FIRST, FOUR, GREY, STRUT, TABLE, halides, page, row, signed

from chb.figlib import FULL, figure


@figure("i2-09-lead-does-not-choose", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Three graphs of log K1 for fluoride, chloride, bromide and iodide. In each a grey line of mercury(II) rises steeply, and the line of lead(II) is almost flat near "
            "1.5. The step from fluoride to chloride is minus 0.30 in the first, plus 0.35 in the second and plus 0.61 in the third table.")
def lead(c):
    page(c, FULL, 2.55)
    steps = []
    for k, which in enumerate(("first", "second", "third")):
        x = 0.75 + 4.4 * k
        at = halides(c, x, 1.15, 3.6, 4.35, -1, 14.5, title=False)
        row(c, at, "Hg2+", GREY, 1.0, 0.06, values=FIRST["Hg2+"])
        v = TABLE[which]["Pb2+"]
        assert set(v) == set(FOUR) and 0.8 < min(v.values()) and max(v.values()) <= 2.0
        row(c, at, "Pb2+", "#1E293B", 1.8, values=v)
        c.text((x + 1.8, 6.05), STRUT + r"\textbf{" + which + " table}", gap=0)
        steps.append(round(v["Cl"] - v["F"], 2))
        c.label((x + 1.8, 0.38), rf"\mathrm{{F \to Cl}}:\ {signed(steps[-1])}", pos="center", gap=0)
        if k == 0:
            c.text((x + 0.95, 4.9), STRUT + "mercury(II)", gap=0, color="mutedtext")
            c.text((x + 2.6, 1.55), "", gap=0)
        c.text((x + 2.75, at("I", 3.1)[1]), STRUT + "lead(II)", gap=0)
        if k == 0:
            c.label((x - 0.1, 6.05), r"\log K_1", pos="center", gap=0)
    assert steps == [-0.30, 0.35, 0.61]
