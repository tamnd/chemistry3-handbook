"""B2, Chapter 14, five organs one map."""

from _b2_14 import BRAIN_MAP, FAT, ICONS, LIVER, MUSCLE, NODES, ORGANS, RED, icon, mini, page, panel, words

from chb.figlib import FULL, figure

H = 3.6


@figure("b2-14-five-organs-one-map", size=(FULL, H), kind="map",
        alt="Five panels with the same small map of nine stations. In the red blood cell only glucose, pyruvate and lactate are dark. In the brain the way from glucose and ketone bodies to the fire. In muscle nearly all. In fat tissue the store of fat. In the liver all but the use of ketone bodies.")
def f(c):
    page(c, FULL, H)
    maps = (("red blood cell", "red cells", RED), ("brain", "brain", BRAIN_MAP), ("muscle", "muscle", MUSCLE), ("fat tissue", "fat tissue", FAT), ("liver", "liver", LIVER))
    for k, (head, name, on) in enumerate(maps):
        x, y = 0.1 + 4.46 * (k % 3), 4.75 - 4.55 * (k // 3)
        panel(c, x, y, x + 4.34, y + 4.3, ORGANS[name], k=0.95)
        words(c, x + 2.17, y + 3.95, head, ORGANS[name])
        mini(c, x + 0.6, y + 0.55, 3.14, 2.75, on, signs=True)
    for k, n in enumerate(NODES):
        icon(c, n, 9.55, 4.25 - 0.48 * k)
        words(c, 10.15, 4.25 - 0.48 * k, ICONS.get(n, NODES[n][2]), pos="right")
