"""I2, Chapter 7, fig:hmp-magnetite. Two ways to place the ions of Fe3O4, and the count that tells them apart."""

from _i2_07 import GREY, HUE, hook, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("i2-07-magnetite-puts-iron-two-in-six", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two ways to fill one small and two large holes with one iron(II) and two iron(III). Normal: iron(II) in the hole with four, both iron(III) in the holes with six, 0.27 gaps in all. Inverse: iron(III) in the hole with four, iron(II) and "
            "the other iron(III) in the holes with six, 0.40 gaps in all, with a hook.")
def magnetite(c):
    page(c, FULL, 3.0)
    for k, (title, four, six, total, good) in enumerate((("normal", "II", ("III", "III"), "0.27", False), ("inverse", "III", ("II", "III"), "0.40", True))):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.55, 7.45)
        say(c, x0 + 3.3, 7.05, title, bold=True)
        for x, y, r, kind in ((x0 + 3.3, 5.35, 0.75, four), (x0 + 1.9, 3.3, 0.85, six[0]), (x0 + 4.7, 3.3, 0.85, six[1])):
            hue = HUE["Fe"] if kind == "II" else HUE["Mn"]
            if y > 5:
                c.polygon([(x, y + 1.15), (x - 1.35, y - 0.85), (x + 1.35, y - 0.85)], fill="#F1F5F9", color=GREY, width=1.1)
            else:
                c.polygon([(x, y + 1.1), (x + 1.2, y), (x, y - 1.1), (x - 1.2, y)], fill="#F1F5F9", color=GREY, width=1.1)
            c.circle((x, y - (0.2 if y > 5 else 0)), 0.46, fill=tint(hue, 0.7), color=hue, width=1.4)
            say(c, x, y - (0.2 if y > 5 else 0), f"Fe {kind}", small=True)
        say(c, x0 + 1.5, 5.4, "four oxygen", small=True, hue="muted")
        say(c, x0 + 3.3, 1.75, "six oxygen", small=True, hue="muted")
        c.label((x0 + 3.0, 0.85), total + r"\,\Delta_\mathrm{o}\ \mathrm{below\ even\ seats}", pos="center", gap=0)
        if good:
            hook(c, x0 + 5.9, 0.9, 0.2)
