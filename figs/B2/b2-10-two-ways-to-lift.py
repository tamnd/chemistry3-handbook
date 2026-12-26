"""B2, Chapter 10, fig:rsp-two-ways. A carrier that takes its protons along, and a pump of protein."""

from _b2_10 import BODY, ELECTRON, PROTON, SMALL, bend, electron, machine, page, proton, rect, say, tray, two, wall
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-10-two-ways-to-lift", size=(FULL, H), kind="drawing",
        alt="Left, a square tray with two electrons takes two hydrogen ions at the inner side of the wall, crosses the oil, and gives them up at the "
            "outer side, where its electrons go on. Right, electrons run down through a machine in the wall, the machine turns, and a hydrogen ion "
            "goes through a channel from inside to outside.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 6.4, 3.0, 4.4)
    wall(c, 7.2, 13.4, 3.0, 4.4)
    say(c, 3.3, 7.15, r"\textbf{a carrier takes them along}")
    say(c, 10.3, 7.15, r"\textbf{a machine lifts them}")
    tray(c, 1.6, 3.35, True, True, 0.32, "")
    tray(c, 4.6, 4.05, True, True, 0.32, "")
    c.arrow((2.05, 3.45), (4.1, 3.97), width=1.6)
    say(c, 3.0, 4.05, r"$\mathrm{QH_2}$")
    for x in (1.35, 1.85):
        proton(c, x, 1.7, 0.17)
        c.arrow((x, 1.92), (x, 2.95), color=PROTON, width=1.4)
    for x in (4.35, 4.85):
        c.arrow((x, 4.42), (x, 5.45), color=PROTON, width=1.4)
        proton(c, x, 5.7, 0.17)
    c.arrow((5.0, 4.05), (6.1, 4.75), color=ELECTRON, width=1.5)
    electron(c, 5.9, 5.0)
    electron(c, 6.15, 5.0)
    c.arrow((0.55, 2.35), (1.2, 3.2), color=ELECTRON, width=1.5)
    electron(c, 0.45, 2.1)
    electron(c, 0.7, 2.1)
    machine(c, 8.5, 2.4, 11.9, 5.0)
    c.path([(8.0, 5.4), (9.1, 4.6), (9.5, 3.7), (9.1, 2.8), (8.1, 2.1)], color=ELECTRON, width=1.6, arrow="->")
    electron(c, 7.75, 5.5)
    electron(c, 8.0, 5.65)
    rect(c, 10.9, 2.38, 11.35, 5.02, "white")
    for u in (10.9, 11.35):
        c.segment((u, 2.4), (u, 5.0), color=BODY, width=1.2)
    bend(c, (9.65, 3.7), (10.8, 3.7), 0.22, BODY, 1.4)
    say(c, 10.2, 3.25, "it turns", size=SMALL)
    proton(c, 11.125, 1.7, 0.17)
    c.arrow((11.125, 1.92), (11.125, 5.45), color=PROTON, width=1.4)
    proton(c, 11.125, 5.7, 0.17)
    say(c, 3.3, 0.95, r"Complex III: each \textbf{$\mathrm{QH_2}$} carries two across")
    say(c, 10.3, 0.95, "Complexes I and IV: channels in the protein")
    say(c, 0.25, 6.3, "outside", "right", "mutedtext")
    say(c, 2.6, 1.7, "inside", "right", "mutedtext")
