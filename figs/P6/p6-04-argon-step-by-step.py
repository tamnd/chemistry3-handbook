"""P6, Chapter 4, fig:mon-argon-steps. The entropy of argon in five lines."""

from _p6_04 import BAR, DALTON, FACTOR, FULL, GREY, K_B, MASS, R, ROOM, WAY, arrow, card, log, page, wave, words

from chb.figlib import figure


@figure("p6-04-argon-step-by-step", size=(FULL, 3.2), kind="drawing",
        alt="Five lines with arrows from one to the next. Mass of an atom: 6.634 times ten to the minus 26 kilograms. "
            "Wavelength: 16.0 picometres. Room for one atom: 4.116 times ten to the minus 26 cubic metres. States for each "
            "atom: 1.0056 times ten to the seventh. Entropy of a mole: 154.85 joules per kelvin and mole.")
def f(c):
    page(c, FULL, 3.2)
    room = K_B * ROOM / BAR
    q = room / (wave("Ar") * 1e-12) ** 3
    assert (f"{MASS['Ar'] * DALTON:.3e}", f"{wave('Ar'):.1f}", f"{room:.3e}") == ("6.634e-26", "16.0", "4.116e-26")
    assert f"{q:.4e}" == "1.0056e+07" and f"{R * (log(q) + 2.5):.2f}" == "154.85"
    rows = (("mass of an atom", "39.95 u", r"$m = 6.634\times10^{-26}$ kg", GREY),
            ("wavelength", r"$\Lambda = h/\sqrt{2\pi mkT}$", r"$\Lambda = 16.0$ pm", WAY),
            ("room for one atom", "$kT/p$ at 25 °C, 1 bar", r"$4.116\times10^{-26}$ m$^3$", GREY),
            ("states for each atom", r"$q/N = kT/(p\,\Lambda^3)$", r"$q/N = 1.0056\times10^{7}$", WAY),
            ("entropy of a mole", r"$R\,(\ln(q/N) + \frac52)$", "154.85 J/(K mol)", FACTOR))
    for i, (a, b, d, color) in enumerate(rows):
        y = 6.75 - 1.5 * i
        card(c, 0.3, y, 4.3, y + 0.95, a, color=color)
        words(c, 6.6, y + 0.47, b)
        card(c, 8.9, y, 13.1, y + 0.95, d, color=color)
        if i:
            arrow(c, (11.0, y + 1.5), (11.0, y + 1.0), color=GREY, width=1.3)
