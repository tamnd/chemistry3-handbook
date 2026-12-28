"""Q2, Chapter 9, fig:spr-rings. The shapes of cyclohexane by two programs, beside the values of O1."""

from _q2_09 import FIELD, FULL, GREY, HARTREE, SMALL, XTB, field, graph, page, rect, words

from chb.figlib import figure


@figure("q2-09-chair-by-two-roads", size=(FULL, 2.8), kind="graph",
        alt="Bars for the twist form and the boat of cyclohexane above the chair. By MMFF94 24.8 and 27.9 kilojoules per mole, by GFN2-xTB 22.5 and 27.1, and the values of "
            "Chapter 5 of O1 are 21 and 25.")
def fig(c):
    page(c, FULL, 2.8)
    r = {q["shape"]: q for q in field("cyclohexane")}
    by = {k: (float(r[k]["mmff94_kJ_mol"]) - float(r["chair"]["mmff94_kJ_mol"]), HARTREE * (float(r[k]["gfn2_xtb_Eh"]) - float(r["chair"]["gfn2_xtb_Eh"]))) for k in ("twist", "boat")}
    assert [round(v, 1) for k in ("twist", "boat") for v in by[k]] == [24.8, 22.5, 27.9, 27.1]
    f = graph(c, (1.2, 1.4, 8.9, 6.2), (0, 2), (0, 30), (), (0, 10, 20, 30), "", "energy above the chair / (kJ/mol)")
    looks = ((FIELD, "MMFF94"), (XTB, "GFN2-xTB"), (GREY, "O1, Chapter 5"))
    for j, (k, name, old) in enumerate((("twist", "twist form", 21), ("boat", "boat", 25))):
        for i, v in enumerate((*by[k], old)):
            (x0, y0), (x1, y1) = f(j + 0.14 + 0.25 * i, 0), f(j + 0.36 + 0.25 * i, v)
            rect(c, x0, y0, x1, y1, color=looks[i][0], fill=looks[i][0], k=(0.45, 0.6, 0.85)[i])
            words(c, (x0 + x1) / 2, y1 + 0.27, f"{v:.1f}" if i < 2 else str(v), size=SMALL)
        words(c, f(j + 0.5, 0)[0], 0.95, name)
    for i, (hue, name) in enumerate(looks):
        y = 5.2 - 0.75 * i
        rect(c, 9.4, y - 0.17, 9.8, y + 0.17, color=hue, fill=hue, k=(0.45, 0.6, 0.85)[i])
        words(c, 9.95, y, name, pos="right")
