"""F6, Chapter 11, fig:irb-error. The idea of one evening, and the four years with their steps."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, arrow, bold, box, figure, page, person, rect, say, tint

STEPS = (("strong rays", "1898"), ("a new line", "1898"), ("140 to 173.8", "it climbs"), ("225", "July 1902"))


@figure("f6-11-error-discovery-is-a-moment", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Left, crossed out in orange: two persons in a dark shed look at a small glow, with the words one evening. Right: a stair with four steps: strong rays, 1898; a new line, 1898; the numbers from 140 to 173.8, it climbs; and 225 in July 1902.")
def moment(c):
    page(c, FULL, 2.35)
    say(c, 2.2, 5.6, bold("the idea"), size="small")
    say(c, 8.9, 5.6, bold("the dates"), size="small")
    rect(c, 0.1, 0.9, 4.3, 5.2, INK, "#1F2937", 0.8)
    person(c, 1.0, 1.0, "#9CA3AF", 1.25)
    person(c, 3.4, 1.0, "#9CA3AF", 1.25)
    for r, k in ((0.62, 0.25), (0.42, 0.5), (0.2, 0.85)):
        c.circle((2.2, 3.5), r, n=40, color=None, fill=("#36506B", "#6FA8C9", "#E6F6FF")[(0.62, 0.42, 0.2).index(r)])
    c.segment((0.1, 0.9), (4.3, 5.2), color=SLIP, width=2.2)
    say(c, 2.2, 0.45, "one evening", color=SLIP)
    for k, (words, when) in enumerate(STEPS):
        x, y = 4.9 + 2.13 * k, 0.9 + 0.78 * k
        rect(c, x, 0.9, x + 2.13, y + 0.62, SOURCE, "white" if k < 3 else "#DCE6FB", 0.9)
        say(c, x + 1.06, y + 0.31, when, color=INK)
        say(c, x + 1.06, y + 0.9, bold(words), color=SOURCE)
    say(c, 9.1, 0.45, "almost four years", color=SOURCE)
