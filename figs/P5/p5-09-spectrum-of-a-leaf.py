"""P5, Chapter 9, fig:cfl-leaf-spectrum. The measured spectra of two green dyes and an orange one."""

from _p5_09 import CAROTENE, FULL, GREEN_A, GREEN_B, Frame, W, WAVES, curve, dye, figure, page, say, says, strip

H = 3.1


@figure("p5-09-spectrum-of-a-leaf", size=(FULL, H), kind="spectrum",
        alt="Absorbance of one mole in a litre against the wavelength from 380 to 700 nm for three dyes. Chlorophyll a has a high band at 428 nm and a lower one at 662 nm. Chlorophyll b has a high band at 453 nm and a small one at 642 nm. Beta-carotene has a broad band between 400 and 500 nm with a top at 451 nm. Between 520 and 600 nm all three curves are low.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (380, 700), (0, 165), (1.4, 1.75, W - 0.4, 7.0))
    strip(c, f(400, 0)[0], f(700, 0)[0], 1.45, 1.75)
    c.segment(f(380, 0), f(700, 0), width=0.9)
    c.segment(f(380, 0), f(380, 165), width=0.9)
    for t in range(0, 161, 40):
        p = f(380, t)
        c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
        say(c, p[0] - 0.18, p[1], str(t), pos="left", size="footnotesize")
    for t in range(400, 701, 50):
        p = f(t, 0)
        c.segment((p[0], 1.45), (p[0], 1.35), width=0.8)
        say(c, p[0], 1.1, str(t), pos="center", size="footnotesize")
    for name, colour, dash in (("chlorophyll_a", GREEN_A, "solid"), ("chlorophyll_b", GREEN_B, "dashed"), ("beta_carotene", CAROTENE, "dotted")):
        curve(c, f, WAVES, dye(name) / 1000, colour, 1.6, dash)
    say(c, 1.5, 7.35, "absorbance of 1 mol/L in 1 cm, divided by 1000", color="mutedtext")
    say(c, *f(674, 95), "chlorophyll a", pos="center", color=GREEN_A)
    say(c, *f(470, 150), "chlorophyll b", color=GREEN_B)
    say(c, *f(500, 100), "beta-carotene", color=CAROTENE)
    say(c, *f(560, 32), "little is taken here", pos="center", color="mutedtext")
    say(c, 1.4, 0.45, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured in solutions")
