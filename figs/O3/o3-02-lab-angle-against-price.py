"""O3, Chapter 2: lab angle against price."""

from _o3_02_draw import FULL, page, axes, BACK, np, figure


@figure("o3-02-lab-angle-against-price", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="An empty page for the results. Across, the gap in sides from 0 to 2. Upwards, the strain for each CH2 group from "
            "0 to 40 kilojoules per mole. There is a light grid and no point.")
def lab_angle_against_price(c):
    page(c, FULL, 2.9)
    at = axes(c, (2.2, 11.6, 1.35, 6.5), (0, 2), (0, 40), [0, 0.5, 1, 1.5, 2], [0, 10, 20, 30, 40], "gap between the ends, in sides", "strain for each $\\mathrm{CH_2}$, kJ/mol")
    for u in np.arange(0.1, 2.01, 0.1):
        c.segment(at(u, 0), at(u, 40), color="muted", width=0.35, layer=BACK)
    for v in range(2, 41, 2):
        c.segment(at(0, v), at(2, v), color="muted", width=0.35, layer=BACK)
