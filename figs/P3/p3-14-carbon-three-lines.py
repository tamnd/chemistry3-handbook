"""P3, Chapter 14, fig:cou-carbon-three-lines. The three reactions of carbon with 1 mol of oxygen."""

from _p3_14 import (
    FULL,
    PAY,
    SUM,
    UP,
    burning_co,
    crossing,
    draw_line,
    figure,
    gibbs,
    page,
    pl,
    words,
)

H = 3.1
MEET = crossing(lambda t: gibbs("CO", t), lambda t: gibbs("CO2", t), 800, 1200)
assert abs(MEET - 978) < 1


@figure("p3-14-carbon-three-lines", size=(FULL, H), kind="graph",
        alt="Three lines for 1 mole of oxygen from 298 to 1400 K. Carbon to carbon monoxide falls from minus 274 to minus 469 kilojoules, carbon to carbon dioxide stays near minus 395, and carbon monoxide to carbon dioxide rises from minus 515 "
            "to minus 323. All three pass through one point at 978 K.")
def three(c):
    page(c, FULL, H)
    f = pl.Frame(c, (200, 1400), (-600, -200), box=(1.6, 0.95, 9.4, 6.9))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(200, 1401, 200), yticks=range(-600, -199, 100), over=0.25)
    draw_line(c, f, "CO", t1=1400, colour=PAY, width=2.2)
    draw_line(c, f, "CO2", t1=1400, colour=SUM, width=2.2)
    f.curve(burning_co, 298.15, 1400, color=UP, width=2.2)
    c.points([f(MEET, gibbs("CO", MEET))], r=3.2, color="ink")
    words(c, f(MEET, gibbs("CO", MEET) + 55), f"{MEET:.0f} K")
    c.segment(f(MEET, -389), f(MEET, -357), color="muted", width=0.6)
    for value, rows, colour in ((burning_co(1400), r"$\ce{2CO + O2 -> 2CO2}$", UP), (gibbs("CO2", 1400), r"$\ce{C + O2 -> CO2}$", SUM), (gibbs("CO", 1400), r"$\ce{2C + O2 -> 2CO}$", PAY)):
        words(c, f(1420, value), rows, pos="right", colour=colour)
