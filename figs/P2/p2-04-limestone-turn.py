"""P2, Chapter 4, fig:why-limestone-turn. The Gibbs energy of lime burning: the estimate, a better table and a kiln."""

from _p2_04 import KILN, LIME, STERN, SURR, T_JOHNSTON, gibbs, turn

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl


@figure("p2-04-limestone-turn", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="The Gibbs energy of lime burning against the temperature. A straight line falls from 130 kilojoules at 298 kelvin "
            "through zero at 1110 kelvin. Ten dots of a better table lie on the line at first and a little above it at the end. "
            "A tick marks 1171 kelvin, the measured temperature. A band from 1273 to 1698 kelvin is the inside of kilns.")
def limestone_turn(c):
    pl.plot_frame(c, 200, 1750, -100, 150, x="T", y="\\Delta G^\\circ", xunit="K", yunit="kJ/mol", xticks=(298, 500, 750, 1000, 1250, 1500),
                  yticks=(-100, -50, 0, 50, 100, 150))
    c.polygon([(KILN[0], -100), (KILN[1], -100), (KILN[1], 150), (KILN[0], 150)], fill=tint(SURR, 0.8), color=None, layer=BACK)
    c.segment((200, 0), (1750, 0), width=0.8)
    c.segment((298.15, gibbs(LIME)[2]), (1700, gibbs(LIME, 1700)[2]), color="accent", width=1.5)
    for t, g in STERN.items():
        c.point((t, g), r=2.3)
    c.segment((T_JOHNSTON, -9), (T_JOHNSTON, 9), width=1.8, color=SURR)
    c.text((T_JOHNSTON + 6, 10), "1171 K", pos="above", color=SURR, gap=2)
    c.text((turn(LIME) - 12, -5), "1110 K", pos="below left", color="accent", gap=2)
    c.text(((KILN[0] + KILN[1]) / 2, 122), "inside the kilns", color=SURR)
    c.text((900, 112), "limestone stays", color="muted")
    c.text((760, -62), "it can fall apart", color="muted")
