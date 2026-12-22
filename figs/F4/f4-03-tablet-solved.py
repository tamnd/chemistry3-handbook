"""F4, Chapter 3, fig:sal-tablet-solved. The two masses of the salt on the label, cut into iron, sulfate and water."""

from _f4_tags import COUNT, MARK, page, tint

from chb.figlib import FULL, figure

FE, SO4, WATER = 55.845, 32.06 + 4 * 15.999, 2 * 1.008 + 15.999
N = 325 / (FE + SO4 + 7 * WATER)                  # in mmol
ROWS = (("325 mg", "ferrous sulfate", 325), ("202 mg", "dried", 202))
assert round(N * FE) == 65 and round(N * SO4) == 112 and round(N * 7 * WATER) == 147
assert 1.1 < (202 - N * (FE + SO4)) / WATER / N < 1.2


@figure("f4-03-tablet-solved", size=(FULL, 1.5), aspect="auto", kind="graph",
        alt="Two bars to scale. The upper bar, 325 mg of ferrous sulfate, has 65 mg of iron, 112 mg of sulfate and 147 mg "
            "of water. The lower bar, 202 mg of the dried salt, has the same iron and the same sulfate and only 24 mg of "
            "water. The missing piece is marked: 123 mg of water that left.")
def tablet_solved(c):
    page(c, FULL, 1.5)
    x0, unit = 2.7, 10.4 / 325
    for k, (mass, words, m) in enumerate(ROWS):
        y = 2.25 - 1.5 * k
        c.text((x0 - 0.25, y + 0.62), r"\strut " + mass, pos="left", gap=0)
        c.text((x0 - 0.25, y + 0.17), r"\strut " + words, pos="left", gap=0, color="muted")
        x = x0
        for part, colour, name in ((N * FE, COUNT, "iron"), (N * SO4, None, "sulfate"), (m - N * (FE + SO4), MARK, "water")):
            w = part * unit
            c.polygon([(x, y), (x + w, y), (x + w, y + 0.8), (x, y + 0.8)], color="ink", width=1.0,
                      fill=tint(colour, 0.7) if colour else "white")
            c.text((x + w / 2, y + 0.4), rf"\strut {part:.0f}")
            if k == 0:
                c.text((x + w / 2, y + 1.07), r"\strut " + name, color=colour or "ink")
            x += w
        if k:
            c.path([(x, y), (x0 + 325 * unit, y), (x0 + 325 * unit, y + 0.8), (x, y + 0.8)], color="muted", width=1.0, dash="dashed")
            c.text(((x + x0 + 325 * unit) / 2, y + 0.4), r"\strut 123 of water, gone", color="muted")
