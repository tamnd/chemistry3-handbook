"""I3, Chapter 8, the labs and the summary: fig:mig-tray, fig:mig-throws, fig:mig-summary."""

from _i3 import CARBON, EMPTY, HYDROGEN, METAL, SHORE, SOFT, bold, page, panel, say
from _i3_01 import table
from _i3_08 import MARK, ROUND, throws

from chb.figlib import FULL, figure, tint


@figure("i3-08-tray-of-beads", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Left a sheet of paper with a large square, a place in the middle and a place at each corner with the numbers one to four. A slip with an M in a ring lies at "
            "corner one. Right a die and the list of what each number means.")
def tray(c):
    page(c, FULL, 3.3)
    panel(c, 0.15, 0.2, 8.0, 8.2, fill="white", hue=METAL)
    say(c, 4.07, 7.85, bold("the sheet"))
    o, r = (4.07, 3.95), 2.75
    at = [(o[0] + r * x, o[1] + r * y) for x, y in ROUND]
    c.polygon(at, color=SHORE, width=1.2)
    for p in at:
        c.segment(o, p, color=SHORE, width=1.0, dash="dashed")
    for k, p in enumerate(at):
        c.circle(p, 0.62, fill="white", color=METAL, width=1.4)
        n = ((0.95, 0.0), (0.0, 0.9), (0.95, 0.0), (0.0, 0.9))[k]
        say(c, p[0] + n[0], p[1] + n[1], bold(str(k + 1)), size="large")
        if k == 0:
            c.rounded_rect(p[0] - 0.36, p[1] - 0.3, p[0] + 0.36, p[1] + 0.3, 0.05, color=MARK, width=1.6, fill=tint(MARK, 0.75))
            c.circle(p, 0.22, color=MARK, width=1.2)
        else:
            c.rounded_rect(p[0] - 0.36, p[1] - 0.3, p[0] + 0.36, p[1] + 0.3, 0.05, color=CARBON, width=1.0, fill="white")
        say(c, *p, "C" if k else bold("C"), size="footnotesize")
    c.circle(o, 0.8, fill="white", color=METAL, width=1.4)
    c.rounded_rect(o[0] - 0.36, o[1] + 0.02, o[0] + 0.36, o[1] + 0.6, 0.05, color=HYDROGEN, width=1.2, fill=tint(HYDROGEN, 0.7))
    say(c, o[0], o[1] + 0.31, "Me", size="footnotesize")
    c.rounded_rect(o[0] - 0.36, o[1] - 0.6, o[0] + 0.36, o[1] - 0.02, 0.05, color=CARBON, width=1.0, fill="white")
    say(c, o[0], o[1] - 0.31, "C", size="footnotesize")
    x = 8.7
    c.rounded_rect(x, 6.6, x + 1.2, 7.8, 0.18, color="ink", width=1.4, fill=SOFT)
    for dx, dy in ((0.3, 0.3), (0.9, 0.9), (0.6, 0.6)):
        c.circle((x + dx, 6.6 + dy), 0.1, fill="ink", color="ink")
    say(c, x + 1.5, 7.2, "a die, or slips 1 to 4", pos="right")
    for k, (head, words) in enumerate(((bold("1, 2, 3, 4"), "this corner loses its C"), (bold("5 or 6"), "throw again"), ("Me, and C with a ring", "methyl group, marked CO"),
                                       ("C", "a CO with no mark"))):
        y = 5.75 - 1.4 * k
        say(c, x, y, head, pos="right")
        say(c, x, y - 0.5, words, pos="right", color="mutedtext", size="footnotesize")


@figure("i3-08-hundred-throws", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Six groups of three bars. If the methyl group walks, the shares after 20, 100 and 1000 throws come nearer and nearer to 25, 50 and 25 percent. If carbon monoxide "
            "moves, trans never comes.")
