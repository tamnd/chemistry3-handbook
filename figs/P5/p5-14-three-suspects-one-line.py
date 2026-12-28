"""P5, Chapter 14, fig:unk-three-suspects. One line near 2150, three gases that can make it, and what else each of them must show."""

from _p5_14 import CO_B0, CO_B1, FULL, GREY, RED, WRONG, coarse, GRID, figure, hook, cross, page, say, says, straight

H = 3.2


@figure("p5-14-three-suspects-one-line", size=(FULL, H), kind="graph",
        alt="Four rows over one axis from 1400 to 2400. The first has a single line at 2150. Carbon monoxide would show a comb of lines around it. Nitrous oxide would show a hill at 2224 many times as strong. Water would show many strong lines from 1400 to 1900. Only the row of carbon monoxide has a hook.")
def draw(c):
    page(c, FULL, H)

    def x(v):
        return 3.4 + 8.9 * (v - 1400) / 1000
    c.segment((x(2150), 1.25), (x(2150), 7.75), color=RED, width=0.7, dash="dotted")
    say(c, 0.1, 6.95, "what we see", size="small")
    c.segment((x(1400), 6.6), (x(2400), 6.6), width=0.7)
    c.segment((x(2150), 6.6), (x(2150), 7.5), color=RED, width=1.8)
    say(c, x(2150) - 0.15, 7.3, "one line near 2150", pos="left", color=RED)
    for y, name, more in ((4.95, "carbon monoxide", "teeth beside it, as strong"), (3.2, "nitrous oxide", "a band at 2224, far stronger"), (1.45, "water", "hundreds of stronger lines")):
        say(c, 0.1, y + 0.75, name)
        c.segment((x(1400), y), (x(2400), y), width=0.7)
        say(c, x(1400) + (0.1 if name != "water" else 5.3), y + 0.95, more, color="mutedtext", size="small") if name != "water" else say(c, x(2175), y + 0.8, "hundreds of", color="mutedtext") or say(c, x(2175), y + 0.42, "stronger lines", color="mutedtext")
    for p, s in straight(2143.27, CO_B0, CO_B1, top=30):
        if s > 0.03:
            c.segment((x(p), 4.95), (x(p), 4.95 + 0.8 * s), width=0.6)
    for p, s in straight(2223.76, 0.419, 0.4155, top=70):
        if s > 0.01:
            c.segment((x(p), 3.2), (x(p), 3.2 + 1.25 * s), color=GREY, width=0.35)
    wet = [(v, h) for v, h in zip(GRID, coarse("H2O")) if 1400 <= v <= 2160]
    for k, (v, h) in enumerate(wet):
        for d, up in ((1.5, 0.95), (4.5, 0.35), (7.5, 0.7)):
            c.segment((x(v + d), 1.45), (x(v + d), 1.45 + max(0.03, 1.25 * h * (up if (k + int(d)) % 3 else 0.5))), color=GREY, width=0.4)
    hook(c, 12.9, 5.4)
    cross(c, 12.9, 3.6)
    cross(c, 12.9, 1.85)
    c.arrow((x(1400), 1.0), (x(2400) + 0.3, 1.0), width=0.8)
    for t in range(1400, 2401, 200):
        c.tick((x(t), 1.0), (0, 1))
        say(c, x(t), 0.75, f"{t}", pos="center", size="footnotesize")
    say(c, 0.1, 0.2, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.2, "drawn: the heights in one row belong together")
