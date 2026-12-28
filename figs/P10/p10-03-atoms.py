"""P10, Chapter 3: places with atoms, dice and the watch. Which atoms are gone was chosen by chance with a fixed seed."""

from _p10_clk import BAD, FULL, GREY, INK, MOTHER, PALE, W, atom, card, cross, die, field, figure, lines, math, np, page, rect, some_gone, tint, way, words


def spiral(c, x, y, r0, r1, turns, color, width):
    t = np.linspace(0, 1, 160)
    a, r = 2 * math.pi * turns * t, r0 + (r1 - r0) * t
    c.path([(x + q * math.cos(p), y + q * math.sin(p)) for p, q in zip(a, r, strict=True)], color=color, width=width)


@figure("p10-03-opening-jar-of-atoms", size=(FULL, 2.8), aspect="auto", kind="mechanism",
        alt="Left a glass jar with ten rows of ten discs. All are full, only the last place in the sixth row is an empty ring. Right a pocket watch with two hands, a crown to wind it and a spiral spring inside.")
def opening(c):
    """P10, Chapter 3, fig:clk-opening."""
    page(c, FULL, 2.8)
    c.path([(1.0, 6.55), (1.0, 6.1), (0.55, 5.7), (0.55, 0.95), (0.85, 0.65), (5.75, 0.65), (6.05, 0.95), (6.05, 5.7), (5.6, 6.1), (5.6, 6.55)], color="#7A93A8", width=2.4)
    rect(c, 0.85, 6.55, 5.75, 6.85, color="#7A93A8", fill=tint("#7A93A8", 0.6))
    field(c, 1.05, 5.45, 10, 0.5, ["gone" if k == 59 else "mother" for k in range(100)], 0.17)
    x, y = 5.55, 2.95                                                         # the empty place, at the end of row 6
    c.segment((x + 0.2, y - 0.05), (6.75, 2.35), color=INK, width=0.9)
    lines(c, 6.85, 2.25, ("one place", "is empty"))
    u, v = 10.6, 3.55
    c.circle((u, v), 2.15, color=INK, fill="white", width=2.6)
    c.circle((u, v), 1.95, color=GREY, width=0.7)
    rect(c, u - 0.2, v + 2.15, u + 0.2, v + 2.5, fill=PALE)
    c.rounded_rect(u - 0.4, v + 2.5, u + 0.4, v + 2.95, 0.1, color=INK, fill=PALE, width=1.2)
    for k in range(12):
        a = math.pi / 6 * k
        c.segment((u + 1.7 * math.cos(a), v + 1.7 * math.sin(a)), (u + 1.9 * math.cos(a), v + 1.9 * math.sin(a)), color=INK, width=1.6)
    spiral(c, u, v - 0.72, 0.08, 0.62, 3.5, "#B45309", 1.4)
    c.arrow((u, v), (u - 0.62, v + 0.72), color=INK, width=2.6)
    c.arrow((u, v), (u + 0.75, v + 1.35), color=INK, width=1.8)
    c.circle((u, v), 0.09, color=INK, fill=INK)
    words(c, u, 0.75, "a spring that somebody winds")
    words(c, 3.3, 0.2, "nothing to wind")


