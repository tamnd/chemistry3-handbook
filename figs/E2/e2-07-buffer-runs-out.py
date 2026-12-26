"""E2, Chapter 7: the pH of a lake against its buffer, as a calculated curve with 76 measured lakes and the way of two ponds."""

from _e2_07 import COMPUTED, FULL, GREY, STUFF, Plot, figure, lake_ph, page, rows, squares, tint

H = 3.35


@figure("e2-07-buffer-runs-out", size=(FULL, H), kind="graph",
        alt="A graph of the pH from 4 to 8 against the buffer from minus 60 to 240 micromoles in a litre. A calculated curve starts at 4.2, climbs steeply around zero and bends to a flat part near 7.5. Seventy-six dots for lakes lie along it and mostly a little under it. One arrow goes from Mud Pond in the 1980s, minus 25 and 4.70, to minus 1 and 4.95. Another goes from Salmon Pond, 51 and 6.83, to 72 and 7.05.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.0, 1.25, 13.1, 7.75), (-60, 240), (4, 8))
    squares(c, p, range(-50, 250, 50), (5, 6, 7, 8))
    p.axes((-50, 0, 50, 100, 150, 200), (4, 5, 6, 7, 8), "buffer (ANC) in µmol of charge in a litre", "pH", fx="{:.0f}")
    p.upright(0, color=GREY, width=0.8)
    p.curve(lake_ph, color=COMPUTED, width=1.9, n=600)
    lakes = [(float(r["anc_ueq_l"]), float(r["ph_open_to_air"])) for r in rows("E2/epa-ponds/extract/lakes.csv") if r["samples_from_2015"]]
    p.dots(*zip(*lakes, strict=True), 1.7, tint(GREY, 0.15))
    for (a, b), (d, e) in (((-25, 4.70), (-1, 4.95)), ((51, 6.83), (72, 7.05))):
        p.dots([a], [b], 2.7, STUFF)
        c.arrow(p.at(a, b), p.at(d, e), color=STUFF, width=2.2)
    p.show("Mud Pond", (-36, 5.25), -26, 4.76, pos="above")
    p.show("Salmon Pond", (72, 6.2), 52, 6.78, pos="right")
    p.text(125, 7.75, "calculated, open to the air", COMPUTED)
    p.text(100, 5.62, "no buffer: the pH falls", pos="right")
    p.text(100, 5.32, "each dot is a lake, measured", GREY, pos="right")
    c.arrow(p.at(97, 5.62), p.at(12, 5.35), color="muted", width=0.9)
