"""T6, Chapter 9, section 2. A net of pores with bends and dead ends, and the shortest way through."""

# names
import math

from _t6 import A, MAIN, MARK, TUBE, page, says, tint, words
from _t6_09 import CLAY, links, net, passes

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-09-pore-in-space", size=(FULL, H), kind="drawing",
        alt="A block of pores seen from an angle: seven layers of nine knots, joined by short pores along three directions. Many of the joins are missing, because these pores are closed. The shortest way from the left face to the right face is orange. It makes bends and has nine steps, and a straight way has six.")
def way(c):
    page(c, FULL, H)
    knots, shut, road = net(40)
    t, u = math.radians(24), math.radians(20)

    def at(p):
        x, y, z = p[0] - 3, p[1] - 1, p[2] - 1
        x, z = x * math.cos(t) + z * math.sin(t), -x * math.sin(t) + z * math.cos(t)
        y, z = y * math.cos(u) - z * math.sin(u), y * math.sin(u) + z * math.cos(u)
        f = 12 / (12 - z)
        return 5.0 + 1.2 * f * x, 3.95 + 1.2 * f * y, z

    main = set(zip(road, road[1:])) | set(zip(road[1:], road))
    for a, b in sorted((e for e in links() if e not in shut), key=lambda e: at(e[0])[2] + at(e[1])[2]):
        p, q = at(a), at(b)
        far = 0.5 - (p[2] + q[2]) / 9
        hot = (a, b) in main
        c.segment(p[:2], q[:2], color=TUBE if hot else tint(CLAY, 0.1 + 0.6 * far), width=5.0 if hot else 3.0, layer=MARK if hot else MAIN)
    for a in knots:
        p = at(a)
        hot = a in road
        c.circle(p[:2], 0.12 if hot else 0.08, fill=TUBE if hot else tint(CLAY, 0.1 + 0.6 * (0.5 - p[2] / 4.5)), color="#ffffff", width=0.5, layer=MARK)
    words(c, 5.0, 0.95, "in at the left face, out at the right face", colour="mutedtext")
    words(c, 11.7, 5.9, ["40 of each 100", "pores are closed."])
    words(c, 11.7, 4.25, ["The shortest way", f"has {len(road) - 1} steps. A", "straight one has 6."])
    words(c, 11.7, 2.4, ["Of all that went", "through before,", f"{passes(40) * 100:.0f} \\% still does."])
    says(c, 13.35, 0.35, "model: the closed pores were chosen by chance")
