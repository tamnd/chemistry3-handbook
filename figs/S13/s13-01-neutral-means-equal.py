"""S13, Chapter 1, fig:ray-neutral. Ten plus and ten minus, and the same thing after one minus has gone."""

from _s13_01 import ELECTRON, WIDE, electron, figure, page, proton, tint


@figure("s13-01-neutral-means-equal", size=(WIDE, 1.75), kind="particles",
        alt="Two boxes. The left one has ten plus and ten minus in pairs, and under it stands 10 minus 10 equals 0. The right one "
            "has ten plus and nine minus. An arrow shows the tenth minus outside the box, and one plus has no partner. Under it "
            "stands 10 minus 9 equals plus 1.")
def neutral(c):
    page(c, WIDE, 1.75)
    for x0, gone in ((0.3, False), (5.5, True)):
        c.rounded_rect(x0, 1.0, x0 + 3.9, 4.15, 0.2, color="muted", width=0.9, fill=tint("ink", 0.95))
        for i in range(10):
            x, y = x0 + 0.45 + 0.75 * (i % 5), 3.65 - 1.5 * (i // 5)
            proton(c, x, y, 0.22)
            if gone and i == 9:
                c.circle((x, y - 0.6), 0.22, color=ELECTRON, width=0.7, dash="dashed")
                c.arrow((x + 0.3, y - 0.6), (x + 1.1, y - 0.6), color=ELECTRON, width=1.0)
                electron(c, x + 1.42, y - 0.6, 0.22)
            else:
                electron(c, x, y - 0.6, 0.22)
        c.label((x0 + 1.95, 0.5), "10 - 9 = +1" if gone else "10 - 10 = 0", pos="center")
