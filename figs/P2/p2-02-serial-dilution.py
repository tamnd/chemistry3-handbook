"""P2, Chapter 2, fig:sol-serial-dilution. Eight glasses and the number of dye molecules in each. The still twin of the
moving figure interactive/serial-dilution, with a factor of ten."""

from _p2_02 import GLASSES, dye_colour, glass

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

W, H, STEP = 1.9, 2.7, 2.75


@figure("p2-02-serial-dilution", size=(FULL, 1.75), kind="drawing",
        alt="Eight glasses in a row, from strong blue to clear. Under each stands the number of dye molecules in it: 7.6 "
            "times ten to the 17 in the first, one power of ten less in each next one, and 7.6 times ten to the 10 in "
            "the eighth.")
def serial_dilution(c):
    for k, n in enumerate(GLASSES):
        x = k * STEP
        glass(c, x, 0, W, H, 0.72, fill=dye_colour(10.0 ** -k))
        c.text((x + W / 2, H + 0.6), f"glass {k + 1}", color="muted")
        power = len(str(int(n))) - 1
        c.label((x + W / 2, -0.15), f"{n / 10 ** power:.1f}\\times 10^{{{power}}}", pos="below", size="footnotesize")
