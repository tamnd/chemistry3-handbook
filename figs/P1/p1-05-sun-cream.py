"""P1, Chapter 5, fig:lin-sun-cream. What the light of the sun at the ground does to the DNA of skin, by wavelength, with
the energy of the packets above. The ranges are those of lawrence2018: sunlight at the ground begins near 295 nm, 295 to
320 nm does most of the damage, and 385 to 405 nm still does some."""

from _p1_05 import HC, MOLAR, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

LO, HI = 270, 470
assert [round(HC / w * MOLAR) for w in (295, 320, 400)] == [406, 374, 299]


@figure("p1-05-sun-cream", size=(FULL, 1.75), kind="spectrum",
        alt="A scale of wavelength from 270 to 470 nanometres with the energy of a mole of photons above it, from 443 to 255 "
            "kilojoules. Below 295 nanometres almost no sunlight reaches the ground. From 295 to 320 is the light that "
            "does most of the damage to DNA in skin. From 320 to 405 the damage is smaller and not zero. From 380 on the "
            "eye sees the light.")
def sun_cream(c):
    s = Strip(c, 0.6, 13.4, 0, 0.75, lo=LO, hi=HI)
    for a, b, fill in ((LO, 295, "#E5E7EB"), (295, 320, "#F59E0B"), (320, 380, "#FDE68A")):
        c.polygon([(s.x(a), 0), (s.x(b), 0), (s.x(b), 0.75), (s.x(a), 0.75)], color="muted", width=0.5, fill=fill)
    v = Strip(c, s.x(380), 13.4, 0, 0.75, lo=380, hi=HI)
    v.band()
    s.frame()
    s.scale(range(280, 461, 20), words=False)
    c.text((7.0, -0.45), "wavelength in nm", pos="below", gap=3)
    for m in range(260, 441, 20):
        x = s.x(HC * MOLAR / m)
        c.segment((x, 0.75), (x, 0.85), color="ink", width=0.5)
        c.text((x, 0.85), str(m), pos="above", gap=2, size="footnotesize")
    c.text((7.0, 1.2), "energy of a mole of packets, in kJ", pos="above", gap=3)
    for a, b, words in ((LO, 295, ("stays in", "the air")), (295, 320, ("most", "damage")), (320, 380, ("less damage,", "but some"))):
        for i, t in enumerate(words):
            c.text(((s.x(a) + s.x(b)) / 2, 0.54 - 0.32 * i), t, pos="center", size="footnotesize")
