"""P6, Chapter 6, fig:oph-step. The step from ortho to para in the units of four trades."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, ODD, R, SMALL, STEP, STORE, TH, arrow, h2, page, words

from chb.figlib import figure

K_B = 1.380649e-23


@figure("p6-06-one-step-down", size=(FULL, 2.6), kind="energy-profile",
        alt="Two levels. Above J = 1, ortho, below J = 0, para, and an arrow down. The step is 171 kelvin, 118.6 per centimetre, 2.36 times "
            "ten to the minus 21 joules for one molecule and 1419 joules for one mole.")
def f(c):
    page(c, FULL, 2.6)
    c.segment((0.6, 5.0), (5.6, 5.0), color=ODD, width=2.2)
    c.segment((0.6, 1.3), (5.6, 1.3), color=EVEN, width=2.2)
    words(c, 0.6, 5.35, "$J=1$, ortho", pos="right", color=ODD)
    words(c, 0.6, 0.9, "$J=0$, para", pos="right", color=EVEN)
    h2(c, 4.4, 5.6, True, r=0.36)
    h2(c, 4.4, 1.9, False, r=0.36)
    arrow(c, (2.4, 4.85), (2.4, 1.45), color=ENERGY, width=2.2)
    words(c, 2.65, 3.15, "heat goes out", pos="right", color=ENERGY)
    wave = 2 * TH / 1.438777
    assert round(2 * TH) == 171 and f"{wave:.1f}" == "118.6" and abs(STEP / R - 2 * TH) < 1e-9 and round(STEP) == 1419
    words(c, 6.7, 5.75, "the same step, four units", pos="right", color=STORE)
    for i, (v, who) in enumerate(((f"{2 * TH:.0f} K", "against $kT$"), (f"{wave:.1f} cm$^{{-1}}$", "in the language of light"),
                                  (f"${2e21 * TH * K_B:.2f}\\times10^{{-21}}$ J", "for one molecule"), (f"{STEP:.0f} J/mol", "for one mole"))):
        y = 4.75 - 1.0 * i
        c.segment((6.7, y - 0.42), (13.0, y - 0.42), color=GREY, width=0.3)
        words(c, 6.7, y, v, pos="right", color=ENERGY)
        words(c, 13.0, y, who, pos="left", size=SMALL, color=GREY)
