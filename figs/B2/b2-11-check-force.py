"""B2, Chapter 11, fig:mtc-check-force. Three invented cells with their voltage and pH."""

from _b2_11 import ELECTRON, GREY, SMALL, WATER, card, page, say, tint
from chb.figlib import FULL, figure

H = 2.5


@figure("b2-11-check-force", size=(FULL, H), kind="drawing",
        alt="Three round cells A, B and C. A: 150 millivolts, pH 7.0 outside and 7.6 inside. B: 60 millivolts, pH 6.0 outside and 7.8 inside. C: 180 "
            "millivolts, pH 8.4 outside and 7.8 inside.")
def draw(c):
    page(c, FULL, H)
    for x, w, mv, out, inn in ((2.3, "A", 150, "7.0", "7.6"), (6.8, "B", 60, "6.0", "7.8"), (11.3, "C", 180, "8.4", "7.8")):
        card(c, x - 2.1, 0.75, x + 2.1, 6.05, fill=tint(WATER, 0.94))
        say(c, x - 1.75, 5.65, r"\textbf{" + w + "}")
        say(c, x + 0.1, 5.65, "outside: pH " + out)
        c.circle((x, 3.0), 1.75, fill=tint(GREY, 0.6), color=GREY, width=1.2)
        c.circle((x, 3.0), 1.52, fill="white", color=GREY, width=1.2)
        say(c, x, 3.5, "inside")
        say(c, x, 3.0, "pH " + inn)
        say(c, x, 2.4, r"$-$" + f"{mv} mV", color=ELECTRON)
    say(c, 6.8, 0.3, "invented for this page; the voltage is that of the inside against the outside", color="mutedtext", size=SMALL)
