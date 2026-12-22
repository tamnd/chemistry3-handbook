"""P1, Chapter 9, fig:bon-valley-of-two-atoms. The energy of two hydrogen atoms against the distance of their nuclei."""

from _p1_09 import MARK, energy_at, two_atoms

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# pm, the place of the picture, and the start of the thin line to it: the head of an arrow or the dot
DOTS = {50: (94, 112, 12), 74.14: (166, -435, -458), 200: (232, 112, 12)}


@figure("p1-09-valley-of-two-atoms", size=(FULL, 3.5), kind="graph",
        alt="A curve of energy against the distance of two hydrogen nuclei, from 0 to 340 pm. It comes down a steep "
            "wall on the left, has its lowest point, minus 458 kJ/mol, at 74 pm, and rises to zero on the right. Dots "
            "mark 50, 74 and 200 pm, each with a picture of the two atoms. An arrow from each dot up to zero gives "
            "the energy that parts the pair from there: 274, 458 and 58 kJ/mol.")
def valley(c):
    f = ph.Frame(c, (0, 340), (-500, 170), box=(0, 0, 11.6, 7.2))
    f.axes("d", "E", "pm", "kJ/mol", xticks=range(0, 341, 50), yticks=range(-500, 101, 100), grid=False)
    c.path([f(0, 0), f(340, 0)], color="muted", width=0.7, dash="dashed")
    ds = [d for d in (30 + 0.5 * k for k in range(621)) if energy_at(d) <= 160]
    f.curve((ds, [energy_at(d) for d in ds]), color=MARK)
    for d, (*at, start) in DOTS.items():
        e = energy_at(d)
        end = f(*at) + ((-1.2, -0.63) if d == 200 else (0, 0))      # the foot of the left atom, or behind the pair
        c.path([f(d, start), end], color="muted", width=0.5)
        two_atoms(c, *f(*at), d)
        c.arrow(f(d, e), f(d, 0), width=1.1)
        f.point(d, e)
        c.text(f(d, e / 2 if d != 200 else e), f"{-e:.0f}", pos="right" if d != 200 else "below right", gap=3)
    c.text(f(94, 112) + (0.95, 0), "50 pm", pos="right", gap=1)
    c.text(f(166, -435) + (1.15, 0), "74 pm", pos="right", gap=1)
    c.text(f(232, 112) + (1.9, 0), "200 pm", pos="right", gap=1)
    c.text(f(338, 0), "far apart: zero", pos="above left", gap=3)
