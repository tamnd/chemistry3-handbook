"""T6, Chapter 13, section 4. A tank whose catalyst grows."""

from _t6 import LINE, TANK, page, panel, rect, says, scatter, tint, words
from _t6_13 import FOOD, LIVE, cell
from _vessels import tank

from chb.figlib import FULL, MARK, figure

H = 2.75


@figure("t6-13-tank-of-cells", size=(FULL, H), kind="drawing",
        alt="A stirred tank with green ovals for the cells. Food, drawn as small ochre dots, runs in from the left, and the mixture of cells and leftover food runs out at the right. Beside it stand the two processes: growth, where one cell and food become two cells, and outflow, where a cell is carried away.")
def draw(c):
    page(c, FULL, H)
    t = tank(c, 3.6, 1.0, w=3.6, h=3.9, level=0.8, left=0.0, colour=TANK, reach=1.1, feed=0.0)
    for x, y in scatter(26, 1.95, 1.75, 5.25, 4.0, r=0.17, seed=11):
        if abs(x - 3.72) > 0.2 and not (y < 1.8 and 2.6 < x < 4.8):
            cell(c, x, y, 0.14, turn=x * 5)
    for x, y in scatter(9, 1.95, 1.2, 5.25, 4.0, r=0.1, seed=4):
        c.circle((x, y), 0.05, fill=FOOD, color=FOOD, width=0.5, layer=MARK)
    for k in range(5):
        c.circle((0.85 + 0.3 * k, t["in"][1] + (0.06 if k % 2 else -0.06)), 0.05, fill=FOOD, color=FOOD, width=0.5, layer=MARK)
    cell(c, 5.75, t["out"][1], 0.09, turn=0.3)
    words(c, 1.3, 5.95, "fresh food")
    words(c, 6.65, t["out"][1] - 0.7, ["cells and", "leftover food"])
    words(c, 3.6, 0.5, r"volume $V$")
    panel(c, 7.9, 3.75, 13.3, 6.6, "growth", colour=LIVE)
    cell(c, 8.9, 4.75, 0.24)
    words(c, 9.45, 4.75, "+")
    for a in range(4):
        c.circle((9.85 + 0.17 * (a % 2), 4.67 + 0.17 * (a // 2)), 0.055, fill=FOOD, color=FOOD, width=0.5, layer=MARK)
    c.arrow((10.45, 4.75), (11.2, 4.75), color=LINE, width=1.4)
    cell(c, 11.75, 4.75, 0.24)
    cell(c, 12.5, 4.75, 0.24, turn=0.9)
    words(c, 10.6, 5.65, r"$+\,\mu\,c_\mathrm{X}$")
    panel(c, 7.9, 0.65, 13.3, 3.5, "outflow", colour=TANK)
    rect(c, 8.4, 1.3, 9.9, 2.0, colour=None, width=0, fill=tint(TANK, 0.8))
    cell(c, 9.2, 1.65, 0.24)
    c.arrow((9.95, 1.65), (11.4, 1.65), color=TANK, width=1.6)
    cell(c, 12.0, 1.65, 0.24, turn=0.1)
    words(c, 10.6, 2.55, r"$-\,D_\mathrm{dil}\,c_\mathrm{X}$")
    says(c, 13.35, 0.2, "model, not to scale")
