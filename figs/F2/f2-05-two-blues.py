"""F2, Chapter 5, fig:mak-two-blues. Two flasks with one label. The blue follows the law of Beer and Lambert (P2, Section 2.6): the light that is left in each colour is a power of the concentration."""

from _f2_05 import STEEL, flask, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

STRONG, WEAK = 0.100, 1.596 / 249.68 / 0.100        # mol/L; the second is the dry mass, taken from the bottle of the pentahydrate
LEFT = (0.36, 0.68, 0.93)                           # the shares of red, green and blue light that 0.100 mol/L lets through
assert abs(WEAK - 0.0639) < 5e-5


def blue(c):
    """The colour of the solution with c mol/L, for a glass of this width."""
    return "#" + "".join(f"{round(255 * s ** (c / STRONG)):02X}" for s in LEFT)


@figure("f2-05-two-blues", size=(FULL, 2.7), kind="drawing",
        alt="Two volumetric flasks stand side by side on white paper. Both are filled to the ring, and both labels say copper(II) sulfate, "
            "0.100 moles per litre. The liquid in the left flask is a clear strong blue, and the liquid in the right one is much paler.")
def two_blues(c):
    c.view(-15, 15, -2.0, 15.0)
    c.polygon([(-11.5, -1.7), (11.5, -1.7), (9.6, 1.4), (-9.6, 1.4)], fill="white", color=STEEL, width=0.8)
    for x, strength in ((-4.6, STRONG), (4.6, WEAK)):
        flask(c, (x, 0), 100, fill=blue(strength), line=blue(0.16))
        c.rounded_rect(x - 2.3, 1.55, x + 2.3, 3.75, 0.12, fill="white", color=STEEL, width=0.7)
        c.text((x, 3.05), r"$\mathrm{CuSO_4}$", size="footnotesize", gap=0)
        c.text((x, 2.15), "0.100 mol/L", size="footnotesize", gap=0)
    c.text((-7.9, 11.0), "bench 1", pos="left", color="muted")
    c.text((7.9, 11.0), "bench 2", pos="right", color="muted")
