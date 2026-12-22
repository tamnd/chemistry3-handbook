"""P1, Chapter 8, fig:pul-gallium-surprise. The radii of the groups 1 and 13 down the table."""

from _p1_08 import LEFT, PUSH, RADIUS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ONE, THIRTEEN = ("Li", "Na", "K", "Rb"), ("B", "Al", "Ga", "In")
# what the rules of Slater leave for the outer electron: Al 3.50, Ca 2.85, Ga 5.00
assert round(31 - (2 * 0.35 + 18 * 0.85 + 10), 2) == 5.0 and round(13 - (2 * 0.35 + 8 * 0.85 + 2), 2) == 3.5


@figure("p1-08-gallium-surprise", size=(WIDE, 2.8), kind="graph",
        alt="Covalent radii in picometres for the periods 2 to 5. Group 1 climbs at each step: lithium 128, sodium 166, "
            "potassium 203, rubidium 220. Group 13 climbs from boron, 84, to aluminium, 121, then stays flat at gallium, "
            "122, and climbs again to indium, 142.")
def gallium(c):
    f = ph.Frame(c, (1.6, 5.4), (0, 250), box=(0, 0, 7.2, 4.6))
    f.axes(r"\text{period}", r"\text{radius}", "", "pm", xticks=(2, 3, 4, 5), yticks=range(0, 251, 50), grid=False)
    for names, colour, dash, where in ((ONE, PUSH, "dashed", "above"), (THIRTEEN, LEFT, "solid", "below")):
        ys = [RADIUS[s] for s in names]
        f.curve(((2, 3, 4, 5), ys), color=colour, width=1.2, dash=dash)
        for p, s, y in zip((2, 3, 4, 5), names, ys, strict=True):
            c.point(f(p, y), color=colour, r=2.4)
            c.label(f(p, y), rf"\mathrm{{{s}}}\ {y}", pos=where, color=colour, gap=4)
    c.arrow(f(3.5, 45), f(3.5, 112), width=1.0)
    c.text(f(3.5, 42), "flat: ten 3d electrons came in between", pos="below", gap=1)
