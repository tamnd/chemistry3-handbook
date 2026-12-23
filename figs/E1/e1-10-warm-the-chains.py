"""E1, Chapter 10, fig:glu-warm-the-chains. Where the tangle gets soft and where the crystals melt, for six plastics."""

from _e1_10 import CHAIN, OTHER, page, tint, words

from chb.figlib import BACK, FULL, figure

ROWS = (("PET", 1, 75, 253), ("HDPE", 2, -110, 128), ("PVC, rigid", 3, 80, None), ("PP", 5, -20, 163), ("PS", 6, 100, None), ("PLA", 7, 62, 160))
LO, HI = -120, 270


@figure("e1-10-warm-the-chains", size=(FULL, 2.85), kind="graph",
        alt="Six rows over a scale from minus 100 to 250 degrees Celsius, with an open mark where the tangle gets soft and a full mark where the crystals melt. PET 75 and 253, HDPE minus 110 and 128, "
            "rigid PVC 80, PP minus 20 and 163, PS 100, PLA 62 and 160. Rigid PVC and PS have no full mark. A line stands at 20, the room, and a dashed one at 80, hot tea.")
def warm(c):
    page(c, FULL, 2.85)
    x0, x1 = 2.5, 13.2

    def at(t):
        return x0 + (x1 - x0) * (t - LO) / (HI - LO)
    y0 = 1.55
    c.segment((x0, y0), (x1, y0), color="ink", width=1.0)
    for t in range(-100, 251, 50):
        c.segment((at(t), y0), (at(t), y0 - 0.1), color="ink", width=0.9)
        c.label((at(t), y0 - 0.38), f"{t}", pos="center", tick=False)
    for t, name, dash, s in ((20, "the room", "solid", -1), (80, "hot tea", "dashed", 1)):
        c.segment((at(t), y0), (at(t), 6.35), color="muted", width=1.0, dash=dash, layer=BACK)
        words(c, at(t) + 0.1 * s, 6.62, name, pos="right" if s > 0 else "left", gap=0)
    for k, (name, code, soft, melt) in enumerate(ROWS):
        y = 6.0 - 0.76 * k
        words(c, 0.1, y, f"{name} ({code})", pos="right", gap=0)
        if melt:
            c.segment((at(soft), y), (at(melt), y), color=tint(CHAIN, 0.4), width=3.0)
            c.circle((at(melt), y), 0.15, color=OTHER, width=1.2, fill=OTHER)
            words(c, at(melt) + 0.25, y, str(melt), pos="right", gap=0)
        c.circle((at(soft), y), 0.15, color=CHAIN, width=1.6, fill="white")
        name = str(soft) if soft >= 0 else f"minus {-soft}"
        if soft < -100:
            words(c, at(soft), y + 0.36, name)
        elif melt:
            words(c, at(soft) - 0.25, y, name, pos="left", gap=0)
        else:
            words(c, at(soft) + 0.25, y, name, pos="right", gap=0)
    c.circle((3.2, 0.42), 0.15, color=CHAIN, width=1.6, fill="white")
    words(c, 3.45, 0.42, "the tangle gets soft", pos="right", gap=0)
    c.circle((8.0, 0.42), 0.15, color=OTHER, width=1.2, fill=OTHER)
    words(c, 8.25, 0.42, "the crystals melt", pos="right", gap=0)
    words(c, 12.6, 0.42, "°C")
