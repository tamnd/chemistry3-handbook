"""F2, Chapter 2, fig:lbl-flash-points-on-a-scale. Eight flash points (cards of ILO and WHO in PubChem, closed cup) and a room."""

from _f2_label import MARK, tint

from chb.figlib import FULL, figure

FLASH = {"diethyl ether": -45, "hexane": -22, "acetone": -18, "ethyl acetate": -4, "ethanol": 12, "acetic acid": 39, "salicylic acid": 157, "glycerol": 176}
HOT = "#B3471B"


@figure("f2-02-flash-points-on-a-scale", size=(FULL, 2.55), kind="graph",
        alt="A line of temperature from \u2212120 to 200 °C with eight flash points: " + ", ".join(f"{n} {t}" for n, t in FLASH.items()).replace("-", "\u2212")
            + ". A line marks the room at 20 °C. Five of the eight lie to the left of it.")
def scale(c):
    c.view(0, 13.4, 0, 6.45)

    def x(t):
        return 0.5 + (t + 120) / 320 * 12.0
    c.path([(x(-120), 0.9), (x(20), 0.9), (x(20), 6.0), (x(-120), 6.0)], closed=True, fill=tint(HOT, 0.88), color=None)
    c.segment((x(-120), 0.9), (x(200), 0.9), width=1.0)
    for t in range(-120, 201, 20):
        c.segment((x(t), 0.9), (x(t), 0.75), width=0.8)
        if t % 40 == 0 or t == 20:
            c.text((x(t), 0.42), f"\u2212{-t}" if t < 0 else str(t), size="small", gap=0)
    c.text((13.1, 0.42), "°C", size="small", gap=0)
    c.segment((x(20), 0.9), (x(20), 6.0), color=MARK, width=1.6)
    c.text((x(20) + 0.15, 5.75), "a room, 20 °C", pos="right", color=MARK, gap=0)
    heights = [1.65, 2.45, 3.25, 4.05, 4.85, 1.65, 2.45, 3.25]
    for (name, t), y in zip(FLASH.items(), heights):
        c.segment((x(t), 0.9), (x(t), y), color="muted", width=0.6)
        c.circle((x(t), y), 0.13, fill=HOT if t < 20 else "accent", color=None)
        words = f"{name}, \u2212{-t}" if t < 0 else f"{name}, {t}"
        left = t != 39
        c.text((x(t) + (-0.22 if left else 0.22), y), words, pos="left" if left else "right", size="small", gap=0)
