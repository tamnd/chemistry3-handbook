"""S13, Chapter 3, fig:zed-z-on-the-wall. Three boxes of a table on the wall. Relative atomic masses from CIAAW (refs/ciaaw2026.yaml)."""

from _s13 import PROTON, page

from chb.figlib import FULL, figure

BOXES = ((17, "Cl", 35.45), (18, "Ar", 39.95), (19, "K", 39.10))


@figure("s13-03-z-on-the-wall", size=(FULL, 1.95), kind="periodic-table",
        alt=("Three boxes side by side. Chlorine has 17 and 35.45, argon 18 and 39.95, potassium 19 and 39.10. The upper numbers "
             "grow by 1 and by 1. The lower numbers change by plus 4.50 and by minus 0.85."))
def wall(c):
    page(c, FULL, 1.95)
    for k, (z, s, m) in enumerate(BOXES):
        x = 3.1 + 3.5 * k
        c.rounded_rect(x, 1.0, x + 2.2, 4.0, 0.08, color="ink", width=1.0, fill="white")
        c.label((x + 1.1, 3.55), str(z), pos="center", color=PROTON, tick=True)
        c.label((x + 1.1, 2.55), rf"\mathrm{{{s}}}", pos="center", size="Large")
        c.label((x + 1.1, 1.45), f"{m:.2f}", pos="center", tick=True)
        if k:
            step = m - BOXES[k - 1][2]
            for y, words, colour in ((3.55, "+1", PROTON), (1.45, f"{'+' if step > 0 else '−'}{abs(step):.2f}", "muted")):
                c.arrow((x - 1.2, y), (x - 0.1, y), color=colour, width=1.0)
                c.text((x - 0.65, y + 0.33), words, pos="center", size="footnotesize")
    c.text((2.8, 3.55), "even steps: Z", pos="left", gap=0, size="footnotesize")
    c.text((2.8, 1.45), "uneven steps", pos="left", gap=0, size="footnotesize")
