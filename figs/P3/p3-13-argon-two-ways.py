"""P3, Chapter 13, fig:sqz-argon-two-ways. One mole of argon with fixed walls and under a piston."""

from _p3_13 import AMMO, ARGON, ATM, HOT, HYDRO, NITRO, dot, gauge, page, rect, settle, words

from chb.figlib import FULL, figure

COLOURS = "real"
A0 = 2 * settle(1, 3, 0, 0, HOT, 100 * ATM)
A1 = 2 * settle(1, 3, 0, 1, HOT, 100 * ATM)
assert round(A0, 3) == 0.557 and round(A1, 3) == 0.474
SPOTS = [(0.36 + 0.5 * (k % 6) + 0.08 * (-1) ** (k // 6), 0.4 + 0.88 * (k // 6) + 0.26 * ((k * 5) % 3 - 1) * 0.8) for k in range(18)]
KINDS = "HANHXHNHAHHAHXHAHN"                      # three of N2, nine of H2, two of NH3 and four of argon
INKS = {"H": HYDRO, "N": NITRO, "X": AMMO, "A": ARGON}
assert [KINDS.count(k) for k in "NHXA"] == [3, 9, 2, 4]


@figure("p3-13-argon-two-ways", size=(FULL, 3.3), kind="apparatus",
        alt="Two vessels at 450 degrees Celsius after one mole of argon came in. On the left the walls are fixed, the gauge "
            "shows 129 atmospheres, and there are still 0.557 moles of ammonia. On the right a piston keeps 100 atmospheres, "
            "the volume is larger, and only 0.474 moles of ammonia are left.")
def argon_two_ways(c):
    page(c, FULL, 3.3)
    def vessel(x, h, gauge_at, head, lid):
        rect(c, x, 1.9, x + 3.2, 1.9 + 2.7, "white", "#4B5563", 1.3) if not lid else c.path([(x, 1.9 + h + 0.9), (x, 1.9), (x + 3.2, 1.9), (x + 3.2, 1.9 + h + 0.9)], color="#4B5563", width=1.3)
        if lid:
            rect(c, x + 0.04, 1.9 + h, x + 3.16, 1.9 + h + 0.3, "#B4BBC4", "#4B5563", 0.9)
            c.arrow((x + 1.6, 1.9 + h + 1.25), (x + 1.6, 1.9 + h + 0.35), color="#4B5563", width=1.6)
        for k, (u, v) in enumerate(SPOTS):
            dot(c, (x + u, 1.9 + v * h / 2.7), INKS[KINDS[k]], r=0.13)
        gauge(c, x + 4.15, 4.15, 0.62, gauge_at / 200, f"{gauge_at} atm")
        words(c, (x + 2.1, 7.7), head, color="mutedtext")


    vessel(0.8, 2.7, 129, "fixed walls", False)
    vessel(7.6, 3.3, 100, "constant pressure", True)
    c.segment((6.75, 0.4), (6.75, 7.9), color="light", width=0.9)
    for x, v, t in ((2.4, A0, "as before"), (9.2, A1, "less than before")):
        c.text((x, 1.25), f"{v:.3f} mol $\\mathrm{{NH_3}}$", color=AMMO)
        words(c, (x, 0.65), t, color="mutedtext")
    for k, (t, colour) in enumerate((("nitrogen", NITRO), ("hydrogen", HYDRO), ("ammonia", AMMO), ("argon", ARGON))):
        dot(c, (4.6, 2.95 - 0.5 * k), colour, r=0.13)
        words(c, (4.75, 2.95 - 0.5 * k), t, pos="right", color=colour, gap=2)
