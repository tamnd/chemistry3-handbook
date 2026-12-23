"""Lines and bars on a scale that goes from left to right, for light and for the masses of atoms.

A line of light stands at its wavelength and has about the colour that an eye sees there. The colour comes from a short
rule for a screen and is no measurement, so the number under a line is what counts. A bar for a mass has a height.
"""

from itertools import pairwise

from chb.figlib import FILL, tint

DARK = "#1F2328"


def colour(nm):
    """About the colour of light with this wavelength in nm on a screen: six straight pieces, darker at the two ends."""
    if not 380 <= nm <= 750:
        raise ValueError(f"{nm} nm is not light that an eye sees")
    ends = [(380, (0.5, 0, 1)), (440, (0, 0, 1)), (490, (0, 1, 1)), (510, (0, 1, 0)), (580, (1, 1, 0)), (645, (1, 0, 0)), (750, (1, 0, 0))]
    for (a, p), (b, q) in pairwise(ends):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            rgb = [u + t * (v - u) for u, v in zip(p, q)]
            break
    low = 0.35 + 0.65 * (nm - 380) / 40 if nm < 420 else 0.35 + 0.65 * (750 - nm) / 50 if nm > 700 else 1.0
    return "#" + "".join(f"{round(255 * (v * low) ** 0.8):02X}" for v in rgb)


class Scale:
    """A scale from lo to hi in a box (x0, y0, x1, y1) of the page. scale(v) is the x of the value v."""

    def __init__(self, c, box, lo, hi, dark=False):
        self.c, self.box, self.lo, self.hi, self.dark = c, box, lo, hi, dark
        x0, y0, x1, y1 = box
        if dark:
            c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=DARK, layer=FILL)

    def __call__(self, v):
        x0, _, x1, _ = self.box
        if not self.lo <= v <= self.hi:
            raise ValueError(f"{v} is outside the scale from {self.lo} to {self.hi}")
        return x0 + (x1 - x0) * (v - self.lo) / (self.hi - self.lo)

    def axis(self, ticks, name="", unit="", numbers=None):
        """The axis under the box, with its ticks, their numbers and the name with the unit in brackets."""
        x0, y0, x1, _ = self.box
        self.c.segment((x0, y0), (x1, y0), color="ink", width=0.6)
        for k, v in enumerate(ticks):
            self.c.segment((self(v), y0), (self(v), y0 - 0.09), color="ink", width=0.6)
            self.c.label((self(v), y0 - 0.09), numbers[k] if numbers else f"{v:g}", pos="below", size="footnotesize", gap=1.5, tick=True)
        if name:
            self.c.text(((x0 + x1) / 2, y0 - 0.72), f"{name} ({unit})" if unit else name)

    def line(self, nm, label="", width=1.6, colour_of=None):
        """A line of light over the whole height of the box, with a label over it."""
        _, y0, _, y1 = self.box
        self.c.segment((self(nm), y0), (self(nm), y1), color=colour_of or colour(nm), width=width)
        if label:
            self.c.label((self(nm), y1), label, pos="above", size="footnotesize", gap=1.5, tick=True)

    def band(self, a, b, n=74):
        """All colours from a to b, side by side, as from a lamp with a hot wire."""
        _, y0, _, y1 = self.box
        s = (b - a) / n
        for k in range(n):
            u, v = self(a + k * s), self(min(b, a + (k + 1.3) * s))
            self.c.path([(u, y0), (v, y0), (v, y1), (u, y1)], closed=True, color=None, fill=colour(a + (k + 0.5) * s), layer=FILL)

    def bar(self, v, share, w=0.22, full=1.0, label="", fill="#0F6868"):
        """A bar at the mass v. Its height is the share, and full is the share that fills the box. The label stands over it."""
        _, y0, _, y1 = self.box
        if not 0 <= share <= full:
            raise ValueError(f"the share {share} does not fit under {full}")
        x, top = self(v), y0 + (y1 - y0) * share / full
        self.c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, top), (x - w / 2, top)], closed=True, color=fill, width=0.7, fill=tint(fill, 0.45))
        if label:
            self.c.label((x, top), label, pos="above", size="footnotesize", gap=1.5, tick=True)


__all__ = ["DARK", "Scale", "colour"]
