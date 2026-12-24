"""I2, Chapter 4, fig:cfs-neighbours. Copper in the blue and in the white salt, from the records 7061270 (atom Cu1) and 7061269."""

import math

from _i2_04 import model, page

from chb.figlib import FULL, figure

COLOURS = "real"
# places round the copper in angstroms, one of each opposite pair; the crystal is turned so that the two far neighbours stand up and down
BLUE = (("H2O", (-1.334, -1.226, -0.77)), ("H2O", (-0.544, 1.454, -1.223)), ("O", (-1.554, 0.857, 1.558)))
WHITE = (("O", (1.11, 0.445, 1.501)), ("O", (-1.14, 1.669, 0.3)), ("O", (-1.097, -1.669, 1.261)))


def upright(rows):
    """Turn the places so that the last one points up and the first one lies in the plane of x and z. Gives all six places in pm."""
    def unit(v):
        n = math.sqrt(sum(u * u for u in v))
        return [u / n for u in v]
    up = unit(rows[2][1])
    a = rows[0][1]
    h = sum(u * v for u, v in zip(a, up, strict=True))
    x = unit([u - h * v for u, v in zip(a, up, strict=True)])
    y = [up[1] * x[2] - up[2] * x[1], up[2] * x[0] - up[0] * x[2], up[0] * x[1] - up[1] * x[0]]
    out = []
    for kind, p in rows:
        q = [100 * sum(u * v for u, v in zip(p, e, strict=True)) for e in (x, y, up)]
        out += [(kind, tuple(q)), (kind, tuple(-u for u in q))]
    return out


@figure("i2-04-water-leaves-colour-leaves", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Two coppers with six neighbours in space. In the blue salt four water stand round the copper at 197 and 198 pm, and an oxygen of a "
            "sulfate above and below at 236 pm. In the white salt all six are oxygen atoms of sulfates: two at 192, two at 204 and two at 236 pm.")
def water_leaves_colour_leaves(c):
    page(c, FULL, 2.75)
    for x, rows, title, far in ((3.3, BLUE, "in the blue salt", (196.9, 197.6, 236.2)), (10.1, WHITE, "in the white salt", (191.9, 204.3, 236.2))):
        atoms = upright(rows)
        ways = [math.sqrt(sum(u * u for u in atoms[k][1])) for k in (0, 2, 4)]
        assert all(abs(a - b) < 0.15 for a, b in zip(ways, far, strict=True)), ways
        at = model(c, (x, 3.75), "Cu", atoms, 28, 18, 0.0098, rm=0.4, r=0.4)
        for k, w in zip((0, 2, 4), far, strict=True):
            p = max((at[k], at[k + 1]), key=lambda q: q[0] if k < 4 else q[1])
            dy = 0.0
            c.text((p[0] + 0.55, p[1] + dy), f"{w:.0f} pm", pos="right", gap=0, color="muted")
        c.text((x, 0.75), rf"\strut {title}", gap=0)
        c.text((x, 0.3), r"\strut " + ("four water, two sulfates" if x < 6 else "no water, six oxygen of sulfates"), gap=0, color="muted")
