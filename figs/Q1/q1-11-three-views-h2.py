"""Q1, Chapter 11, fig:pic-three-views. A flame of hydrogen behind glass, two protons with a cloud, and a function with two terms."""

from _q1_11 import FULL, GREY, INK, PLUS, SQUARE, cloud, electron, figure, np, page, proton, text, tint

H = 2.6


@figure("q1-11-three-views-h2", size=(FULL, H), kind="drawing",
        alt="Three panels. What you can see: a pale blue flame on a metal tube inside of a closed burner, behind a thick window of glass. What is there: two protons in one cloud with two electrons. How we write it: a function of the electrons 1 and 2 with two terms, A of 1 times B of 2 plus B of 1 times A of 2, with small pictures of both terms.")
def views(c):
    page(c, FULL, H)
    w, top = 4.2, 5.75
    x = [0.12 + i * (w + 0.31) for i in range(3)]
    for a, words in zip(x, ("what you can see", "what is there", "how we write it"), strict=True):
        c.rounded_rect(a, 0.15, a + w, top, 0.15, color="light", width=0.8)
        text(c, a + w / 2, top + 0.4, words, size="small")
    a = x[0] + w / 2
    c.rounded_rect(a - 1.65, 1.25, a + 1.65, 5.4, 0.2, color=GREY, width=1.0, fill="#C9CED6")          # the closed box
    c.rounded_rect(a - 1.15, 1.85, a + 1.15, 5.0, 0.15, color=INK, width=1.2, fill="#EEF2F7")           # its window
    c.path([(a - 0.17, 1.86), (a + 0.17, 1.86), (a + 0.17, 2.75), (a - 0.17, 2.75)], closed=True, color=INK, width=0.8, fill="#9CA3AF")
    for s, k in ((1.0, 0.75), (0.6, 0.5)):
        t = np.linspace(0, 1, 30)
        r = 0.42 * s * np.sin(np.pi * t**0.62) * (1 - 0.25 * t)
        side = [(a + v, 2.75 + 1.75 * s * u) for u, v in zip(t, r)]
        c.path([*side, *[(2 * a - p, q) for p, q in reversed(side)]], closed=True, color="#93B4E8" if s == 1.0 else None, width=0.6, fill=tint("#7FA8E8", k))
    for d in (0, 0.22):
        c.segment((a + 0.55 + d, 4.75), (a + 0.95, 4.35 + d), color="white", width=1.4)
    for px in (-1.4, 1.4):
        for py in (1.5, 5.18):
            c.circle((a + px, py), 0.06, n=16, color=GREY, width=0.6, fill="white")
    text(c, a, 0.8, "a pale flame of hydrogen,", gap=0)
    text(c, a, 0.4, "closed in behind glass", gap=0)
    a = x[1] + w / 2
    cloud(c, (a, 3.45), 0.55)
    for s in (-1, 1):
        proton(c, a + s * 0.7 * 0.55, 3.45, 0.13)
    electron(c, a - 0.85, 4.0)
    electron(c, a + 0.65, 2.85)
    text(c, a, 0.8, "two protons, one cloud", gap=0)
    text(c, a, 0.4, "with two electrons", gap=0)
    a = x[2] + w / 2
    text(c, a, 5.15, r"$\psi(1,2)\;=$", size="small", gap=0)
    for y, words, left, right in ((4.35, r"$\mathrm{A}(1)\,\mathrm{B}(2)$", 1, 2), (2.35, r"$+\;\mathrm{B}(1)\,\mathrm{A}(2)$", 2, 1)):
        text(c, a, y, words, PLUS, size="normalsize", gap=0)
        for t, e, n in ((-1, left, "A"), (1, right, "B")):
            px = a + 0.75 * t
            c.circle((px, y - 0.8), 0.42, n=40, color=SQUARE, width=0.7, fill=tint(SQUARE, 0.85))
            electron(c, px, y - 0.8, e, 0.17)
            text(c, px + 0.5 * t, y - 0.8, n, gap=0, pos="right" if t > 0 else "left")
    text(c, a, 0.4, "two terms", gap=0)
