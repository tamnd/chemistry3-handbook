"""P5, Chapter 8, fig:fcp-lands. The upper valley of iodine, some of its levels, and the place where the arrow arrives."""

from _p5_08 import FULL, GREY, JUMP, Frame, W, axes, figure, num, np, page, say, says, tint
from _p5_iodine import END, FLOOR, GROUND, upper, valleys

H = 3.35
AT = 266.9
DEPTH = END + GROUND - FLOOR


@figure("p5-08-where-the-arrow-lands", size=(FULL, H), kind="graph",
        alt="The upper valley of iodine against the length of the bond, with its lowest point at 302 picometres. Levels 0, 5, 10 and so on to 50 are drawn as lines across the valley, and they come closer upwards. A vertical arrow comes from below at 267 picometres and ends at the inner wall, near level 30, about 3,300 per centimetre above the floor.")
def draw(c):
    page(c, FULL, H)
    r, _, u = valleys()
    f = Frame(c, (245, 420), (-900, 5000), (1.7, 1.15, 10.9, 7.75))
    axes(c, f, (260, 300, 340, 380, 420), (0, 1000, 2000, 3000, 4000), "length of the bond in pm", "energy above the floor in cm⁻¹", yn=num)
    keep = (u < 4950) & (r <= 420)
    c.path([f(a, b) for a, b in zip(r[keep], u[keep], strict=True)], width=1.7)
    low = int(np.argmin(u))
    for v in range(0, 51, 5):
        e = upper(v)
        a = float(np.interp(-e, -u[:low + 1], r[:low + 1]))
        b = float(np.interp(e, u[low:], r[low:]))
        strong = v == 30
        c.segment(f(a, e), f(min(b, 420), e), color=JUMP if strong else GREY, width=1.5 if strong else 0.8)
        if v <= 40:
            say(c, 11.2, float(f(0, e)[1]), f"$v' = {v}$", color=JUMP if strong else "ink")
            c.segment(f(min(b, 420), e), (11.1, float(f(0, e)[1])), color="light", width=0.6)
    c.segment(f(245, DEPTH), f(420, DEPTH), color=GREY, width=1.0, dash="dashed")
    say(c, 11.2, float(f(0, DEPTH)[1]) + 0.12, "the end", color=GREY)
    top = float(np.interp(AT, r, u))
    assert abs(top - 3308) < 5
    c.arrow(f(AT, -900), f(AT, top), color=JUMP, width=1.7)
    c.circle(f(AT, top), 0.08, color=JUMP, width=0.5, fill=JUMP)
    say(c, float(f(AT, 0)[0]) - 0.15, float(f(0, 500)[1]), "267 pm", pos="left", color=JUMP)
    c.circle(f(302.5, 0), 0.07, width=0.5, fill="ink")
    say(c, float(f(302.5, 0)[0]), float(f(0, -330)[1]), "302 pm", pos="center")
    says(c, W - 0.2, 0.3, "computed")
