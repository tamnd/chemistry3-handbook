"""S1, Front matter, fig:s1-call. Something went wrong: say it, call, and look at the numbers on the wall."""

from _s1 import INK, Art, box, hand, oval, person, strip, tube
from _s1_00 import lines

from chb.figlib import FULL, figure

COLOURS = "real"


def phone(a):
    """A telephone in the hand, 0.5 units wide and 1.1 high, with its middle at (0, 0)."""
    a.shape(box(-0.25, -0.55, 0.25, 0.55, 0.08), "#3E414A", INK, 1.2)
    a.shape(box(-0.18, -0.36, 0.18, 0.42, 0.03), "#CFE6F5", None)
    a.dot((0, -0.45), 0.05, "#FFFFFF")


def bubble(a, x, y, tip, r=(0.62, 0.55)):
    """A speech bubble whose tip points at the mouth."""
    a.shape(tube([(x + (tip[0] - x) * 0.3, y + (tip[1] - y) * 0.3), tip], 0.3, 0.04, soft=False), "#FFFFFF", INK, 1.2)
    a.shape(oval((x, y), *r), "#FFFFFF", INK, 1.2)
    a.shape(oval((x, y), r[0] - 0.05, r[1] - 0.05), "#FFFFFF", None)


@figure("s1-00-call", size=(FULL, 2.5), kind="story",
        alt="Three pictures. 1: Sam holds up a hand and speaks to Grandfather, and Grandfather bends his look to him. 2: Grandfather speaks into a telephone, and Sam stands beside "
            "him. 3: A paper hangs on the wall over a small table with a telephone. The paper has two empty lines for two numbers, one beside a red cross shape and one beside a bottle.")
def call(c):
    b = strip(c, 3, FULL, 2.5, top=None)
    a = Art(c)
    for x0, y0, x1, _ in b:
        a.shape(box(x0 + 0.03, y0 + 0.03, x1 - 0.03, y0 + 0.75, 0.2), "#E9D9BE", None)
    y = b[0][1] + 0.3
    x0 = b[0][0]
    person(c, "sam", (x0 + 1.15, y), 0.5, right=(1.75, 3.9), mood="o", look=(1, 0.6))
    person(c, "grandfather", (x0 + 3.15, y), 0.46, look=(-1, -0.8))
    bubble(a, x0 + 2.0, y + 4.55, (x0 + 1.45, y + 3.0), r=(0.6, 0.5))
    a.word((x0 + 2.0, y + 4.55), r"\textbf{!}")
    x0 = b[1][0]
    person(c, "sam", (x0 + 0.95, y), 0.5, mood="flat", look=(1, 0.6))
    p = person(c, "grandfather", (x0 + 2.75, y), 0.46, right=(1.35, 4.6), mood="o")
    phone(p.sub((1.28, 5.0), 0.85, turn=-8))
    hand(p, "grandfather", (1.45, 4.62))
    x0 = b[2][0]
    a.shape(box(x0 + 0.6, 2.05, x0 + 3.65, 5.35, 0.05), "#FFFFFF", INK, 1.3)
    a.dot((x0 + 2.12, 5.12), 0.1, "#E4483C", INK, 1.0)
    for q in ((x0 + 1.15, 4.1), ):                          # help at once
        a.shape(box(q[0] - 0.12, q[1] - 0.35, q[0] + 0.12, q[1] + 0.35, 0.02), "#C0392B", None)
        a.shape(box(q[0] - 0.35, q[1] - 0.12, q[0] + 0.35, q[1] + 0.12, 0.02), "#C0392B", None)
    m = Art(c, (x0 + 1.15, 2.4), 0.8)                       # a bottle: the poison centre
    m.shape(box(-0.32, 0.0, 0.32, 0.75, 0.08), "#D9C6EA", INK, 1.2)
    m.shape(box(-0.14, 0.75, 0.14, 1.0, 0.02), "#7C5BA0", INK, 1.1)
    lines(a, x0 + 1.75, x0 + 3.35, (3.85, 2.5), "#5B6472", 2.0)
    a.shape(box(x0 + 0.5, 1.35, x0 + 3.75, 1.6, 0.05), "#D2A067", "#7A4B22", 1.2)
    phone(Art(c, (x0 + 2.9, 1.71), 0.9, turn=90))