def hundred(c):
    page(c, FULL, 2.75)
    low, h, got = 1.15, 0.055, throws()
    for v in (25, 50, 75):
        c.segment((1.1, low + h * v), (13.3, low + h * v), color="light", width=0.7)
        say(c, 1.0, low + h * v, rf"{v}\,\%", pos="left", size="footnotesize")
    c.segment((1.1, low), (13.3, low), width=1.0)
    for g, (story, words, ideal) in enumerate((("walk", "the methyl group walks", (25, 50, 25)), ("push", "the carbon monoxide moves", (25, 75, 0)))):
        x = 1.3 + 6.15 * g
        say(c, x + 2.85, 6.55, bold(words))
        for i, n in enumerate((20, 100, 1000)):
            a = x + 2.0 * i
            for k, v in enumerate(got[story, n]):
                hue, light = ((SHORE, 0.6), (MARK, 0.78), (MARK, 0.45))[k]
                p, share = a - 0.05 + 0.61 * k, 100 * v / n
                if share:
                    c.rounded_rect(p, low, p + 0.53, low + h * share, 0.01, color=hue, width=0.9, fill=tint(hue, light))
                c.segment((p - 0.03, low + h * ideal[k]), (p + 0.56, low + h * ideal[k]), color="ink", width=1.6)
                say(c, p + 0.25, low - 0.25, ("no", "cis", "trans")[k], size="scriptsize")
            say(c, a + 0.83, low - 0.7, f"{n} throws", size="footnotesize")
    say(c, 13.3, 6.0, "black line: the share that the story foretells", pos="left", size="footnotesize", color="mutedtext")


@figure("i3-08-summary-four-steps", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A table of four steps with small drawings: oxidative addition, reductive elimination, migratory insertion and beta elimination, with the change of the count, of the "
            "oxidation number and of the number of neighbours.")
def summary(c):
    page(c, FULL, 2.9)
    rows = [("the step", "drawn", "count", "oxidation number", "neighbours"), ("oxidative addition", "", "+2", "+2", "+2"), ("reductive elimination", "", "$-2$", "$-2$", "$-2$"),
            (bold("migratory insertion"), "", r"$\boldsymbol{-2}$", bold("0"), r"$\boldsymbol{-1}$"), (bold("beta elimination"), "", bold("+2"), bold("0"), bold("+1"))]
    top, h = 7.2, 1.36
    table(c, 0.1, top, [3.35, 3.75, 1.2, 2.9, 2.1], rows, h, size="footnotesize", tone={3: tint(HYDROGEN, 0.9), 4: tint(EMPTY, 0.9)})

    def dot(p, word, r=0.21, hue=METAL):
        c.circle(p, r, fill=tint(hue, 0.7), color=hue, width=1.0)
        say(c, *p, word, size="scriptsize")

    for k in range(4):
        y = top - (k + 1.5) * h
        for side, x in enumerate((3.95, 6.05)):
            joined = (side == 1) == (k == 0) if k < 2 else None
            m = (x, y - 0.32)
            if k < 2:
                a, b = ((x - 0.42, y + 0.32), (x + 0.42, y + 0.32)) if joined else ((x - 0.28, y + 0.38), (x + 0.28, y + 0.38))
                for p, q in ((m, a), (m, b)) if joined else ((a, b),):
                    c.segment(p, q, color=CARBON, width=1.4)
                dot(a, "A", 0.17, HYDROGEN)
                dot(b, "B", 0.17, HYDROGEN)
            elif (side == 0) == (k == 2):
                a, b = (x, y + 0.38), (x + 0.75, y - 0.32)
                for q in (a, b):
                    c.segment(m, q, color=CARBON, width=1.4)
                dot(a, "R" if k == 2 else "H", 0.17, HYDROGEN)
                dot(b, "X", 0.17, CARBON)
            else:
                a, b = (x + 0.75, y + 0.38), (x + 0.75, y - 0.32)
                c.segment(m, b, color=CARBON, width=1.4)
                c.segment(b, a, color=CARBON, width=1.4)
                dot(a, "R" if k == 2 else "H", 0.17, HYDROGEN)
                dot(b, "X", 0.17, CARBON)
                c.circle((x, y + 0.36), 0.18, color=EMPTY, width=1.2, dash="dashed")
            dot(m, "M")
        c.arrow((4.98, y), (5.43, y), width=1.3)
