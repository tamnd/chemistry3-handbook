"""P10, Chapter 5, Section 5.3: the crooked ways of electrons, rays from braking, two orders of layers, a positron at its end, and a check."""

# names
from _p10_rys import ALPHA, BACK, BETA, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, MARK, PLASTIC, SAMPLE, WATER, W, arrow, atom, dot, figure, math, page, random, rect, says, slab, small, soft, tint, wave, words, zigzag
# end


def spread(pts):
    return max(p[0] for p in pts) - pts[0][0]


@figure("p10-05-beta-goes-zigzag", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Six thin crooked lines begin at the left edge of a block of water. All are equally long when stretched. They end at six different depths, all before a broken line that marks how deep a straight way of the same length would reach.")
def crooked(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 1.9, 13.0, 0.95, 6.0
    rect(c, x0, y0, x1, y1, colour=WATER, width=0.9, fill=tint(WATER, 0.9), layer=BACK)
    length = 10.2
    depths = []                                          # six ways that stay near their own line, so that the eye can follow them
    for k, seed in enumerate((134, 464, 812, 1308, 1559, 1663)):
        y = y1 - 0.8 - 0.69 * k
        pts = zigzag(x0, y, length, seed, steps=90, kick=0.17)
        assert abs(sum(math.dist(a, b) for a, b in zip(pts, pts[1:])) - length) < 1e-9
        assert all(y0 < q[1] < y1 for q in pts) and max(q[0] for q in pts) < x0 + length
        c.segment((0.95, y), (x0, y), color=BETA, width=1.2)
        small(c, 0.8, y)
        c.path(pts, color=BETA, width=1.2)
        dot(c, *pts[-1], BETA, 0.08)
        depths.append(pts[-1][0] - x0)
    assert len({round(d, 1) for d in depths}) == 6
    c.segment((x0 + length, y0), (x0 + length, y1), color="ink", width=1.1, dash="dashed")
    words(c, x1, y1 + 0.35, "a straight way would end here", pos="left", gap=0)
    words(c, x0, y1 + 0.35, "water", pos="right", gap=0, colour=WATER)
    c.path([(x0, 0.62), (x0 + length, 0.62)], arrow="->", width=0.9)
    words(c, x0 + length / 2, 0.28, "depth")
    says(c, x1, 0.28, "model")


@figure("p10-05-rays-from-braking", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A fast electron comes from the left with a long arrow, passes close to a nucleus with the charge plus 82 and is pulled round it. It goes on to the lower right with a short arrow. From the place where it turns a photon flies off to the upper right.")
def braking(c):
    page(c, FULL, 2.2)
    nx, ny = 6.2, 2.0
    c.circle((nx, ny), 0.52, fill=tint(SAMPLE, 0.35), color=SAMPLE, width=1.3, layer=MARK)
    c.text((nx, ny), "$+82$", color="ink", gap=0)
    way = [(1.0, 3.35), (4.4, 3.35), (5.7, 3.25), (6.7, 2.95), (7.4, 2.25), (8.0, 1.45), (8.55, 0.72)]
    c.path(soft(way), color=BETA, width=1.8)
    small(c, 0.85, 3.35, r=0.17)
    arrow(c, 1.2, 3.72, 3.6, 3.72, BETA, 1.8)
    words(c, 2.4, 4.1, "fast")
    small(c, 8.68, 0.55, r=0.17)
    arrow(c, 9.05, 0.95, 9.45, 0.42, BETA, 1.8)
    words(c, 9.7, 0.8, "slower", pos="right", gap=0)
    wave(c, 6.75, 3.0, 11.0, 4.75, GAMMA, 0.11, 0.36, 1.6)
    words(c, 11.2, 4.75, "a photon", pos="right", gap=0, colour=GAMMA)
    words(c, nx, 1.15, "a heavy nucleus")
    c.path([(6.62, 2.78), (6.42, 2.5)], arrow="->", width=0.9, color=SAMPLE)


def beta_in(c, x0, x1, y, pts):
    small(c, x0, y)
    c.segment((x0 + 0.14, y), (x1, y), color=BETA, width=1.3)
    c.path(pts, color=BETA, width=1.3)
    dot(c, *pts[-1], BETA, 0.06)


@figure("p10-05-which-layer-first", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two rows with beta rays from the left. Above, they stop close behind the surface of a lead plate, and five photons go on to the right. Below, they stop in a thick plate of plastic. One photon is made there, and it ends in a thin lead plate behind.")
def layers(c):
    page(c, FULL, 3.0)
    for top, y0 in ((True, 4.35), (False, 0.75)):
        y1 = y0 + 2.4
        if top:
            slab(c, 5.0, y0, 6.1, y1, LEAD, 0.6)
            words(c, 5.55, y0 - 0.32, "lead")
        else:
            slab(c, 5.0, y0, 7.6, y1, PLASTIC, 0.72)
            slab(c, 7.6, y0, 8.1, y1, LEAD, 0.6)
            words(c, 6.3, y0 - 0.32, "plastic")
            words(c, 7.95, y0 - 0.32, "lead")
        for k in range(6):
            y = y1 - 0.25 - 0.38 * k
            pts = zigzag(5.0, y, 0.55 if top else 2.1, ((1, 7, 11, 13, 14, 15) if top else (13, 15, 42, 93, 96, 98))[k], steps=24, kick=0.33 if top else 0.3)
            assert max(p[0] for p in pts) < (6.0 if top else 7.5)
            beta_in(c, 0.7, 5.0, y, pts)
            if top and k < 5:
                ex, ey = pts[14]
                wave(c, ex, ey, 9.4, ey + (0.55 - 0.27 * k) * 1.1, GAMMA, 0.06, 0.26, 1.3)
            if not top and k == 2:
                ex, ey = pts[10]
                wave(c, ex, ey, 7.86, ey + 0.12, GAMMA, 0.06, 0.26, 1.3, tip=False)
                dot(c, 7.86, ey + 0.12, GAMMA, 0.09)
        words(c, 9.8, y0 + 1.2, ["the shield", "has become a lamp"] if top else ["few photons,", "and most end here"], pos="right", gap=0)
        words(c, 0.6, y1 + 0.3, r"beta rays, 1.71 MeV at most", pos="right", gap=0, colour=BETA)


@figure("p10-05-matter-meets-antimatter", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left, a nucleus of fluorine-18 sends out a positron, whose way through water is crooked and ends at an electron. Two photons of 511 keV fly off from there in opposite directions, one to the upper left and one to the lower right.")
def meets(c):
    page(c, FULL, 2.4)
    rect(c, 0.1, 0.1, W - 0.1, 2.54 * 2.4 - 0.1, colour=WATER, width=0.8, fill=tint(WATER, 0.93), layer=BACK)
    words(c, 0.35, 0.45, "water", pos="right", gap=0, colour=WATER)
    c.circle((2.0, 2.3), 0.42, fill=tint(SAMPLE, 0.35), color=SAMPLE, width=1.3, layer=MARK)
    c.text((2.0, 2.3), r"${}^{18}\mathrm{F}$", color="ink", gap=0)
    end = (7.0, 3.0)
    raw = zigzag(2.45, 2.4, 6.0, 18, steps=60, kick=0.24)
    # turn and stretch the way so that it ends where the two meet
    a = complex(end[0] - 2.45, end[1] - 2.4) / complex(raw[-1][0] - 2.45, raw[-1][1] - 2.4)
    way = [(2.45 + (a * complex(p[0] - 2.45, p[1] - 2.4)).real, 2.4 + (a * complex(p[0] - 2.45, p[1] - 2.4)).imag) for p in raw]
    c.path(way, color=SAMPLE, width=1.5)
    small(c, end[0] - 0.14, end[1] - 0.02, "+", SAMPLE, 0.16)
    small(c, end[0] + 0.2, end[1] + 0.05, "-", BETA, 0.16)
    dx, dy = 4.4 * math.cos(math.radians(28)), 4.4 * math.sin(math.radians(28))
    x, y = end[0] + 0.03, end[1] + 0.02
    wave(c, x - 0.22, y + 0.24, x - dx, y + dy, GAMMA, 0.1, 0.36, 1.6)
    wave(c, x + 0.32, y - 0.2, x + dx, y - dy, GAMMA, 0.1, 0.36, 1.6)
    words(c, x - dx + 1.0, y + dy + 0.05, "511 keV", pos="right", gap=0, colour=GAMMA)
    words(c, x + dx - 0.6, y - dy + 0.62, "511 keV", pos="right", gap=0, colour=GAMMA)
    words(c, end[0] + 0.55, end[1] + 0.55, ["a positron meets an electron,", "and both are gone"], pos="right", gap=0)
    c.path([(2.45, 1.05), (7.0, 1.05)], arrow="<->", width=0.8)
    words(c, 4.7, 0.72, "0.6 mm in the mean")


@figure("p10-05-check-order-of-layers", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two shields, both with beta rays from the left. In shield 1 a thick plate of plastic comes first and a thin plate of lead second. In shield 2 the lead comes first and the plastic second.")
def check(c):
    page(c, FULL, 1.75)
    for k, x0 in enumerate((0.3, 7.1)):
        words(c, x0, 4.1, f"shield {k + 1}", pos="right", gap=0)
        for i in range(4):
            y = 3.35 - 0.6 * i
            small(c, x0 + 0.2, y)
            c.path([(x0 + 0.4, y), (x0 + 2.5, y)], color=BETA, width=1.4, arrow="->")
        x = x0 + 2.7
        for name, wide, colour, share in (("plastic", 2.0, PLASTIC, 0.72), ("lead", 0.45, LEAD, 0.6))[:: 1 if k == 0 else -1]:
            slab(c, x, 1.0, x + wide, 3.8, colour, share)
            words(c, x + wide / 2 + (0.1 if name == "lead" and k == 0 else -0.1 if name == "lead" else 0), 0.65, name)
            x += wide
