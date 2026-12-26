"""O2, Chapter 8, fig:mic-medicine. One molecule that fits one pocket, and one that catches every SH group."""

from _o2_08 import FAR, FULL, NEAR, figure, go, math, np, page, panel, say

H = 2.6
SKIN = "#E9E3D5"


@figure("o2-08-medicine-that-holds-on", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two fields. Left: a large protein with one deep pocket. A molecule with the same outline lies in the pocket, and its end is bound with a thick line to a sulfur atom at the bottom of the pocket. Right: one small molecule in the middle and four proteins round it, each with an SH group, and arrows from the small molecule to all of them.")
def medicine(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.75, 6.65, 6.5)
    panel(c, 6.8, 0.75, 13.41, 6.5)
    say(c, 3.35, 0.35, "fits one place, holds on there")
    say(c, 10.1, 0.35, "fits nowhere, catches all of them")
    t = np.linspace(math.radians(120), math.radians(420), 80)
    rim = [(3.35 + (2.55 + 0.12 * math.sin(5 * a)) * math.cos(a), 3.45 + (2.35 + 0.12 * math.cos(4 * a)) * math.sin(a)) for a in t]
    key = [(-0.75, 1.2), (-0.75, 0.3), (-1.15, -0.05), (-1.15, -0.75), (-0.35, -0.75), (-0.35, -1.25), (0.35, -1.25), (0.35, -0.35), (0.85, -0.35), (0.85, 1.2)]
    pocket = [(3.35 + 1.3 * a, 4.05 + 1.1 * b) for a, b in key]
    rim[0], rim[-1] = (pocket[0][0] - 0.25, 5.75), (pocket[-1][0] + 0.25, 5.75)
    c.path(rim + pocket[::-1], closed=True, fill=SKIN, color="ink", width=1.1)
    c.path([(3.35 + 1.12 * a, 4.1 + 0.88 * b) for a, b in key], closed=True, fill="#C9D9F6", color=FAR, width=1.1)
    say(c, 3.35, 4.55, "molecule", FAR)
    c.segment((3.35, 3.05), (3.35, 2.1), color="ink", width=3.0)
    c.circle((3.35, 2.1), 0.25, fill="#E3C440", color="ink", width=0.9)
    say(c, 3.35, 2.1, "S")
    say(c, 3.35, 1.45, "one cysteine", "mutedtext")
    x, y = 10.1, 3.65
    for dx, dy, r in ((-2.2, 1.7, 0.85), (2.15, 1.75, 0.8), (-2.15, -1.75, 0.8), (2.2, -1.65, 0.9)):
        ring = [(x + dx + r * (1 + 0.08 * math.sin(3 * a + dx)) * math.cos(a), y + dy + r * (1 + 0.08 * math.cos(4 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)[:-1]]
        c.path(ring, closed=True, fill=SKIN, color="ink", width=1.0)
        u = np.array([-dx, -dy]) / math.hypot(dx, dy)
        p = np.array([x + dx, y + dy]) + (r + 0.02) * u
        c.circle(tuple(p), 0.27, fill="#E3C440", color="ink", width=0.8)
        say(c, p[0], p[1], "SH")
        go(c, tuple(np.array([x, y]) + 0.55 * u * -1), tuple(p - 0.38 * u * -1 * -1 + 0.76 * u), NEAR, 1.5)
    c.circle((x, y), 0.42, fill="#F3D3BB", color=NEAR, width=1.1)
