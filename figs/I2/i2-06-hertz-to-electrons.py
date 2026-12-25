"""I2, Chapter 6, fig:spn-hertz. Four steps from a shift in hertz to a number of single electrons."""

from _i2_06 import METAL, MOMENTS, TWIN, molar, page, say, shift
from chb.figlib import FULL, figure


@figure("i2-06-hertz-to-electrons", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A chain of five boxes: 148 hertz, 0.370 ppm, 4413 millionths of a cubic centimetre per mole, moment 3.18, and two single electrons. Under the arrows: divide by the frequency, divide by the concentration, multiply by the "
            "temperature and take the root, compare with the staircase.")
def hertz_to_electrons(c):
    page(c, FULL, 1.5)
    chi = molar(TWIN["Ni"])[-1][1]
    move = shift(chi, 20)
    boxed = (rf"{400 * move:.0f}\ \mathrm{{Hz}}", rf"{move:.3f}\ \mathrm{{ppm}}", rf"{chi * 1e6:.0f}\times10^{{-6}}", rf"{MOMENTS[TWIN['Ni']][-1]:.2f}", r"n=2")
    names = ("read", "shift", r"$\chi_\mathrm{m}$ in cm³/mol", "moment", "single electrons")
    steps = ("frequency", "concentration", "temperature", "staircase")
    xs = (1.2, 3.75, 6.9, 9.85, 12.1)
    ws = (0.95, 0.95, 1.3, 0.75, 0.75)
    for x, w, words, name in zip(xs, ws, boxed, names, strict=True):
        c.rounded_rect(x - w, 1.75, x + w, 2.65, 0.1, color=METAL, width=1.1, fill="white")
        c.label((x, 2.2), words, pos="center", gap=0)
        say(c, x, 3.05, name, small=True, hue="muted")
    for j, words in enumerate(steps):
        a, b = xs[j] + ws[j] + 0.08, xs[j + 1] - ws[j + 1] - 0.08
        c.arrow((a, 2.2), (b, 2.2), color="ink", width=1.1)
        say(c, (a + b) / 2, 1.25 if j % 2 == 0 else 0.75, words, small=True)
        c.segment(((a + b) / 2, 2.05), ((a + b) / 2, 1.5 if j % 2 == 0 else 1.0), color="light", width=0.8)
