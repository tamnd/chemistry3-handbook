"""S14, Chapter 5, fig:une-what-the-stream-shows. Three reasons for the bend, and what the tests of refs/ziaeimoayyed2000 say."""

from _s14 import table
from _s14_05 import page, sign_at, stream, water, words
from chb.figlib import FULL, figure




def lines(*t, colour="ink"):
    def cell(c, x, y):
        for k, s in enumerate(t):
            words(c, (x, y + 0.42 * ((len(t) - 1) / 2 - k)), s, size="footnotesize", colour=colour)
    return cell


def charge(c, x, y):
    stream(c, x - 0.3, y + 0.75, y - 0.75, 0.45)
    for v in (0.5, 0.1, -0.3):
        sign_at(c, (x - 0.65 + 0.1 * (0.5 - v), y + v), "+", s=0.09)
    rubber(c, x + 0.85, y)


def turning(c, x, y):
    for v, t in ((0.38, 176), (-0.38, 186)):
        water(c, (x - 0.3, y + v), t + 180, r=0.19)
    rubber(c, x + 0.85, y)


def nearer(c, x, y):
    water(c, (x - 0.2, y), 0, r=0.24)
    c.arrow((x + 0.12, y + 0.42), (x + 0.5, y + 0.42), width=1.2)
    rubber(c, x + 0.85, y)


def rubber(c, x, y):
    """The side of the balloon that looks to the stream."""
    c.path([(x + 0.3, y + 0.6), (x + 0.05, y + 0.35), (x, y), (x + 0.05, y - 0.35), (x + 0.3, y - 0.6)], color="#C8553D", width=1.8)
    for v in (0.27, -0.27):
        sign_at(c, (x + 0.27, y + v), "-", s=0.08)


@figure("s14-05-what-the-stream-shows", size=(FULL, 3.0), kind="drawing",
        alt="A table with three reasons and two tests. In an even field, does the reason bend the stream? A charge: yes. Turned molecules: no. A near end that is "
            "pulled more: no. Does a shield round the cup end the bend? A charge: yes. The other two: no. The last row says what was seen: the "
            "stream bends in an even field, and with the shield it does not bend.")
def shows(c):
    page(c, FULL, 3.0)
    heads = [None, lines("The reason"), lines("Does it bend the stream", "in an even field?"), lines("Does a shield at", "the cup end the bend?")]
    rows = [[charge, lines("The stream", "has a charge."), lines("Yes. The field", "pulls on a charge."), lines("Yes. No charge", "gets into the stream.")],
            [turning, lines("The molecules", "turn."), lines("No. The two", "pulls cancel."), lines("No. They would", "turn all the same.")],
            [nearer, lines("The near end is", "pulled more."), lines("No. No end is", "in a stronger field."), lines("No. The balloon", "is still near.")],
            [None, lines("Seen"), lines("It bends."), lines("The bend ends.")]]
    table(c, 0.2, 7.3, [2.5, 3.0, 3.8, 3.75], rows, heads=heads, high=[1.72, 1.72, 1.72, 0.7], head=1.05, colours=[None, None, None, "#0F766E"])
