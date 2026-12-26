"""P5, Chapter 1, fig:wlt-where-the-light-went. Ten photons that fit and ten that do not."""

from _p5_01 import BACK, FULL, GREY, SHAKE, W, figure, page, photon, say, says, tint

H = 3.1
TAKEN = {0: 6.0, 2: 8.3, 3: 5.1, 5: 7.4, 7: 8.9, 9: 6.2}             # which of the ten photons ends at which place


def gas(c, x, y, lifted):
    if lifted:
        c.circle((x, y), 0.31, color=SHAKE, width=0.9, fill=tint(SHAKE, 0.8), layer=BACK)
    c.circle((x - 0.12, y), 0.12, color="ink", width=0.7, fill=tint(GREY, 0.3))
    c.circle((x + 0.12, y), 0.13, color="ink", width=0.7, fill=tint("#B91C1C", 0.5))


@figure("p5-01-where-the-light-went", size=(FULL, H), kind="drawing",
        alt="Two tubes with the same molecules. Ten photons enter each one from the left. Above, six of them end at a molecule, which is ringed in orange, and four come out on the right. Below, with light of another energy, all ten pass between the molecules and come out.")
def draw(c):
    page(c, FULL, H)
    for y0, fits in ((4.35, True), (0.6, False)):
        c.rounded_rect(4.0, y0 - 0.38, 9.6, y0 + 2.68, 0.15, color=GREY, width=1.2, fill=tint(GREY, 0.95), layer=BACK)
        colour = SHAKE if fits else GREY
        for k in range(10):
            y = y0 + 0.255 * k
            end = TAKEN.get(k) if fits else None
            photon(c, (2.35, y), (end - 0.33 if end else 11.2, y), colour, waves=round(((end or 11.2) - 2.35) * (2.4 if fits else 2.0)), height=0.05, width=0.7, head=0.16)
        for k, x in TAKEN.items():
            gas(c, x, y0 + 0.255 * k + (0 if fits else -0.13 if k == 9 else 0.13), fits)
        say(c, 0.1, y0 + 1.65, "the light fits" if fits else "it does not fit", color=colour, size="normalsize")
        say(c, 0.1, y0 + 1.0, "10 go in")
        say(c, 11.35, y0 + 1.65, "4 come out" if fits else "10 come out")
        if fits:
            say(c, 11.35, y0 + 1.0, "6 are taken", color=SHAKE)
    says(c, W, 0.1, "invented")
