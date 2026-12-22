"""P2, Chapter 2, fig:sol-titration-particles. A small part of the flask at three points. The still twin of the moving
figure interactive/titration-particles, with eight molecules of acid."""

from _p2_02 import CLEAR, cation, places, tint, view_box
from _p2_02_acid import PINK, acid, ethanoate, hydroxide

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ACID_START = 8
W, H = 7.4, 5.4


@figure("p2-02-titration-particles", size=(FULL, 2.7), panels=3, kind="particles",
        alt="Three boxes with eight acid molecules at the start. After five hydroxide ions: three acid molecules, five "
            "ethanoate ions and five sodium ions. After eight: no acid, no hydroxide, eight of each ion. After ten: "
            "eight ethanoate ions, ten sodium ions and two hydroxide ions, and the box is pink.")
def titration_particles(*panels):
    for c, added, words, colour, seed in zip(panels, (5, 8, 10), ("acid left", "equal", "base left"),
                                             (CLEAR, tint(PINK, 0.88), tint(PINK, 0.68)), (4, 2, 7), strict=True):
        gone = min(added, ACID_START)
        whole, free = ACID_START - gone, added - gone
        assert added == gone + free                      # one sodium for each minus ion
        c.rounded_rect(0, 0, W, H, 0.3, color=None, width=0, fill=colour)
        view_box(c, 0, 0, W, H)
        spots = places(0, 0, W, H, [0.66] * whole + [0.64] * free + [0.42] * gone + [0.3] * added, seed=seed, gap=0.08)
        for k, p in enumerate(spots[:whole]):
            acid(c, p, 40 + 83 * k)
        for k, p in enumerate(spots[whole:whole + free]):
            hydroxide(c, p, 20 + 115 * k)
        for p in spots[whole + free:whole + free + gone]:
            ethanoate(c, p)
        for p in spots[whole + free + gone:]:
            cation(c, p, 0.3)
        c.text((W / 2, H + 0.75), f"{added} added")
        c.text((W / 2, -0.75), words)
        c.view(-0.2, W + 0.2, -3.1, H + 1.4)
    y = -2.45
    a, b, d = panels
    acid(a, (0.7, y), 40)
    a.text((1.5, y), "acid molecule", pos="right", gap=0)
    ethanoate(b, (0.6, y))
    b.text((1.3, y), "ethanoate ion", pos="right", gap=0)
    cation(d, (0.35, y), 0.3)
    d.label((0.85, y), ch.tex("Na+"), pos="right", gap=0)
    hydroxide(d, (3.6, y), 20)
    d.label((4.4, y), ch.tex("OH^-"), pos="right", gap=0)
