"""B2, Chapter 10, fig:rsp-q-goes-round. Two rounds of Q at Complex III."""

from _b2_10 import ELECTRON, PROTON, Q, bend, cyt, electron, machine, page, proton, say, tray, wall
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-10-q-goes-round", size=(FULL, H), kind="drawing",
        alt="Two pictures of the same machine in a wall, outside above and inside below. In each one a full tray QH2 stands at the outer place and "
            "lets two hydrogen ions go outside. One of its electrons goes to a cytochrome c, the other one goes through the wall to the inner place. "
            "In round one an empty Q takes it and is half loaded. In round two the same Q gets its second electron and two hydrogen ions from "
            "inside.")
def draw(c):
    page(c, FULL, H)
    for k, x in enumerate((3.4, 10.15)):
        wall(c, x - 3.2, x + 3.2, 2.75, 5.0)
        machine(c, x - 1.55, 2.4, x + 1.55, 5.5, light=0.88)
        say(c, x, 7.7, (r"\textbf{first round}", r"\textbf{second round}")[k])
        tray(c, x - 0.75, 4.55, True, True, 0.34, "")
        say(c, x - 1.95, 4.55, r"$\mathrm{QH_2}$", "left")
        for u in (-1.0, -0.5):
            c.arrow((x + u, 4.98), (x + u, 6.2), color=PROTON, width=1.4)
            proton(c, x + u, 6.45, 0.17)
        cyt(c, x + 1.0, 6.3, True, 0.32)
        say(c, x + 1.5, 6.3, r"cyt.\ \textit{c}", "right")
        bend(c, (x - 0.35, 4.6), (x + 0.95, 5.9), -0.3, ELECTRON, 1.5)
        bend(c, (x - 0.4, 4.4), (x + 0.62, 3.45), 0.2, ELECTRON, 1.5)
        tray(c, x + 0.75, 3.1, bool(k), True, 0.34, "")
        if k == 0:
            electron(c, x + 0.75, 3.1)
        say(c, x + 1.95, 3.1, ("Q, half", r"$\mathrm{QH_2}$")[k], "right")
        if k:
            for u in (0.5, 1.0):
                proton(c, x + u, 1.35, 0.17)
                c.arrow((x + u, 1.57), (x + u, 2.68), color=PROTON, width=1.4)
        say(c, x, 0.5, ("one waits, half loaded", r"it is full again, with 2 $\mathrm{H^+}$ from inside")[k])
    c.arrow((6.45, 7.7), (7.1, 7.7), width=1.4)
    say(c, 0.25, 6.45, "outside", "right", "mutedtext")
    say(c, 0.25, 1.7, "inside", "right", "mutedtext")
