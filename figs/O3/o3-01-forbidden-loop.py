"""O3, Chapter 1: forbidden loop."""

from _o3_01 import GREY, IN, OUT, cross, math, np, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-forbidden-loop", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two valleys, R and P. An arrow from R to P goes over pass 1 at the top. An arrow from P back to R goes over pass 2 at "
            "the bottom. The two arrows make a ring, and a large cross lies over it.")
def forbidden_loop(c):
    page(c, FULL, 2.05)
    t = np.linspace(0.3, math.pi - 0.3, 50)
    c.path([(6.8 - 3.55 * math.cos(u), 2.75 + 1.5 * math.sin(u)) for u in t], color=IN, width=1.6, arrow="->")
    c.path([(6.8 + 3.55 * math.cos(u), 2.45 - 1.5 * math.sin(u)) for u in t], color=OUT, width=1.6, arrow="->")
    for x, w in ((3.25, "R"), (10.35, "P")):
        c.circle((x, 2.6), 0.42, fill=tint(GREY, 0.88), color=GREY, width=1.0)
        words(c, x, 2.6, w)
    words(c, 6.8, 4.75, "there, over pass 1", IN)
    words(c, 6.8, 0.45, "back, over pass 2", OUT)
    cross(c, 6.8, 2.6, r=0.75, width=2.6)
