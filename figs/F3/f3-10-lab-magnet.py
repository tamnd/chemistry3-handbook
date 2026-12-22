"""F3, Chapter 10, fig:odd-lab-magnet. Four coins on a scale and at a magnet: what one of the two sees, the other can miss."""

from _f3_10 import FAR, READ, tint

from chb.figlib import FULL, figure

KINDS = (("cent, 1975", "3.11", False), ("cent, 1995", "2.50", False), ("penny, 1985", "3.56", False), ("penny, 2005", "3.56", True))


@figure("f3-10-lab-magnet", size=(FULL, 2.7), kind="drawing",
        alt="Four coins. Above, each lies on a small scale: a cent of 1975 shows 3.11 grams and one of 1995 shows 2.50. A British penny of 1985 and "
            "one of 2005 both show 3.56. Below, a magnet is held over each. Only the penny of 2005 hangs on it, the others lie on the table.")
def magnet(c):
    for k, (name, mass, hangs) in enumerate(KINDS):
        x = 3.15 * k
        copper = tint(FAR, 0.35)
        c.text((x, 4.35), name, pos="center", gap=0)
        # the scale
        c.rounded_rect(x - 1.1, 2.4, x + 1.1, 3.15, 0.1, fill=tint("ink", 0.88), width=0.8)
        c.segment((x - 0.95, 3.27), (x + 0.95, 3.27), width=1.6)
        c.rounded_rect(x - 0.45, 3.35, x + 0.45, 3.52, 0.05, fill=copper, color=FAR, width=0.8)
        c.label((x, 2.78), mass, pos="center")
        # the magnet
        c.rounded_rect(x - 0.7, 1.1, x + 0.7, 1.65, 0.06, fill=tint(READ, 0.55), color=READ, width=0.8)
        c.text((x, 1.38), "magnet", pos="center", size="footnotesize", gap=0)
        y = 0.92 if hangs else 0.02
        c.rounded_rect(x - 0.45, y, x + 0.45, y + 0.17, 0.05, fill=copper, color=FAR, width=0.8)
        c.segment((x - 1.1, 0), (x + 1.1, 0), color="muted", width=0.8)
        c.text((x, -0.35), "hangs" if hangs else "stays", pos="center", color=FAR if hangs else "ink", gap=0)
