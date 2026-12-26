"""I2, Chapter 9, fig:hsb-check-case. Five findings on cards."""

from _i2_09 import FIRST, METAL, STRUT, WARM, page, tint

from chb.figlib import FULL, figure

CARDS = (("cadmium(II) in propylene carbonate", ("holds chloride above iodide",)), ("iron(III) in the ground", ("is found as oxide",)),
         ("sodium and fluoride", ("are bound more weakly", "than mercury and fluoride")), ("tin(II), a loose cloud", ("holds fluoride 700 times", "better than chloride")),
         ("aluminium and fluoride", ("meet, and the water", "gets colder")))


@figure("i2-09-check-case-against", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Five cards. 1, cadmium in propylene carbonate holds chloride above iodide. 2, iron(III) in the ground is found as oxide. 3, sodium and fluoride are bound more weakly "
            "than mercury and fluoride. 4, tin(II), a loose cloud, holds fluoride 700 times better than chloride. 5, aluminium and fluoride meet, and the water gets colder.")
def cards(c):
    page(c, FULL, 2.25)
    assert 680 < 10 ** (FIRST["Sn2+"]["F"] - FIRST["Sn2+"]["Cl"]) < 730 and WARM["Al3+", "F"] > 0
    places = [(0.1, 3.0), (6.85, 3.0), (0.1, 0.15), (4.55, 0.15), (9.0, 0.15)]
    for k, ((head, lines), (x, y)) in enumerate(zip(CARDS, places)):
        w, h = (6.5, 2.5) if k < 2 else (4.3, 2.6)
        c.rounded_rect(x, y, x + w, y + h, 0.1, color=METAL, width=1.0, fill=tint(METAL, 0.94))
        c.circle((x + 0.42, y + h - 0.42), 0.25, fill=METAL, color=METAL)
        c.text((x + 0.42, y + h - 0.42), r"\textbf{" + str(k + 1) + "}", gap=0, color="white")
        c.text((x + 0.25, y + h - 1.0), STRUT + r"\textbf{" + head + "}", pos="right", gap=0)
        for j, line in enumerate(lines):
            c.text((x + 0.25, y + h - 1.5 - 0.46 * j), STRUT + line, pos="right", gap=0)
