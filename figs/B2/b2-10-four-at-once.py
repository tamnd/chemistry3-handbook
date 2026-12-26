"""B2, Chapter 10, fig:rsp-four-at-once. The pocket of Complex IV in three pictures."""

from _b2_10 import IRON, OXYGEN, SMALL, ball, card, cyt, electron, lines, page, say, water
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-10-four-at-once", size=(FULL, H), kind="drawing",
        alt="Three cards. Ready: iron and copper each hold one electron, and a molecule of oxygen comes between them. Given: the two oxygen atoms "
            "are apart, one at the iron and one at the copper; the iron gave two electrons, the copper one and an amino acid one. Filled again: four "
            "electrons came from four cytochromes c, eight hydrogen ions from inside, four of them went outside, and two water molecules left.")
def draw(c):
    page(c, FULL, H)
    for k, (x0, w) in enumerate(((0.15, r"\textbf{1} ready"), (4.65, r"\textbf{2} given"), (9.15, r"\textbf{3} filled again"))):
        x = x0 + 2.13
        card(c, x0, 0.3, x0 + 4.27, 6.3)
        say(c, x, 6.75, w)
        ball(c, x - 1.35, 4.6, IRON, 0.42, "Fe")
        ball(c, x + 1.35, 4.6, "#B45309", 0.42, "Cu")
        say(c, x - 1.35, 5.75, "haem", size=SMALL)
        say(c, x + 1.35, 5.75, "copper", size=SMALL)
        if k != 1:
            for u in (-1.35, 1.35):
                electron(c, x + u, 5.25, 0.11)
        if k < 2:
            d = 0.27 if k == 0 else 0.62
            for s in (-1, 1):
                c.circle((x + s * d, 4.6), 0.27, fill=OXYGEN, color=OXYGEN)
    x = 2.28
    lines(c, x, 3.3, ("each metal holds", "one electron;", r"now $\mathrm{O_2}$ comes in"))
    x = 6.78
    for j, (t, n) in enumerate((("iron gave", 2), ("copper gave", 1), ("an amino acid gave", 1))):
        say(c, 4.85, 3.3 - 0.5 * j, t, "right")
        for m in range(n):
            electron(c, 8.35 + 0.28 * m, 3.3 - 0.5 * j, 0.1)
    say(c, 4.85, 1.6, "both O atoms are apart,", "right")
    say(c, 4.85, 1.15, r"with 4 $\mathrm{e^-}$ at one go", "right")
    NEW = (r"4 $\mathrm{e^-}$ from 4 cyt.\ \textit{c}", r"8 $\mathrm{H^+}$ from inside:", r"\quad 4 into water", r"\quad 4 pumped outside", r"2 $\mathrm{H_2O}$ leave")
    for j, t in enumerate(NEW):
        say(c, 9.4, 3.3 - 0.5 * j, t, "right")
    c.arrow((4.44, 4.6), (4.63, 4.6), width=1.2)
    c.arrow((8.94, 4.6), (9.13, 4.6), width=1.2)
