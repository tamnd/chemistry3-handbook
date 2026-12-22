"""F4, Chapter 11, fig:han-from-what. Which signs come from the drawing and which one comes from a measurement."""

from _f4_11 import PLACE, card, molecules, note, page
from _f4_skel import skeleton

from chb.figlib import FULL, figure, physics, tint

COLOURS = "real"


@figure("f4-11-which-sign-from-what", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left: a wedge drawing of a molecule on a sheet. Four arrows lead from it to R and S, E and Z, D and L, alpha and beta. Right: a tube with a "
            "solution between two films. One arrow leads from it to plus and minus. No arrow joins the two sides.")
def which_sign(c):
    page(c, FULL, 2.4)
    card(c, 0.3, 1.6, 4.1, 5.0)
    skeleton(c, molecules.structure("structures/carvone-r.yaml"), (2.2, 3.35), 0.68)
    note(c, (2.2, 0.95), "a drawing", "ink")
    for y, s, words in ((5.1, r"\emph{R}, \emph{S}", "a tournament"), (3.9, r"\emph{E}, \emph{Z}", "a tournament"),
                        (2.7, "D, L", "glyceraldehyde"), (1.5, "α, β", "the ring")):
        c.arrow((4.25, 3.3 + (y - 3.3) * 0.5), (5.0, y), color=PLACE[2], width=1.1)
        c.text((6.0, y + 0.2), rf"\textbf{{{s}}}", color=PLACE[2])
        note(c, (6.15, y - 0.25), words, size="small")
    c.segment((7.4, 0.6), (7.4, 5.6), color="light", width=0.8)
    y = 3.6
    c.path([(10.3, y - 0.35), (12.4, y - 0.35), (12.4, y + 0.35), (10.3, y + 0.35)], closed=True, fill=tint("accent", 0.8), color="ink", width=1.0)
    for x in (9.95, 12.75):
        physics.ellipse(c, (x, y), 0.16, 0.65, fill=tint("#475569", 0.75), color="#475569", width=0.9)
    note(c, (11.35, 0.95), "a measurement", "ink")
    c.arrow((9.6, y), (8.9, y), color=PLACE[1], width=1.1)
    c.text((8.3, y), r"\textbf{(+), (−)}", color=PLACE[1])
