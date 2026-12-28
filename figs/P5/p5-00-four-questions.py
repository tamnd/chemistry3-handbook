"""P5, How to use this book, fig:p5-four-questions. The four questions about a line, and what each answer tells."""

from _p5_14 import FULL, RED, SHAKE, figure, page, say

H = 3.0
ROWS = (("Where does it stand?", "the distance of two states", "turn, shake, lift, knock out", "1, 3, 4"),
        ("How strong is it?", "how many wait, how hard they grip", "compare areas, not heights", "2, 5, 9"),
        ("How wide is it?", "life, motion, meetings, machine", "ask for the machine first", "10, 12"),
        ("What is missing beside it?", "a tooth, a needle, a twin", "you must know what you expect", "5, 7, 14"))


@figure("p5-00-four-questions", size=(FULL, H), aspect="auto", kind="map",
        alt="A row with one tall line in a comb, and four questions with letters at it: a at its place, b at its height, c at its width, d at an empty place beside it. Below, a table. a, where does it stand: the distance of two states, Chapters 1, 3 and 4. b, how strong is it: how many wait and how hard they grip, compare areas, Chapters 2, 5 and 9. "
            "c, how wide is it: life, motion, meetings and machine, Chapters 10 and 12. d, what is missing beside it: a tooth, a needle or a twin, Chapters 5, 7 and 14.")
def draw(c):
    page(c, FULL, H)
    floor = 5.0
    c.arrow((1.2, floor), (12.4, floor), width=0.8)
    pts = [(1.2 + 0.02 * k, floor + 0.03 + sum(h * 2.718281828 ** (-((1.2 + 0.02 * k - m) / 0.22) ** 2) for m, h in ((2.6, 0.7), (4.6, 1.3), (6.6, 1.9), (10.6, 1.2)))) for k in range(545)]
    c.path(pts, color=SHAKE, width=1.4)
    say(c, 6.6, 4.72, "a", pos="center", color=RED)
    c.arrow((7.75, floor + 0.05), (7.75, floor + 1.9), color=RED, width=0.9, both=True)
    say(c, 7.95, floor + 1.2, "b", color=RED)
    c.arrow((5.65, floor + 0.95), (6.4, floor + 0.95), color=RED, width=0.9)
    c.arrow((7.5, floor + 0.95), (6.8, floor + 0.95), color=RED, width=0.9)
    say(c, 5.35, floor + 0.95, "c", pos="center", color=RED)
    c.circle((8.75, floor + 0.32), 0.24, color=RED, width=0.9, dash="dashed")
    say(c, 8.75, floor + 0.32, "d", pos="center", color=RED)
    say(c, 12.4, 4.72, "more energy", pos="left", color="mutedtext", size="footnotesize")
    for u, w in ((0.7, "the question"), (5.0, "what the answer tells"), (11.6, "chapters")):
        say(c, u, 4.0, w, color="mutedtext", size="small")
    c.segment((0.1, 3.72), (13.3, 3.72), width=0.8)
    for k, (q, tells, care, where) in enumerate(ROWS):
        v = 3.27 - 0.88 * k
        say(c, 0.15, v, "abcd"[k], color=RED)
        say(c, 0.7, v, q, size="small")
        say(c, 5.0, v + 0.19, tells, size="small")
        say(c, 5.0, v - 0.2, care, size="footnotesize", color="mutedtext")
        say(c, 11.6, v, where, size="small")
        c.segment((0.1, v - 0.44), (13.3, v - 0.44), color="light", width=0.4)