@figure("p10-03-three-views-fading", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Three cards. Left, clicks as strokes on three lines for three equal times: 16, 8 and 4 strokes. In the middle, three groups of 32 places with 32, 16 and 8 full discs. Right, the law N equals N zero times e to the minus lambda t above a falling curve.")
def three_views(c):
    """P10, Chapter 3, fig:clk-three-views."""
    page(c, FULL, 2.7)
    for k, head in enumerate(("what a counter tells", "what the atoms do", "what the law says")):
        x = 0.1 + 4.5 * k
        card(c, x, 0.3, x + 4.25, 6.6, color=PALE)
        words(c, x + 2.12, 6.15, "\\textbf{" + head + "}")
    rng = np.random.default_rng(3)
    for k, n in enumerate((16, 8, 4)):
        y = 4.75 - 1.6 * k
        c.segment((0.4, y - 0.25), (4.05, y - 0.25), color=GREY, width=0.8)
        for t in np.sort(rng.uniform(0.5, 3.95, n)):
            c.segment((t, y - 0.25), (t, y + 0.3), color="#0F6868", width=1.3)
        words(c, 0.4, y - 0.6, f"{n} clicks", pos="right", color=GREY)
        field(c, 4.95, y + 0.5, 8, 0.32, some_gone(32, 32 - 2 * n, 20 + k), 0.12)
        words(c, 7.5, y + 0.02, f"{2 * n} atoms", pos="right", color=GREY)
    c.label((11.2, 5.0), r"N = N_0\,\mathrm{e}^{-\lambda t}", pos="center", size="large")
    c.segment((9.6, 1.0), (13.0, 1.0), color=INK, width=0.9)
    c.segment((9.6, 1.0), (9.6, 4.3), color=INK, width=0.9)
    t = np.linspace(0, 3.2, 100)
    c.path([(9.6 + u, 1.0 + 3.0 * 0.5 ** (u / 1.05)) for u in t], color=MOTHER, width=2.0)
    for k in range(3):
        c.segment((9.6 + 1.05 * k, 1.0), (9.6 + 1.05 * k, 1.0 + 3.0 * 0.5**k), color=GREY, width=0.8, dash="dashed")
    words(c, 12.9, 0.62, "time", pos="left")


@figure("p10-03-which-one-goes-next", size=(FULL, 2.55), aspect="auto", kind="mechanism",
        alt="Two squares with ten rows of ten places. In the left one all places are full. In the right one nine are empty, and they lie scattered with no order.")
def which_one(c):
    """P10, Chapter 3, fig:clk-which-one."""
    page(c, FULL, 2.55)
    for x, states, head in ((1.05, ["mother"] * 100, "at the start: 100"), (7.95, some_gone(100, 9, 7), "a little later: 91")):
        card(c, x - 0.35, 0.65, x + 4.85, 5.85, color=PALE)
        field(c, x, 5.5, 10, 0.5, states, 0.17)
        words(c, x + 2.25, 6.15, head)
    way(c, (6.1, 3.25), (7.4, 3.25), color=GREY)
    words(c, 13.2, 0.25, "simulated", pos="left", color="mutedtext")


@figure("p10-03-chance-in-one-throw", size=(FULL, 2.3), aspect="auto", kind="mechanism",
        alt="Two equal rows of six dice, for the first throw and for the eleventh throw. In each row the die with one pip is red, with the word decays. The five dice from two to six are dark, with the words lives on.")
def one_throw(c):
    """P10, Chapter 3, fig:clk-one-throw."""
    page(c, FULL, 2.3)
    for y, a, b in ((4.35, "the first", "throw"), (1.35, "after ten throws", "without a 1")):
        lines(c, 0.1, y + 0.23, (a, b))
        for n in range(1, 7):
            x = 4.1 + 1.6 * (n - 1) + (0.35 if n > 1 else 0)
            die(c, x, y, n, 1.05, color=BAD if n == 1 else INK, fill=tint(BAD, 0.9) if n == 1 else "white")
        words(c, 4.1, y - 0.95, "decays", color=BAD)
        c.segment((5.55, y - 0.72), (12.9, y - 0.72), color=GREY, width=0.9)
        words(c, 9.2, y - 1.0, "lives on")


@figure("p10-03-no-atom-is-old", size=(FULL, 2.35), aspect="auto", kind="mechanism",
        alt="Two cards. In the left one a new group of 64 atoms becomes a group with 32 full and 32 empty places after one half-life. In the right one a group of 64 atoms that has waited ten half-lives does the same.")
def no_age(c):
    """P10, Chapter 3, fig:clk-no-age."""
    page(c, FULL, 2.35)
    for x0, head, seeds in ((0.1, "a new group", 5), (6.9, "it has waited ten half-lives", 9)):
        card(c, x0, 0.25, x0 + 6.45, 5.75, color=PALE)
        words(c, x0 + 3.22, 5.3, "\\textbf{" + head + "}")
        field(c, x0 + 0.38, 4.6, 8, 0.33, ["mother"] * 64, 0.125)
        field(c, x0 + 3.78, 4.6, 8, 0.33, some_gone(64, 32, seeds), 0.125)
        way(c, (x0 + 2.85, 3.45), (x0 + 3.6, 3.45), color=GREY)
        words(c, x0 + 1.53, 1.75, "64 atoms")
        words(c, x0 + 4.93, 1.75, "32 atoms")
        words(c, x0 + 1.53, 1.2, "now", color=GREY)
        words(c, x0 + 4.93, 1.2, "one half-life", color=GREY)
        words(c, x0 + 4.93, 0.76, "later", color=GREY)


@figure("p10-03-check-the-next-minute", size=(FULL, 1.95), aspect="auto", kind="mechanism",
        alt="Two cards, each with 32 full discs in four rows of eight. Under the left one: made a moment ago. Under the right one: made ten hours ago, 1024 at that time. Between them: half-life 2 hours.")
def next_minute(c):
    """P10, Chapter 3, fig:clk-next-minute."""
    page(c, FULL, 1.95)
    for x0, a, b in ((0.1, "made a moment ago", "32 atoms then, 32 now"), (7.55, "made ten hours ago", "1024 atoms then, 32 now")):
        card(c, x0, 0.2, x0 + 5.8, 4.75, color=PALE)
        field(c, x0 + 1.15, 4.25, 8, 0.5, ["mother"] * 32, 0.18)
        words(c, x0 + 2.9, 1.7, a)
        words(c, x0 + 2.9, 1.1, b)
    lines(c, W / 2, 3.3, ("the same", "nuclide"), pos="center")


@figure("p10-03-error-queue-of-atoms", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="Left, five discs stand in a queue before a door with the tickets 1 to 5, and a red cross lies over the picture. Right, nine discs each have a die beside them. One die shows one pip in red, and its place is empty.")
def queue(c):
    """P10, Chapter 3, fig:clk-error-queue."""
    page(c, FULL, 2.6)
    card(c, 0.1, 0.3, 6.5, 6.3, color=PALE)
    card(c, 6.95, 0.3, 13.35, 6.3, color=PALE)
    words(c, 3.3, 5.85, "\\textbf{atoms in a queue}")
    words(c, 10.15, 5.85, "\\textbf{a throw for each atom}")
    rect(c, 0.45, 1.7, 1.35, 4.0, fill=tint(GREY, 0.85))
    c.circle((1.17, 2.8), 0.06, color=INK, fill=INK)
    words(c, 0.9, 4.4, "exit")
    for k in range(5):
        x = 2.0 + 0.92 * k
        atom(c, x, 2.35, 0.3)
        c.rounded_rect(x - 0.27, 3.0, x + 0.27, 3.6, 0.05, color=INK, fill="#FEF9E7", width=0.9)
        words(c, x, 3.3, str(k + 1))
    way(c, (2.6, 1.4), (1.5, 1.4), color=GREY)
    words(c, 4.2, 1.4, "whose turn is it?")
    cross(c, 3.6, 2.9, 1.25)
    pips = (4, 6, 2, 3, 1, 5, 2, 6, 4)
    for k, n in enumerate(pips):
        x, y = 7.65 + 1.95 * (k % 3), 4.75 - 1.45 * (k // 3)
        atom(c, x, y, 0.27, "gone" if n == 1 else "mother")
        die(c, x + 0.78, y, n, 0.68, color=BAD if n == 1 else INK, fill=tint(BAD, 0.9) if n == 1 else "white")
    words(c, 10.15, 0.75, "one goes, and no one knew it before")
