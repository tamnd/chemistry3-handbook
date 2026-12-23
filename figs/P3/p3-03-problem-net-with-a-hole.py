"""P3, Chapter 3, fig:tab-problem-net. Four stations with the same atoms, five measured sides and one gap."""

from _p3_03 import F, HEAT, STOCK, STRUT, WORK, page, tint

from chb.figlib import FULL, figure

W = 0.9 * FULL
CH4, CO, CO2, H2O = F["CH4"], F["CO"], F["CO2"], F["H2O(g)"]
FIRES = (CO2 + 2 * H2O - CH4, CO2 + 3 * H2O - CO, 4 * H2O)
SHIFT, WAY = CO2 - CO - H2O, CO2 - CH4 - 2 * H2O


@figure("p3-03-problem-net-with-a-hole", size=(W, 3.4), aspect="auto", kind="drawing",
        alt="Four boxes. Methane with two steam at the upper left, carbon monoxide with three hydrogen and one steam at the upper right, carbon dioxide with four hydrogen in the "
            "middle, burnt gases below. Sides: minus 802.36, minus 1008.47, minus 967.32, minus 41.15, plus 164.96, and the upper one a question mark.")
def net(c):
    page(c, W, 3.4)
    assert [round(v, 2) for v in (*FIRES, SHIFT, WAY)] == [-802.35, -1008.46, -967.3, -41.15, 164.95] or [round(v, 1) for v in (*FIRES, SHIFT, WAY)] == [-802.4, -1008.5, -967.3, -41.2, 165.0]
    P = {"a": (2.4, 7.6, 3.9, r"$\mathrm{CH_4 + 2\,H_2O}$"), "b": (9.7, 7.6, 4.2, r"$\mathrm{CO + 3\,H_2 + H_2O}$"),
         "m": (6.05, 4.7, 3.4, r"$\mathrm{CO_2 + 4\,H_2}$"), "e": (6.05, 1.0, 5.6, r"burnt gases, $\mathrm{CO_2 + 4\,H_2O}$")}
    h = 0.45

    def arrow(p, q, text, at, pos, col=HEAT, dash="solid"):
        c.arrow(p, q, color=col, width=1.6, dash=dash)
        c.text(at, STRUT + text, color=col, pos=pos, gap=0)

    arrow((4.45, 7.6), (7.5, 7.6), "?", (6.0, 7.95), "center", WORK, "dashed")
    arrow((2.9, 7.1), (4.9, 5.2), "$+164.96$", (4.15, 6.35), "right")
    arrow((9.2, 7.1), (7.2, 5.2), "$-41.15$", (7.95, 6.35), "left")
    arrow((1.6, 7.1), (3.4, 1.5), "$-802.36$", (2.25, 4.2), "left")
    arrow((10.5, 7.1), (8.7, 1.5), "$-1008.47$", (9.85, 4.2), "right")
    arrow((6.05, 4.2), (6.05, 1.5), "$-967.32$", (6.2, 2.9), "right")
    for x, y, w, t in P.values():
        c.rounded_rect(x - w / 2, y - h, x + w / 2, y + h, 0.12, color=STOCK, width=1.1, fill=tint(STOCK, 0.9))
        c.text((x, y), STRUT + t if not t.startswith("$") else t, gap=0)
