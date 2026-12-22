"""P1, Chapter 5, fig:lin-spectrum-ruler. All wavelengths on a scale on which each step is ten times shorter, with the
part that the eye sees, and what each kind of light does to atoms and molecules."""

import math

from _p1_05 import Strip, glass

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

LEFT, RIGHT = 1.0, -12.0                 # powers of ten of a metre at the two ends
KINDS = (("radio", 1.0, -1.0, "turns the", "nuclei in", "a magnet"),
         ("microwaves", -1.0, -3.0, "turns whole", "molecules", ""),
         ("infrared", -3.0, math.log10(750e-9), "shakes atoms", "in a molecule", ""),
         ("ultraviolet", math.log10(380e-9), -8.0, "moves outer", "electrons,", "breaks bonds"),
         ("X-rays", -8.0, -11.0, "moves inner", "electrons, maps", "crystals"),
         ("gamma", -11.0, -12.0, "comes", "from", "nuclei"))


@figure("p1-05-spectrum-ruler", size=(FULL, 2.75), kind="spectrum",
        alt="A long scale of wavelengths from 10 metres on the left to a millionth of a millionth of a metre on the right. Each "
            "mark is ten times shorter than the one before. In order: radio, microwaves, infrared, a very narrow window "
            "of visible light, ultraviolet, X-rays and gamma rays. Under each name stands what it does to matter. "
            "The visible window is drawn again above, much wider, from 750 to 380 nanometres.")
def spectrum_ruler(c):
    width = 13.3

    def x(p):
        return width * (LEFT - p) / (LEFT - RIGHT)

    lo, hi = 1.65, 2.45
    for i, (name, a, b, *does) in enumerate(KINDS):
        c.polygon([(x(a), lo), (x(b), lo), (x(b), hi), (x(a), hi)], color="muted", width=0.5,
                  fill=glass(0.93 if i % 2 else 0.82), layer=BACK)
        mid = (x(a) + x(b)) / 2
        c.text((mid, (lo + hi) / 2), name if name != "gamma" else "γ", pos="center")
        for j, word in enumerate(does):
            if word:
                c.text((mid, 0.78 - 0.37 * j), word, pos="center", size="footnotesize", color="muted")
    a, b = x(math.log10(750e-9)), x(math.log10(380e-9))
    Strip(c, b, a, lo, hi).band(step=370 / 16)               # red on the left here: the wavelength falls to the right
    for p in range(int(LEFT), int(RIGHT) - 1, -1):
        c.segment((x(p), lo), (x(p), lo - 0.12), color="ink", width=0.5)
        if p % 3 == 0 or p == 1:
            word = {1: "10 m", 0: "1 m", -3: "1 mm", -6: "1 µm", -9: "1 nm", -12: "1 pm"}[p]
            c.text((x(p), lo - 0.12), word, pos="below", gap=2, size="footnotesize")
    big = Strip(c, 10.6, 2.7, 3.4, 4.2).band()
    for t in range(400, 751, 50):
        c.segment((big.x(t), 4.2), (big.x(t), 4.32), color="ink", width=0.5)
        c.text((big.x(t), 4.32), str(t), pos="above", gap=2, size="footnotesize")
    c.text((2.55, 3.8), "visible light", pos="left", gap=2)
    c.text((10.75, 3.8), "wavelength in nm", pos="right", gap=2, size="footnotesize")
    for p, q in (((a, hi), (2.7, 3.4)), ((b, hi), (10.6, 3.4))):
        c.segment(p, q, color="muted", width=0.5, dash="dashed", layer=BACK)
