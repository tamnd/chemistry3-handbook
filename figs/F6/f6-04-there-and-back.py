"""F6, Chapter 4, fig:phg-there-back. Metal, calx and metal in the two languages: the arrows of the metal are the same, the small arrows at the side point the other way."""

from _f6_04 import FULL, GREY, INK, OXYGEN, POWDER, W, box, figure, heap, ingot, page, say, tint


@figure("f6-04-there-and-back", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Two rounds. In the upper one an arrow goes from metal to calx and one goes back. At the first a small arrow with the "
            "word phlogiston points away to the air, at the second one points in from the charcoal. In the lower one the same two "
            "arrows stand. At the first a small arrow with the word oxygen points in from the air, at the second one points away to "
            "the charcoal.")
def there_and_back(c):
    page(c, FULL, 2.95)
    for y, name, thing, out, colour in ((5.55, "in the language of phlogiston", "phlogiston", True, GREY), (1.85, "in the language of oxygen", "oxygen", False, OXYGEN)):
        box(c, 0.1, y - 1.72, W - 0.1, y + 1.8, tint(colour, 0.95), None)
        say(c, 0.3, y + 1.45, rf"\textbf{{{name}}}", pos="right", color=colour)
        ingot(c, 3.7, y - 0.25, 1.7, 0.5)
        say(c, 2.6, y, "metal", pos="left")
        heap(c, 9.8, y - 0.25, 1.6, 0.75, POWDER, k=0.85)
        say(c, 10.8, y, "calx", pos="right")
        c.arrow((4.95, y + 0.4), (8.8, y + 0.4), color=INK, width=1.9)
        c.arrow((8.8, y - 0.3), (4.95, y - 0.3), color=INK, width=1.9)
        for v, other, goes, s in ((y + 0.55, "the air", out, 1), (y - 0.45, "the charcoal", not out, -1)):
            a, b = (6.2, v), (6.2, v + 0.62 * s)
            c.arrow(*((a, b) if goes else (b, a)), color=colour, width=1.7)
            say(c, 6.42, v + 0.4 * s, f"{thing} {'to' if goes else 'from'} {other}", pos="right", color=colour)
