"""P5, Chapter 12, fig:ftr-three-machines. A prism, a grating and a moving mirror."""

from _p5_10 import FULL, GREY, INK, W, bold, figure, frame, page, rect, say, says, tint

H = 3.3
RAINBOW = ("#B91C1C", "#B45309", "#0F766E", "#1D4ED8", "#6D28D9")
GLASS = "#5B8DB8"


def fan(c, x, y, x1, ys):
    for ink, v in zip(RAINBOW, ys, strict=True):
        c.segment((x, y), (x1, v), color=ink, width=1.4)


@figure("p5-12-prism-grating-mirror", size=(FULL, H), kind="drawing",
        alt="Three boxes. A prism bends each colour by its own angle, and a slit lets one through. A grating with fine lines does the same. In the machine with a mirror all colours go to the detector together. Below each box stand what it costs and what it is good for.")
def draw(c):
    page(c, FULL, H)
    w, top = 4.2, H * 2.54 - 0.15
    for k, name in enumerate(("prism", "grating", "moving mirror")):
        x = 0.25 + k * (w + 0.18)
        frame(c, x, 0.75, x + w, top)
        say(c, x + w / 2, top - 0.35, bold(name))
        y = 6.3 if k == 0 else 5.75
        if k == 0:
            c.arrow((x + 0.2, y), (x + 1.15, y), color=INK, width=1.6)
            c.polygon([(x + 0.95, y - 0.65), (x + 2.05, y - 0.65), (x + 1.5, y + 0.6)], color=GLASS, fill=tint(GLASS, 0.75), width=1.2)
            fan(c, x + 1.78, y - 0.05, x + 3.3, [y - 0.15 - 0.35 * i for i in range(5)])
        elif k == 1:
            c.arrow((x + 0.25, y + 0.95), (x + 1.35, y - 0.35), color=INK, width=1.6)
            for i in range(9):
                c.segment((x + 0.9 + 0.13 * i, y - 0.62), (x + 0.98 + 0.13 * i, y - 0.42), color=GREY, width=1.2)
            c.segment((x + 0.85, y - 0.64), (x + 2.1, y - 0.64), color=GREY, width=1.8)
            fan(c, x + 1.45, y - 0.36, x + 3.3, [y - 0.65 + 0.4 * i for i in range(5)])
        else:
            c.arrow((x + 0.2, y), (x + 1.35, y), color=INK, width=1.6)
            c.segment((x + 1.1, y - 0.4), (x + 1.85, y + 0.4), color=GLASS, width=3.0)
            c.segment((x + 1.5, y + 0.05), (x + 1.5, y + 0.95), color=INK, width=1.2)
            rect(c, x + 1.1, y + 0.97, x + 1.9, y + 1.09, GREY, "#9CA3AF", 0.8)
            c.segment((x + 1.55, y), (x + 3.0, y), color=INK, width=1.2)
            rect(c, x + 3.0, y - 0.4, x + 3.12, y + 0.4, GREY, "#9CA3AF", 0.8)
            c.arrow((x + 2.75, y + 0.6), (x + 3.4, y + 0.6), color=GREY, width=1.1, both=True)
            for i, ink in enumerate(RAINBOW):
                c.segment((x + 1.36 + 0.07 * i, y - 0.2), (x + 1.36 + 0.07 * i, y - 1.0), color=ink, width=1.1)
            rect(c, x + 1.2, y - 1.3, x + 1.8, y - 1.05, INK, "#E5E7EB", 1.0)
        if k < 2:
            mid = y - 0.85 if k == 0 else y + 0.15
            c.segment((x + 3.35, mid + 0.95), (x + 3.35, mid + 0.12), color=INK, width=2.4)
            c.segment((x + 3.35, mid - 0.12), (x + 3.35, mid - 0.95), color=INK, width=2.4)
            rect(c, x + 3.6, mid - 0.25, x + 3.85, mid + 0.25, INK, "#E5E7EB", 1.0)
        words = (["one colour at a time;", "the rest of the light is lost", "good glass or salt", "for each region"],
                 ["one colour at a time;", "the rest of the light is lost", "best where light brings", "its own noise: visible light"],
                 ["all colours all the time;", "no spectrum before the sum", "best where the detector", "is noisy: infrared"])[k]
        for i, line in enumerate(words):
            say(c, x + 0.15, 3.85 - 0.55 * i, line, pos="right", color=INK if i < 2 else GREY)
    says(c, W - 0.25, 0.35, "drawn, not to scale")
