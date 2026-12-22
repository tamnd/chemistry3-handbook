"""F4, Chapter 4, fig:cpx-thiourea. Thiourea with the cis and with the trans form of [PtCl2(NH3)2]."""

from _f4_complex import page, square
from _f4_tags import MARK, STRUT

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-thiourea-test", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Two rows. Above, the cis form of the platinum complex and thiourea: all four ligands leave, and a platinum with four "
            "tu remains, with a charge of 2 plus, as yellow needles. Below, the trans form and thiourea: only the two chlorides "
            "leave, and a platinum with two tu and two ammonia across from each other remains, as white needles.")
def thiourea_test(c):
    page(c, FULL, 3.0)
    for y, start, end, name, leave, words, hue in (
            (5.75, ("Cl", "Cl", "NH3", "NH3"), ("tu",) * 4, "cis", r"2\,\mathrm{Cl^-},\ 2\,\mathrm{NH_3}", "yellow needles", "#FDE68A"),
            (2.0, ("Cl", "NH3", "Cl", "NH3"), ("tu", "NH3", "tu", "NH3"), "trans", r"2\,\mathrm{Cl^-}", "white needles", "#FFFFFF")):
        square(c, 2.0, y, "Pt", start, s=1.25, r=0.4, m=0.36)
        square(c, 8.2, y, "Pt", end, s=1.25, r=0.4, m=0.36)
        c.label((9.55, y + 1.15), "2+", pos="right", gap=0)
        c.arrow((3.75, y), (6.45, y), color="ink", width=1.4)
        c.text((5.1, y + 0.35), STRUT + ("4 tu" if name == "cis" else "2 tu") + ", hot water", color="mutedtext")
        c.text((5.1, y - 0.38), STRUT + "leave:", color="mutedtext")
        c.label((5.1, y - 0.85), leave, pos="center", color=MARK)
        c.text((2.0, y - 1.7), rf"\strut \textit{{{name}}}", color=MARK)
        for k, (u, v) in enumerate(((0, 0.55), (0.25, 0.1), (-0.05, -0.3), (0.3, -0.62))):
            t = (0.55, 0.13 if k % 2 else -0.1)
            p, q = (11.0 + u, y + v), (11.0 + u + 1.15, y + v + 2 * t[1])
            n = (-0.055 * (q[1] - p[1]), 0.055)
            c.polygon([(p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] + 0.12, q[1]), (q[0] - n[0], q[1] - n[1]),
                       (p[0] - n[0], p[1] - n[1]), (p[0] - 0.12, p[1])], fill=hue, width=0.8)
        c.text((11.75, y - 1.7), STRUT + words, color="mutedtext")
