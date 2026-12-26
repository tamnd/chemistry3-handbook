"""I2, Chapter 9, fig:hsb-check-class. An ion without its name (tin(II)) between iron(III) and mercury(II)."""

from _i2_09 import FIRST, GREY, STRUT, halides, page, row

from chb.figlib import FULL, figure


@figure("i2-09-check-which-class", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="A graph of log K1. An ion marked with a question mark has 4.49 with fluoride, 1.64 with chloride and 1.16 with bromide. Two grey lines are iron(III), which falls, "
            "and mercury(II), which rises.")
def which_class(c):
    page(c, FULL, 2.35)
    at = halides(c, 1.0, 0.65, 8.4, 4.75, 0, 14.5)
    for m in ("Fe3+", "Hg2+"):
        row(c, at, m, GREY, 1.0, 0.06)
    v = FIRST["Sn2+"]
    assert v == {"F": 4.49, "Cl": 1.64, "Br": 1.16}
    pts = row(c, at, "Sn2+", "#1E293B", 1.9)
    c.text((pts["Br"][0] + 0.3, pts["Br"][1]), r"\textbf{?}", pos="right", gap=0)
    for k, p in pts.items():
        c.text((p[0] - (0.55 if k == "F" else 0), p[1] + (0 if k == "F" else 0.33)), f"{v[k]:.2f}", gap=0)
    c.text((at("I", 13.41)[0] + 0.25, at("I", 13.41)[1]), STRUT + "mercury(II)", pos="right", gap=0, color="mutedtext")
    c.text((at("F", 6.04)[0], at("F", 6.04)[1] + 0.33), STRUT + "iron(III)", gap=0, color="mutedtext")
