"""S13, Chapter 1, fig:ray-summary. Three facts about the electron on the left, and the atom that follows from them on the right."""

from _s13_01 import (
    ELECTRON,
    FULL,
    IRON,
    bend,
    electron,
    figure,
    page,
    plate,
    proton,
    tint,
)


@figure("s13-01-summary-one-atom-three-facts", size=(FULL, 2.9), kind="drawing",
        alt="Left: three rows. A blue line bends to a plus plate: the charge is minus one. A small dot beside a large ball with H: about 1840 are as "
            "heavy. Three metal discs marked Al, Fe and Pt, each with an electron that leaves: in all atoms. Right: an atom with six electrons and a large question mark; "
            "beside it the words: the rest is plus 6, the rest is heavy, where is it?")
def summary(c):
    page(c, FULL, 2.9)
    x = 1.55
    y = 6.0
    plate(c, x - 0.9, x + 0.5, y + 0.4, 0.12)
    plate(c, x - 0.9, x + 0.5, y - 0.52, 0.12)
    proton(c, x + 0.75, y + 0.46, 0.13)
    c.path(bend(x - 1.0, x + 0.5, y - 0.2, 0.45, x + 1.1), color=ELECTRON, width=1.5)
    c.text((3.1, y), "Its charge is −1.", pos="right", gap=0)
    y = 3.75
    c.circle((x + 0.25, y), 0.52, color="ink", width=0.8, fill=tint(IRON, 0.75))
    c.label((x + 0.25, y), r"\mathrm{H}", pos="center")
    electron(c, x - 0.85, y, 0.09)
    c.text((3.1, y), "About 1840 are as heavy as H.", pos="right", gap=0)
    y = 1.5
    for k, metal in enumerate(("Al", "Fe", "Pt")):
        u = x - 0.9 + 0.8 * k
        c.rounded_rect(u - 0.3, y - 0.4, u + 0.3, y + 0.2, 0.04, color="ink", width=0.7, fill=tint(IRON, 0.7))
        c.label((u, y - 0.1), rf"\smash{{\mathrm{{{metal}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="footnotesize")
        c.arrow((u, y + 0.24), (u, y + 0.62), color=ELECTRON, width=0.8)
        electron(c, u, y + 0.74, 0.1)
    c.text((3.1, y), "It is in all atoms.", pos="right", gap=0)
    c.arrow((7.5, 3.75), (8.3, 3.75), color="ink", width=1.4)
    cx, cy = 10.7, 4.35
    c.circle((cx, cy), 1.95, color="muted", width=1.0, dash="dashed")
    for u, v in ((-1.2, 0.7), (0.2, 1.45), (1.3, 0.5), (0.95, -1.0), (-0.5, -1.4), (-1.45, -0.5)):
        electron(c, cx + u, cy + v, 0.15)
    c.text((cx, cy), "?", pos="center", size="large")
    c.text((cx, 1.95), "The rest has +6 and almost all", pos="below", gap=2)
    c.text((cx, 1.45), "of the mass. Where is it?", pos="below", gap=2)
