"""P3, Chapter 3, fig:tab-net. A small piece of the net of formation values. The boxes are found by going round."""

from _p3_03 import HEAT, STOCK, STRUT, WORK, page, tint

from chb.figlib import FULL, figure

CO2, H2O = -393.51, -285.83                              # cox1989
STEAM, CO, NH3, CH4, ACID = 44.00, -282.98, -382.8, -890.36, -3226.8
FOUND = {"steam": H2O + STEAM, "CO": CO2 - CO, "NH3": 1.5 * H2O - NH3, "CH4": CO2 + 2 * H2O - CH4, "acid": 7 * CO2 + 3 * H2O - ACID}


def knot(c, x, y, w, name, value, found=True):
    c.rounded_rect(x - w / 2, y - 0.5, x + w / 2, y + 0.5, 0.12, color=WORK if found else STOCK, width=1.1, dash="dashed" if found else "solid",
                   fill=tint(WORK, 0.94) if found else tint(STOCK, 0.88))
    c.text((x, y + 0.2), STRUT + name, gap=0)
    c.text((x, y - 0.24), STRUT + f"${value:.2f}$" if isinstance(value, float) else STRUT + value, gap=0, color=WORK if found else STOCK)


def tie(c, p, q, text, at=0.5, side=(0.12, 0.0), pos="right"):
    c.segment(p, q, color=HEAT, width=1.3)
    m = (p[0] + at * (q[0] - p[0]) + side[0], p[1] + at * (q[1] - p[1]) + side[1])
    c.text(m, STRUT + text, color=HEAT, pos=pos, gap=0, size="footnotesize")


@figure("p3-03-net-of-values", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A net of knots. The elements with zero stand below. Full lines lead to carbon dioxide, minus 393.51, and liquid water, minus 285.83. On these hang, by "
            "measured heats, carbon monoxide, steam, methane, benzoic acid and ammonia, each in a dashed box with the value that was found.")
def net(c):
    page(c, FULL, 3.5)
    want = {"steam": -241.83, "CO": -110.53, "NH3": -45.9, "CH4": -74.81, "acid": -385.3}
    assert all(abs(FOUND[k] - v) < 0.06 for k, v in want.items())
    a, b = (4.4, 3.4), (8.9, 3.4)
    tie(c, (6.0, 1.3), (a[0], 2.9), "graphite burns", 0.55, (-0.25, 0), "left")
    tie(c, (7.4, 1.3), (b[0], 2.9), "hydrogen burns", 0.55, (0.25, 0))
    tie(c, (1.9, a[1]), (a[0] - 0.95, a[1]), "$-282.98$", 0.5, (0, 0.28), "center")
    tie(c, (b[0] + 0.95, b[1]), (11.45, b[1]), "$+44.00$", 0.5, (0, 0.28), "center")
    tie(c, (6.2, 5.15), (a[0] + 0.3, 3.9), "", 0.5)
    tie(c, (7.1, 5.15), (b[0] - 0.4, 3.9), "$-890.36$", 0.35, (0.15, 0.1))
    tie(c, (2.7, 7.1), (a[0] - 0.3, 3.9), "$-3226.8$", 0.45, (-0.15, 0), "left")
    c.path([(3.8, 7.6), (b[0] + 0.1, 7.6), (b[0] + 0.1, 3.9)], color=HEAT, width=1.3)          # led round the box of methane
    tie(c, (11.3, 6.6), (b[0] + 0.6, 3.9), "$-382.8$", 0.4, (0.2, -0.1))
    knot(c, 6.7, 0.8, 3.4, "the elements", "$0$, chosen", False)
    knot(c, *a, 1.9, r"$\mathrm{CO_2(g)}$", CO2, False)
    knot(c, *b, 1.9, r"$\mathrm{H_2O(l)}$", H2O, False)
    knot(c, 1.0, a[1], 1.8, r"$\mathrm{CO(g)}$", FOUND["CO"])
    knot(c, 12.4, b[1], 1.9, r"$\mathrm{H_2O(g)}$", FOUND["steam"])
    knot(c, 6.65, 5.6, 1.9, r"$\mathrm{CH_4(g)}$", FOUND["CH4"])
    knot(c, 2.6, 7.6, 2.4, "benzoic acid", f"${FOUND['acid']:.1f}$")
    knot(c, 11.6, 7.1, 1.9, r"$\mathrm{NH_3(g)}$", f"${FOUND['NH3']:.1f}$")
