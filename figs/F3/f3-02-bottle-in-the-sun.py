"""F3, Chapter 2, fig:usi-bottle-in-the-sun. The same 1000 mg at 20 and at 40 degrees: a litre holds less when it is warm."""

from _f3_02 import GOOD, POINT, tint

from chb.figlib import WIDE, figure

SWELL = 1.006                                       # from 20 to 40 degrees, water, as the text gives it (nistfluid2026)
IN_LITRE = 1000 / SWELL
assert f"{IN_LITRE:.0f}" == "994"
LARGER = 20                                         # the swelling is drawn this many times too large


@figure("f3-02-bottle-in-the-sun", size=(WIDE, 2.55), aspect="auto", kind="drawing",
        alt="Two tall open vessels with the same solution. At 20 degrees the liquid stands at the mark for one litre, and "
            "all 1000 milligrams are below the mark. At 40 degrees the liquid has swollen above the mark, to 1.006 "
            "litres. Now 994 milligrams are below the mark and 6 above it. The mass fraction is the same in both.")
def bottle_in_the_sun(c):
    c.view(0, 306, 4, 187.6)
    w, y0, h = 62, 40, 96
    top = h * (1 + LARGER * (SWELL - 1))
    for x, t, level in ((44, "20 °C", h), (172, "40 °C", top)):
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + min(level, h)), (x, y0 + min(level, h))], fill=tint(GOOD, 0.75), color="none", width=0)
        if level > h:
            c.polygon([(x, y0 + h), (x + w, y0 + h), (x + w, y0 + level), (x, y0 + level)], fill=tint(POINT, 0.55), color="none", width=0)
        c.path([(x, y0 + h + 26), (x, y0), (x + w, y0), (x + w, y0 + h + 26)], width=1.1)
        c.segment((x, y0 + level), (x + w, y0 + level), color=GOOD, width=0.9)
        c.text((x + w / 2, y0 + h + 38), t, gap=0)
        c.text((x + w / 2, y0 + h / 2 + 7), "1000 mg" if level == h else f"{IN_LITRE:.0f} mg", gap=0)
        c.text((x + w / 2, y0 + h / 2 - 5), "in this litre", gap=0)
        c.text((x + w / 2, y0 - 12), "mass fraction", gap=0)
        c.text((x + w / 2, y0 - 24), "the same", gap=0)
    c.segment((36, y0 + h), (242, y0 + h), color=POINT, width=0.8, dash="dashed")
    c.text((33, y0 + h), "1 L", pos="left", gap=0, color=POINT)
    c.text((240, y0 + top + 7), "1.006 L", pos="right", gap=0)
    c.text((240, y0 + h - 7), "6 mg are above", pos="right", gap=0, color=POINT)
    c.text((240, y0 + h - 18), "the mark", pos="right", gap=0, color=POINT)
