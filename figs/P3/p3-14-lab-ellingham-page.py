"""P3, Chapter 14, fig:cou-lab-ellingham-page. Paper for the map with the two lines of carbon."""

from _p3_14 import CARBON, FULL, LINES, draw_line, figure, name, page, pl, words

H = 3.6


@figure("p3-14-lab-ellingham-page", size=(FULL, H), kind="graph",
        alt="Squared paper. The temperature runs from 200 to 2600 K, one square for 100 K, and the standard Gibbs energy for 1 mole of oxygen from 0 down to minus 1200 kilojoules, one square for 50. Only two lines are drawn, with their dots up to 1400 K: "
            "carbon dioxide, flat near minus 395, and carbon monoxide, which falls from minus 274 to minus 470.")
def paper(c):
    page(c, FULL, H)
    f = pl.Frame(c, (200, 2600), (-1200, 0), box=(1.6, 0.95, 12.6, 8.4))
    for t in range(200, 2601, 100):
        c.segment(f(t, -1200), f(t, 0), color="light", width=0.4)
    for g in range(-1200, 1, 50):
        c.segment(f(200, g), f(2600, g), color="light", width=0.4)
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(200, 2601, 400), yticks=range(-1200, 1, 200), over=0.25)
    for gas, dash, dy in (("CO2", "dashed", 0.3), ("CO", "solid", -0.3)):
        end = draw_line(c, f, gas, t1=1400, width=1.6, dash=dash)
        c.points([f(t, g) for t, g in LINES[gas] if 298 <= t <= 1400], r=1.8, color=CARBON)
        words(c, (end[0] + 0.12, end[1] + dy * 0.4), "carbon to " + name(gas), pos="right", colour=CARBON)
