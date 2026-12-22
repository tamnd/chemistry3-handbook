"""F4, Chapter 10, fig:rin-builder. One group stays at corner 1, the other one goes round: five drawings, three heaps."""

from chb.figlib import FULL, figure

from _f4_ring import COUNT, MARK, PLUS, page, ring, tint

HOME = {2: ("ortho", COUNT), 3: ("meta", MARK), 4: ("para", PLUS)}


@figure("f4-10-two-groups-builder", size=(FULL, 2.25), aspect="auto", kind="drawing",
        alt="Five hexagons in a row, each with a dot at corner 1 and a second dot at corner 2, 3, 4, 5 or 6. The first three start the heaps "
            "ortho, meta and para. From the drawing with 5 an arrow goes back to meta, and from the drawing with 6 an arrow goes back to ortho.")
def two_groups_builder(c):
    page(c, FULL, 2.25)
    xs = {n: 1.5 + 2.62 * (n - 2) for n in range(2, 7)}
    for n, x in xs.items():
        same = min(n, 8 - n)                    # the flip over the line through the corners 1 and 4
        word, colour = HOME[same]
        c.text((x, 5.35), rf"\strut 1 and {n}", color="mutedtext")
        ring(c, (x, 3.75), 0.55, {0: "X", n - 1: "X"}, {0: "1", n - 1: str(n)}, size=0.15, stub=0.24, letters=False, colours={"X": colour})
        if n == same:
            c.rounded_rect(x - 0.85, 1.6, x + 0.85, 2.2, 0.1, fill=tint(colour, 0.85), color=colour, width=0.8)
            c.text((x, 1.9), rf"\strut {word}", color=colour)
        else:
            y, end = (1.05, xs[3]) if n == 5 else (0.45, xs[2])
            c.path([(x, 2.3), (x, y), (end, y)], color=colour, width=1.0)
            c.arrow((end, y), (end, 1.55), color=colour)
            c.text((x - 0.12, y + 0.25), rf"\strut flip: the same as 1 and {same}", pos="left", gap=0, color=colour)
