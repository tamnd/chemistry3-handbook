"""F4, Chapter 4, fig:cpx-moles. The same results in formula units of silver chloride for one cobalt."""

from _f4_cobalt import AGCL, FORMULA, MASS, MOLAR, SALTS, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-silver-moles", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Three rows of squares, each square one formula unit of silver chloride for one cobalt. The orange salt has "
            "three squares, the purple one two and the green one one. Empty dashed squares mark what is missing to three.")
def silver_moles(c):
    page(c, FULL, 1.9)
    left, w = 3.5, 2.6
    for i, (_, _, colour, _, out) in enumerate(SALTS):
        assert abs(MASS[i] / AGCL * MOLAR[i] - out) < 1e-9          # moles of AgCl for one mole of cobalt
        y = 3.55 - 1.2 * i
        c.label((left - 0.25, y + 0.4), FORMULA[i], pos="left", gap=0)
        for k in range(3):
            box = [(left + w * k, y), (left + w * (k + 1), y), (left + w * (k + 1), y + 0.8), (left + w * k, y + 0.8)]
            if k >= out:
                c.path(box, closed=True, color="muted", dash="dashed", width=0.8)
        for k in range(out):
            c.polygon([(left + w * k, y), (left + w * (k + 1), y), (left + w * (k + 1), y + 0.8), (left + w * k, y + 0.8)],
                      fill=tint(colour, 0.35), color=colour, width=1.2)
            c.label((left + w * (k + 0.5), y + 0.4), r"\mathrm{AgCl}", pos="center")
        c.label((left + 3 * w + 0.5, y + 0.4), str(out), pos="center", size="large")
    c.text((left + 1.5 * w, 0.45), "formula units of silver chloride for one cobalt", color="muted")
