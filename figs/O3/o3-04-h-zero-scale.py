"""O3, Chapter 4, fig:sup-h-scale. The acidity function of pure liquids. The values are those of @wikipediahammettacidity2026."""

from _o3_04 import GREY, OUT, RICH, UNDER, WATER, page, ruler, tint, words

from chb.figlib import FULL, figure

H = 2.7
LIQUIDS = (("trifluoroacetic acid", -2.7, 4.95), ("phosphoric acid", -4.66, 4.35), ("nitric acid", -6.3, 3.75), ("methanesulfonic acid", -7.86, 3.15),
           ("sulfuric acid", -11.93, 2.55), ("triflic acid", -13.7, 1.95))


@figure("o3-04-h-zero-scale", size=(FULL, H), kind="graph",
        alt="A ruler of the acidity function from -30 to 4. Thin acids in water stand at 0 to 4, where it is the pH. Pure liquids: trifluoroacetic acid -2.7, phosphoric acid "
            "-4.7, nitric acid -6.3, methanesulfonic acid -7.9, sulfuric acid -11.9, triflic acid -13.7. The strongest end at about -28. Below -11.9 is the field of superacids.")
def scale(c):
    page(c, FULL, H)
    low = 1.35
    at = ruler(c, 0.5, 13.0, low, -30, 4, 2, name=r"$H_0$", numbers=False)
    for v in range(-28, 5, 4):
        words(c, at(v), low - 0.38, f"${v}$", "mutedtext")
    c.polygon([(at(-30), low), (at(-11.93), low), (at(-11.93), 5.7), (at(-30), 5.7)], fill=tint(RICH, 0.92), color=None, layer=UNDER)
    c.polygon([(at(0), low), (at(4), low), (at(4), 5.7), (at(0), 5.7)], fill=tint(WATER, 0.88), color=None, layer=UNDER)
    words(c, at(-21), 6.1, "superacids", RICH)
    words(c, at(4), 6.1, "thin acids in water: pH", WATER, "left")
    for name, v, y in LIQUIDS:
        c.segment((at(v), low), (at(v), y), color=tint(GREY, 0.3), width=0.8)
        c.circle((at(v), low), 0.08, fill=OUT, color=OUT, width=0.6)
        words(c, at(v) - 0.1, y, f"{name}, ${v:.1f}$", OUT, "left")
    c.segment((at(-28), low), (at(-28), 3.4), color=tint(GREY, 0.3), width=0.8)
    c.circle((at(-28), low), 0.08, fill="white", color=OUT, width=1.0)
    words(c, at(-28.4), 3.65, r"the strongest: about $-28$", OUT, "right")
