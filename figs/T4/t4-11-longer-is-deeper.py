"""T4, Chapter 11, fig:btx-longer-is-deeper. Tartrazine, sunset yellow and Allura red on the scale of light."""

from _t4_11 import FULL, arrow, f, figure, page, tint, words

H = 3.0
DYES = ((425, "tartrazine", "yellow", "#F2C200"), (480, "sunset yellow", "orange", "#F07C1A"), (504, "Allura red", "red", "#C8202F"))
RAINBOW = ((380, "#5B2A86"), (425, "#5A3FD0"), (450, "#2F55E0"), (480, "#1E90D8"), (500, "#1FA88A"), (530, "#35A835"), (570, "#C8D42C"), (590, "#F2C200"), (620, "#F07C1A"), (660, "#D8232A"), (700, "#8E1218"))


def light(nm):
    for (a, p), (b, q) in zip(RAINBOW, RAINBOW[1:], strict=False):
        if a <= nm <= b:
            t = (nm - a) / (b - a)
            return "#" + "".join(f"{round(int(p[i:i + 2], 16) * (1 - t) + int(q[i:i + 2], 16) * t):02X}" for i in (1, 3, 5))
    return "#000000"


@figure("t4-11-longer-is-deeper", size=(FULL, H), kind="spectrum", aspect="auto",
        alt="A band of the colours of light from 380 to 700 nanometres. Three arrows stand over it: tartrazine at 425 in the violet, sunset yellow at 480 in the blue, Allura red at 504 near green. Over each arrow a glass in the colour that we see: yellow, orange, red.")
def draw(c):
    page(c, FULL, H)
    x = lambda nm: 0.7 + (nm - 380) * 12.2 / 320                              # noqa: E731
    for k in range(320):
        nm = 380 + k
        c.polygon([(x(nm), 1.3), (x(nm + 1.15) if k < 319 else x(700), 1.3), (x(nm + 1.15) if k < 319 else x(700), 1.95), (x(nm), 1.95)], fill=light(nm), color=None)
    for nm in (400, 450, 500, 550, 600, 650, 700):
        c.segment((x(nm), 1.12), (x(nm), 1.3), width=0.8)
        words(c, x(nm), 0.8, str(nm))
    words(c, x(540), 0.3, "wavelength in nm", colour="mutedtext")
    for (nm, name, seen, ink), place in zip(DYES, (1.6, 5.1, 8.6), strict=True):
        w, y = 0.5, 4.35
        c.polygon([(place - w, y), (place + w, y), (place + w, y + 1.15), (place - w, y + 1.15)], fill=tint(ink, 0.12), color=None)
        c.path([(place - w, y + 1.6), (place - w, y), (place + w, y), (place + w, y + 1.6)], width=1.2)
        words(c, place + 0.75, y + 1.25, name, pos="right", gap=0)
        words(c, place + 0.75, y + 0.75, f"takes {nm} nm", pos="right", colour="mutedtext", gap=0)
        words(c, place + 0.75, y + 0.25, f"looks {seen}", pos="right", colour="mutedtext", gap=0)
        arrow(c, [(place, y - 0.12), (place, 3.35), (x(nm), 2.75), (x(nm), 2.05)], colour="ink")
    words(c, 12.4, 6.6, " ")
