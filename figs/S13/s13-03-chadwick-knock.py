"""S13, Chapter 3, fig:zed-chadwick-knock. The experiment of 1932 in a simple form."""

from _s13 import PROTON, neutron, page, proton

from chb.figlib import FULL, figure, tint


@figure("s13-03-chadwick-knock", size=(FULL, 2.3), kind="apparatus",
        alt=("From left to right: alpha particles, drawn as full arrows, hit a plate of beryllium. Dashed grey arrows without a "
             "trace leave it, go through a block of lead and reach a thin layer with hydrogen. There a neutron hits a hydrogen "
             "nucleus, and the nucleus flies on and leaves a trace of dots in a counter."))
def knock(c):
    page(c, FULL, 2.3)
    y = 3.1
    for dy in (-0.45, 0, 0.45):
        c.arrow((0.35, y + dy), (2.05, y + dy), color="#B45309", width=1.3)
    c.text((1.15, y + 1.25), "alpha", pos="center", size="footnotesize")
    c.text((1.15, y + 0.85), "particles", pos="center", size="footnotesize")

    def slab(x, w, colour, name, h=1.5):
        c.path([(x, y - h), (x + w, y - h), (x + w, y + h), (x, y + h)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.6))
        c.text((x + w / 2, y - h - 0.35), name, pos="center", size="footnotesize")

    slab(2.2, 0.4, "#0D9488", "beryllium")
    for dy in (-0.7, 0.0, 0.7):
        c.arrow((2.75, y + 0.5 * dy), (7.45, y + dy), color="muted", width=1.0, dash="dashed")
    slab(4.5, 0.9, "#4B5563", "lead", 1.2)
    slab(8.0, 0.4, "#CA8A04", "hydrogen in wax")
    neutron(c, 7.62, y, 0.17)
    proton(c, 8.2, y, 0.17)
    c.rounded_rect(9.7, y - 1.0, 13.1, y + 1.0, 0.15, color="ink", width=0.9)
    c.text((11.4, y - 1.35), "a counter for charge", pos="center", size="footnotesize")
    c.arrow((8.45, y), (12.6, y), color=PROTON, width=1.4)
    for k in range(9):
        c.circle((9.95 + 0.3 * k, y + (0.22 if k % 2 else -0.22)), 0.055, color=PROTON, fill=PROTON, width=0.3)
    c.text((6.3, 0.45), "no trace: what is concluded", pos="center", size="footnotesize", color="mutedtext")
    c.text((11.4, 0.45), "a trace: what is seen", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.5, y + 1.5), "neutrons", pos="center", size="footnotesize")
    c.text((9.1, y + 1.5), "a proton flies on", pos="right", size="footnotesize", gap=0)
