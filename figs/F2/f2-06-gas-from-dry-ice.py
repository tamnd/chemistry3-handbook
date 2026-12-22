"""F2, Chapter 6, fig:bat-gas-from-dry-ice. The gas from one kilogram of dry ice at 20 °C as a cube, beside a person of 1.7 m, on one scale."""

from _f2_06 import COLD, STEEL, tint

from chb.figlib import FULL, figure

LITRES = 1000 / 44.01 * 0.083145 * 293.15 / 1.013          # the gas law
EDGE = LITRES ** (1 / 3) * 10                              # cm
assert round(LITRES, -1) == 550 and round(EDGE) == 82


@figure("f2-06-gas-from-dry-ice", size=(FULL * 0.8, 2.6), kind="drawing",
        alt="A person of 1.7 metres beside a cube with an edge of 82 centimetres on the floor. The cube is the carbon dioxide gas that one kilogram of dry ice makes. It reaches to the hip of the person.")
def gas(c):
    c.view(-70, 250, -14, 180)
    c.segment((-60, 0), (240, 0), width=1.2)
    k = 0.36 * EDGE
    s = EDGE
    for pts, f in (([(60, 0), (60 + s, 0), (60 + s, s), (60, s)], 0.72), ([(60, s), (60 + s, s), (60 + s + k, s + k * 0.6), (60 + k, s + k * 0.6)], 0.86),
                   ([(60 + s, 0), (60 + s + k, k * 0.6), (60 + s + k, s + k * 0.6), (60 + s, s)], 0.6)):
        c.path(pts, closed=True, fill=tint(COLD, f), color=COLD, width=0.9)
    c.text((60 + s / 2, 48), "550 L", gap=0)
    c.text((60 + s / 2, 30), "of gas", gap=0, size="small")
    c.path([(60, -6), (60 + s, -6)], width=0.8, arrow="<->")
    c.text((60 + s / 2, -12), "82 cm", gap=0, size="small")
    body = tint(STEEL, 0.55)
    c.circle((0, 158), 12, fill=body, color=None)
    c.rounded_rect(-20, 78, 20, 143, 12, fill=body, color=None)
    for x in (-1, 1):
        c.rounded_rect(min(x * 2, x * 18), 0, max(x * 2, x * 18), 90, 6, fill=body, color=None)
        c.rounded_rect(min(x * 22, x * 32), 76, max(x * 22, x * 32), 140, 5, fill=body, color=None)
    c.path([(-46, 0), (-46, 170)], width=0.8, arrow="<->")
    c.text((-50, 88), "1.7 m", pos="left", gap=0, size="small")
