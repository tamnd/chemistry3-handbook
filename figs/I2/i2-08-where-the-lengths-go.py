"""I2, Chapter 8, fig:mlo-lengths. The length of C to O and C to N, free and in complexes, on one scale."""

from _i2_08 import KINDS, page
from chb.figlib import FULL, figure

ROWS = (("CO, free", (112.8,), (), "none"), (r"CO in $\mathrm{Cr(CO)_6}$", (114.0, 114.3), (), "acceptor"), (r"$\mathrm{CN^-}$ in $\mathrm{[Fe(CN)_6]^{3-}}$", (114.7, 115.2), (), "acceptor"),
        (r"$\mathrm{CN^-}$ in $\mathrm{[Fe(CN)_6]^{4-}}$", (115.6, 116.2), (110.0,), "acceptor"))


@figure("i2-08-where-the-lengths-go", size=(FULL, 2.25), aspect="auto", kind="graph",
        alt="A scale of lengths from 109 to 117 pm with four rows. Free carbon monoxide 112.8. Carbon monoxide in chromium hexacarbonyl 114.0 to 114.3. Cyanide in the iron(III) complex 114.7 to 115.2. Cyanide in the iron(II) "
            "complex 115.6 to 116.2, and one odd value of 110.0 as an open ring.")
def where_the_lengths_go(c):
    page(c, FULL, 2.25)
    x = lambda v: 4.9 + (v - 109) * 1.0
    for v in range(109, 118):
        c.segment((x(v), 0.95), (x(v), 5.4), color="light", width=0.8)
        c.text((x(v), 0.62), rf"\strut {v}", gap=0, color="muted")
    c.text((x(113), 0.2), r"\strut length C to O or C to N, pm", gap=0, color="muted")
    for k, (name, ends, odd, kind) in enumerate(ROWS):
        y, hue = 4.9 - 1.08 * k, KINDS[kind]
        c.text((4.5, y), r"\strut " + name, pos="left", gap=0)
        c.segment((x(ends[0]), y), (x(ends[-1]), y), color=hue, width=4.0)
        for v in ends:
            c.circle((x(v), y), 0.13, fill=hue, color=hue)
        for v in odd:
            c.circle((x(v), y), 0.13, fill="white", color=hue, width=1.2)
            c.text((x(v) + 0.25, y), "one odd value", pos="right", gap=0, color="muted")
