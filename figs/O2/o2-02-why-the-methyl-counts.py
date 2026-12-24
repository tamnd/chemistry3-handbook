"""O2, Chapter 2, fig:add-why-methyl. Two reasons for the effect of a methyl group: the push before the step and the crowd after it."""

from _o2_02 import CENTRE, FULL, GREY, STRUT, card, ce, figure, math, page, say, tint

H = 2.6
WARM = "#B45309"


def group(c, p, text, r, colour, k=0.82):
    c.circle(p, r, color=colour, width=1.0, fill=tint(colour, k))
    c.text(p, text)


@figure("o2-02-why-the-methyl-counts", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two fields. Left, before the step: the carbon atom of C=O with a small plus sign, and an arrow from the methyl group to it that means a little "
            "charge. The angle between the groups is about 120 degrees. Right, after the step: the carbon atom has four groups, the angles are about 109 "
            "degrees, and the circle of the methyl group touches its neighbours.")
def why(c):
    page(c, FULL, H)
    card(c, 0.05, 0.65, 6.6, 6.5)
    card(c, 6.85, 0.65, 13.4, 6.5)
    c.text((3.3, 0.3), STRUT + "before: the methyl group helps the start")
    c.text((10.1, 0.3), STRUT + "after: the methyl group is in the way")
    m = (3.0, 3.35)
    a, b = (3.0 - 1.75 * math.cos(math.radians(30)), 3.35 - 1.75 / 2), (3.0 + 1.75 * math.cos(math.radians(30)), 3.35 - 1.75 / 2)
    for dx in (-0.07, 0.07):
        c.segment((m[0] + dx, m[1]), (m[0] + dx, 5.1), width=1.0)
    c.segment(m, a, width=1.0)
    c.segment(m, b, width=1.0)
    group(c, (3.0, 5.25), "O", 0.36, "#BE123C")
    group(c, m, "C", 0.36, CENTRE)
    group(c, a, ce("CH3"), 0.62, WARM)
    group(c, b, "H", 0.3, GREY)
    c.text((3.62, 3.62), r"$\delta+$", color=CENTRE)
    c.text((3.62, 5.5), r"$\delta-$", color="#BE123C")
    c.arrow((1.75, 3.55), (2.55, 3.95), color=WARM, width=1.6)
    say(c, 0.3, 4.55, "a little", "charge", pos="right", colour=WARM)
    c.arc(m, 0.85, -150, -30, color="muted", width=0.7)
    c.text((3.0, 2.15), r"about $120^\circ$", color="mutedtext")
    m = (10.1, 3.55)
    ends = [("OH", (10.1, 5.25), 0.46, "#BE123C"), (ce("CH3"), (9.05, 2.75), 0.8, WARM), ("OH", (11.55, 3.95), 0.46, "#BE123C"), ("H", (10.75, 2.35), 0.3, GREY)]
    for _, p, _, _ in ends:
        c.segment(m, p, width=1.0)
    for t, p, r, k in ends:
        group(c, p, t, r, k)
    group(c, m, "C", 0.36, CENTRE)
    c.arc(m, 0.85, 17, 90, color="muted", width=0.7)
    c.text((11.45, 4.95), r"about $109^\circ$", color="mutedtext")
    for x0, y0, x1, y1 in ((8.5, 4.15, 9.6, 4.85),):
        c.arrow((x0, y0), (x1, y1), color=WARM, width=1.0, both=True)
    say(c, 7.05, 5.35, "less room", "than before", pos="right", colour=WARM)
