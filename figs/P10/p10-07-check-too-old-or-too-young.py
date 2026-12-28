"""P10, Chapter 7, section 4. Four stories about samples, for a check."""

from _p10_07 import INK, LINE, blob, bone, card, grain, page, rect, shell, soft, words

from chb.figlib import FULL, MARK, figure

H = 3.3
COLOURS = "real"


@figure("p10-07-check-too-old-or-too-young", size=(FULL, H), kind="drawing",
        alt="Four cards. A: a wooden figure that was mended with a glue made from oil. B: a bone with fine rootlets growing into it. C: a clean burnt grain of barley from a hearth. D: a shell from a lake in limestone.")
def draw(c):
    page(c, FULL, H)
    for k, (x, y, name, what) in enumerate(((0.1, 4.25, "A", ["a wooden figure,", "mended with glue", "made from oil"]), (6.85, 4.25, "B", ["a bone with", "fine rootlets", "in it"]), (0.1, 0.1, "C", ["a clean burnt", "grain of barley", "from the hearth"]), (6.85, 0.1, "D", ["a shell from", "a lake in", "limestone"]))):
        card(c, x, y, x + 6.5, y + 3.95)
        words(c, x + 0.4, y + 3.5, rf"\textbf{{{name}}}")
        words(c, x + 4.95, y + 1.95, what)
    x, y = 1.75, 6.2
    c.circle((x, y + 1.15), 0.36, fill="#C89B66", color="#5B3A1E", width=1.2)
    c.path(soft([(x - 0.35, y + 0.75), (x + 0.35, y + 0.75), (x + 0.62, y - 0.2), (x + 0.5, y - 1.5), (x - 0.5, y - 1.5), (x - 0.62, y - 0.2)], closed=True), closed=True, color="#5B3A1E", width=1.2, fill="#C89B66")
    c.path([(x - 0.57, y - 0.32), (x - 0.2, y - 0.18), (x + 0.15, y - 0.38), (x + 0.6, y - 0.22)], color=INK, width=3.2)
    c.segment((x + 0.72, y - 0.22), (x + 1.3, y + 0.15), color=INK, width=0.8)
    words(c, x + 1.6, y + 0.35, "glue")
    bone(c, 8.75, 5.75, 1.05, 12)
    for a, b, d, e in ((8.0, 7.7, 0.15, -0.1), (8.55, 7.8, -0.12, 0.12), (9.05, 7.75, 0.1, -0.12), (9.5, 7.6, -0.1, 0.05)):
        c.path(soft([(a, b), (a + d, 7.1), (a + e, 6.5), (a + d, 5.85)]), color="#7A5C2E", width=1.3)
        c.path(soft([(a + d, 6.8), (a + d + 0.2, 6.5), (a + d + 0.18, 6.15)]), color="#7A5C2E", width=0.8)
    grain(c, 1.9, 2.35, 1.5, 18)
    for a, b, r in ((0.85, 0.95, 0.35), (1.55, 0.85, 0.32), (2.25, 0.9, 0.35), (2.9, 0.95, 0.3)):
        blob(c, [(a - r, b - 0.2), (a - 0.7 * r, b + 0.8 * r), (a + 0.6 * r, b + 0.8 * r), (a + r, b - 0.2)], colour=LINE, fill="#8E8A84")
    rect(c, 7.1, 0.35, 10.35, 0.95, colour=None, width=0, fill="#CFC8B8")
    for q in (0.55, 0.78):
        c.segment((7.1, q), (10.35, q), color="#A9A293", width=0.8, layer=MARK)
    rect(c, 7.1, 0.95, 10.35, 3.0, colour=None, width=0, fill="#CFE6F5")
    shell(c, 8.7, 1.5, 1.15)
