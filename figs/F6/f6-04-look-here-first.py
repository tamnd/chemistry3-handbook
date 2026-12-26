"""F6, Chapter 4, fig:phg-look-first. The tin of Brun on a balance: the bar and seven weights of one ounce on one side, the calx on the other."""

from _f6_04 import FULL, GREY, INK, METAL, POWDER, W, WOOD, figure, heap, ingot, page, say, tint, weight


assert 2 * 16 + 6 + 7 == 2 * 16 + 13 == 45                    # Rey, page 36: 2 pounds 6 ounces before, 2 pounds 13 ounces after


@figure("f6-04-look-here-first", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A balance at rest. On the left pan lie a bar of tin and seven small weights. On the right pan lies a white heap. Under "
            "the left pan stands: 38 ounces of tin and 7 weights of one ounce. Under the right pan stands: 45 ounces of white calx.")
def look_here_first(c):
    page(c, FULL, 2.6)
    x = W / 2
    c.segment((0.6, 0.55), (W - 0.6, 0.55), color=WOOD, width=2.2)
    c.polygon([(x - 0.9, 0.58), (x + 0.9, 0.58), (x + 0.25, 0.82), (x - 0.25, 0.82)], color=METAL, fill=tint(METAL, 0.4), width=0.9)
    c.segment((x, 0.8), (x, 6.1), color=METAL, width=3.0)
    c.segment((x - 3.6, 5.95), (x + 3.6, 5.95), color=INK, width=2.2)
    c.circle((x, 5.95), 0.11, n=24, color=INK, fill="white", width=1.0)
    for s in (-1, 1):
        px = x + 3.6 * s
        c.path([(px - 2.35, 2.35), (px, 5.95), (px + 2.35, 2.35)], color=GREY, width=0.8)
        c.path([(px - 2.35, 2.35), (px - 1.7, 2.1), (px + 1.7, 2.1), (px + 2.35, 2.35)], color=METAL, width=1.8, closed=True)
    ingot(c, x - 3.75, 2.62, 1.9, 0.55)
    for k in range(7):
        weight(c, x - 3.6 + 0.56 * (k - 3), 2.35, 0.42)
    heap(c, x + 3.6, 2.36, 3.1, 1.25, POWDER, k=0.85)
    say(c, x - 3.6, 1.6, ["38 ounces of tin", "and 7 weights of one ounce"], size="normalsize", lead=0.5)
    say(c, x + 3.6, 1.6, "45 ounces of white calx", size="normalsize")
