"""P5, Chapter 3, fig:rgd-longer-bond. Three combs of stiff sticks: carbon monoxide, a longer bond, and lighter atoms. The still picture of the moving figure."""

from _p5_03 import FULL, GREY, Frame, base, comb, figure, math, page, say, says

H = 3.0
ROWS = ((113.0, 6.86, "like carbon monoxide"), (160.0, 6.86, "a longer bond"), (113.0, 3.0, "lighter atoms"))


@figure("p5-03-longer-bond-closer-comb", size=(FULL, H), kind="graph",
        alt="Three combs with lines up to 50 waves in a centimetre. The first, for a bond of 113 picometres and a reduced mass of 6.86, has a tooth every 3.8. With a bond of 160 picometres the teeth stand closer, every 1.9. "
            "With the old bond and a reduced mass of 3.0 they stand wider, every 8.8.")
def draw(c):
    page(c, FULL, H)
    for k, (r, m, words) in enumerate(ROWS):
        y = 5.35 - 2.15 * k
        gap = 2 * 168576 / (m * r * r)
        half = r / 140
        c.segment((1.75 - half, y + 0.95), (1.75 + half, y + 0.95), color=GREY, width=3)
        for s in (-1, 1):
            c.circle((1.75 + s * half, y + 0.95), 0.24, fill="light", color="ink", width=0.8)
        say(c, 0.15, y + 0.2, words, color="ink")
        say(c, 0.15, y - 0.2, f"$R = {r:.0f}$ pm, $m_\\mathrm{{r}} = {m:g}$ u", color="mutedtext", size="footnotesize")
        f = Frame(c, (0, 50), (0, 1), (4.6, y, 12.7, y + 1.05))
        base(c, f, "place, cm⁻¹" if k == 2 else "", (0, 10, 20, 30, 40, 50), numbers=k == 2)
        comb(c, f, [(gap * (j + 1), 1) for j in range(math.floor(50 / gap))], width=1.6)
        say(c, 12.9, y + 1.32, f"a tooth every {gap:.1f} cm⁻¹", pos="left", color="mutedtext", size="footnotesize")
    says(c, 4.0, 0.25, "calculated from R", pos="left")
