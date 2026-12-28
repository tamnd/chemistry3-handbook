"""P10, Chapter 7, section 4. A lake in limestone, and a living snail that looks old."""

from _p10_07 import CARBON, GREY, INK, mother, page, rect, shell, soft, words

from chb.figlib import BACK, FULL, MARK, figure

H = 3.2
COLOURS = "real"


@figure("p10-07-old-carbon-in-a-lake", size=(FULL, H), kind="drawing",
        alt="A lake lies in layers of limestone. Carbon with carbon-14 comes from the air as full green discs. From the stone come grey discs without carbon-14, more slowly. A water plant and a living snail hold both kinds. A label says that the laboratory would read about 1,000 BP for the snail.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0, 5.6, 13.46, 8.13, colour=None, width=0, fill="#EAF3FB", layer=BACK)
    rect(c, 0, 0.1, 13.46, 5.9, colour=None, width=0, fill="#D8D3C6", layer=BACK)
    for y in (0.95, 1.8, 2.65, 3.5, 4.35, 5.2):
        c.segment((0, y), (13.46, y), color="#A9A293", width=0.8, layer=BACK)
    basin = soft([(1.6, 5.9), (2.2, 3.6), (3.6, 1.7), (6.6, 1.35), (9.0, 1.7), (10.2, 3.6), (10.8, 5.9)])
    c.path([*basin, (10.8, 5.6), (1.6, 5.6)], closed=True, color=None, width=0, fill="#D8D3C6", layer=1)
    c.path([p for p in basin if p[1] <= 5.6], closed=True, color="#5C7F99", width=1.2, fill="#BCDDF0", layer=1)
    for x, y in ((4.4, 6.9), (6.0, 7.2), (7.6, 6.8)):
        mother(c, x, y, 0.14, CARBON)
        c.arrow((x, y - 0.25), (x, y - 1.6), color=CARBON, width=1.5)
    words(c, 9.9, 7.2, ["air: carbon", "with carbon-14"], colour=CARBON)
    for a, b in (((1.3, 2.9), (2.85, 3.2)), ((10.7, 3.2), (9.3, 3.7)), ((6.3, 0.75), (6.0, 1.95))):
        c.circle(a, 0.14, fill="#B8B8B8", color=INK, width=1.0, layer=MARK)
        c.arrow((a[0] + 0.22 * (1 if b[0] > a[0] else -1), a[1] + 0.05), b, color=GREY, width=1.5)
    words(c, 11.9, 2.2, ["limestone:", "carbon without", "carbon-14"])
    for k in range(4):
        x = 7.55 + 0.32 * k
        c.path(soft([(x, 1.7), (x - 0.15, 2.5), (x + 0.12, 3.3), (x - 0.05, 4.1 - 0.2 * (k % 2))]), color="#2B7A3D", width=2.4)
    for x, y, old in ((7.6, 2.4, 0), (7.95, 3.1, 1), (8.3, 2.6, 0), (7.6, 3.4, 0)):
        c.circle((x, y), 0.12, fill="#B8B8B8" if old else CARBON, color=INK if old else CARBON, width=1.0, layer=MARK)
    shell(c, 4.6, 2.35, 1.0)
    for x, y, old in ((4.55, 2.45, 0), (4.9, 2.25, 1), (4.3, 2.65, 0)):
        c.circle((x, y), 0.1, fill="#B8B8B8" if old else CARBON, color=INK if old else CARBON, width=1.0, layer=4)
    c.rounded_rect(2.9, 3.75, 5.9, 4.95, 0.12, color=INK, width=1.0, fill="#FFFFFF", layer=3)
    c.segment((4.5, 3.75), (4.5, 3.25), color=INK, width=0.8)
    c.text((4.4, 4.55), r"\strut the snail lives", color="ink", gap=0)
    c.text((4.4, 4.13), r"\strut reads 1,000 BP", color="ink", gap=0)
