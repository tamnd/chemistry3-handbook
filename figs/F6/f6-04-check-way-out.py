"""F6, Chapter 4, fig:phg-check-way-out. Three facts at the left and four doors at the right, without the lines."""

from _f6_04 import FULL, SOURCE, W, WOOD, box, card, dot, figure, page, say, tint, weight


@figure("f6-04-check-way-out", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="At the left three cards. a: the white powder takes up more room than the tin. b: the closed glass weighs the same "
            "before and after the fire. c: one litre of air weighs 1.2 g. At the right four doors with numbers: 1 fire has weight, "
            "2 the calx is denser, 3 phlogiston lifts, 4 one goes out and one comes in. There is a dot at the edge of each card and "
            "each door, and no line.")
def check_way_out(c):
    page(c, FULL, 2.3)
    facts = (("a", ["The powder takes up", "more room than the tin."]), ("b", ["The closed glass weighs the", "same before and after the fire."]), ("c", ["One litre of air", "weighs 1.2 g."]))
    for k, (name, words) in enumerate(facts):
        y = 4.85 - 1.92 * k
        card(c, 0.1, y - 0.72, 5.9, y + 0.72, SOURCE, k=0.94)
        say(c, 0.5, y, rf"\textbf{{{name}}}", size="large", color=SOURCE)
        say(c, 1.0, y + 0.22, words, pos="right", lead=0.46)
        dot(c, 6.15, y, r=0.1)
    for k, words in enumerate(("Fire has weight.", "The calx is denser.", "Phlogiston lifts.", "One goes out, one comes in.")):
        y = 5.08 - 1.44 * k
        box(c, 8.45, y - 0.58, W - 0.1, y + 0.58, tint(WOOD, 0.8), WOOD, 1.2)
        c.circle((8.75, y - 0.05), 0.08, n=16, color=WOOD, fill="white", width=1.0)
        say(c, 9.0, y, rf"\textbf{{{k + 1}}}  {words}", pos="right")
        dot(c, 8.2, y, "computed", r=0.08)
