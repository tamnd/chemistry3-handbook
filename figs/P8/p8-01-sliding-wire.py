from _p8 import ATTRACT, GREY, METAL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, figure


@figure("p8-01-sliding-wire", size=(FULL, 2.9), kind="apparatus",
        alt="A frame of wire, open at the bottom, with a soap film in it. A straight wire closes the film below and can slide on the "
            "two sides. A small weight hangs from it. A blue arrow up says pull of the film, an arrow down says weight.")
def sliding_wire(c):
    page(c, FULL, 2.9)
    x0, x1, top, low, wire = 3.6, 8.2, 6.8, 1.3, 3.2
    c.path([(x0, wire), (x1, wire), (x1, top), (x0, top)], closed=True, color=None, fill=tint(WATER, 0.82), layer=BACK)
    for k in range(3):
        c.segment((x0 + 0.5 + 0.55 * k, 5.75), (x0 + 0.9 + 0.55 * k, 6.4), color="white", width=1.8, layer=BACK)
    c.path([(x0, low), (x0, top), (x1, top), (x1, low)], color=METAL, width=2.4)
    c.segment((x0 - 0.35, wire), (x1 + 0.35, wire), color="ink", width=2.4)
    for x in (x0, x1):
        c.circle((x, wire), 0.13, color="ink", width=1.0, fill="white")
    m = (x0 + x1) / 2
    c.segment((m, wire), (m, 2.1), color=GREY, width=0.8)
    c.path([(m - 0.4, 1.3), (m + 0.4, 1.3), (m + 0.3, 2.1), (m - 0.3, 2.1)], closed=True, width=0.9, fill=tint(METAL, 0.45))
    c.arrow((m + 1.2, wire), (m + 1.2, wire + 1.05), color=ATTRACT, width=1.8)
    c.text((m + 1.2, wire + 1.0), STRUT + "pull", pos="above", color=ATTRACT, gap=0)
    c.arrow((m, 1.3), (m, 0.25), color="ink", width=1.8)
    c.text((m + 0.1, 0.55), STRUT + "weight $mg$", pos="right", gap=3)
    c.arrow((x0 + 0.05, 5.1), (x1 - 0.05, 5.1), color="ink", width=0.6, both=True)
    for y, y2, words in ((6.0, 5.9, "soap film"), (4.4, 4.4, "frame"), (3.2, 3.2, "wire that can slide")):
        x = x1 - 0.6 if words == "soap film" else x1 + (0.05 if words == "frame" else 0.38)
        c.segment((x, y2), (9.4, y), color="muted", width=0.5)
        c.text((9.4, y), STRUT + words, pos="right", gap=2)
    c.text((m, 5.1), "$L$", pos="above", gap=1)


