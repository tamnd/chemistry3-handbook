"""P6, Chapter 4, fig:mon-summary. From the mass to the entropy in four steps."""

from _p6_04 import FACTOR, FULL, GREY, SMALL, WAY, arrow, card, disc, entropy, page, sinus, states, wave, words

from chb.figlib import figure


@figure("p6-04-summary-mass-to-entropy", size=(FULL, 2.2), kind="map",
        alt="Four cards with arrows. An atom of argon: 39.95 u. A short wave: 16.0 picometres. A field of many states with one "
            "atom: 1.006 times ten to the seventh states for each atom. Entropy: 154.85 joules per kelvin and mole.")
def f(c):
    page(c, FULL, 2.2)
    assert f"{states('Ar'):.3e}" == "1.006e+07" and f"{entropy('Ar'):.2f}" == "154.85" and f"{wave('Ar'):.1f}" == "16.0"
    rows = (("mass", "39.95 u", "of argon"), ("wavelength", "16.0 pm", "at 25 °C"), ("states, one atom", r"$1.006\times10^7$", "at 1 bar"),
            ("entropy", "154.85", "J/(K mol)"))
    for i, (a, b, d) in enumerate(rows):
        x = 0.2 + 3.35 * i
        card(c, x, 0.4, x + 2.95, 5.2, [], color=FACTOR if i == 3 else WAY, k=0.94)
        words(c, x + 1.47, 4.8, a)
        words(c, x + 1.47, 1.55, b, color=FACTOR if i == 3 else WAY)
        words(c, x + 1.47, 1.0, d, size=SMALL, color=GREY)
        if i < 3:
            arrow(c, (x + 2.98, 2.8), (x + 3.32, 2.8), width=1.5)
    disc(c, 1.67, 3.15, r=0.4)
    sinus(c, 3.95, 6.1, 3.15, 0.5, 4, color=WAY, width=1.6)
    for i in range(11):
        for j in range(9):
            here = (i, j) == (7, 5)
            c.circle((7.4 + 0.195 * i, 2.35 + 0.195 * j), 0.09 if here else 0.035, color=WAY if here else GREY, width=0.4,
                     fill=WAY if here else "white")
    words(c, 11.72, 3.35, r"$R\,(\ln\frac{q}{N}+\frac52)$")
