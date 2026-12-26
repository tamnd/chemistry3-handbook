"""P5, Chapter 1, fig:wlt-one-photon-five-numbers. One photon and its five numbers."""

from _p5_01 import FULL, GREY, SHAKE, box, figure, page, photon, say, units

H = 2.6
UM, THZ, EV_, KJ = units(2886)
CARDS = ((f"{UM:.3f} µm", "wavelength", "people with a grating"), (f"{THZ:.2f} THz", "frequency", "people with a clock"),
         ("2886 cm⁻¹", "wavenumber", "infrared and turning"), (f"{EV_:.3f} eV", "energy of one", "electrons, far ultraviolet"),
         (f"{KJ:.1f} kJ/mol", "energy of a mole", "chemists with bonds"))


@figure("p5-01-one-photon-five-numbers", size=(FULL, H), kind="drawing",
        alt="One photon in the middle of the top, and five cards below it. 3.465 micrometres, the wavelength, for people with a grating. 86.52 terahertz, the frequency, for people with a clock. 2886 waves for each centimetre, for infrared light and turning. 0.358 electronvolt for electrons. 34.5 kilojoules for a mole, for chemists with bonds.")
def draw(c):
    page(c, FULL, H)
    photon(c, (4.9, 5.9), (8.9, 5.9), SHAKE, waves=9, height=0.2, width=1.6, head=0.35)
    for k, (number, name, who) in enumerate(CARDS):
        x, y = (2.3 + 4.5 * k, 3.95) if k < 3 else (4.55 + 4.5 * (k - 3), 1.35)
        box(c, x, y, 4.2, 1.95, "", colour=SHAKE if k == 2 else GREY, strong=k == 2)
        say(c, x, y + 0.55, number, pos="center", size="normalsize")
        say(c, x, y - 0.02, name, pos="center")
        say(c, x, y - 0.57, who, pos="center", color="mutedtext", size="footnotesize")
    say(c, 9.1, 5.9, "one photon", color=SHAKE)
