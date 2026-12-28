"""T4, Chapter 14, fig:rtk-six-chairs. Six people round a table, and what each of them needs to know."""

from _t4_14 import BACK, FILL, FULL, GREEN, GREY, HOUSE, MASS, SCHOOL, WATER, WRONG, figure, layer, page, paper, tint, words

CHAIRS = (("the plant", ["What may we build,", "and by when?"], MASS), ("a worker", ["Will my job be there", "in ten years?"], HOUSE), ("a nurse", ["What do I do", "if it leaks?"], WRONG),
          ("a farmer", ["What falls on", "my field?"], GREEN), ("a parent", ["What does my child", "breathe at school?"], SCHOOL), ("the mayor", ["Who pays, and who", "answers for it?"], WATER))


@figure("t4-14-six-chairs", size=(FULL, 3.0), kind="drawing",
        alt="A long table from above with three chairs on each side. The plant asks what it may build and by when. A worker asks if the job will be there in ten years. A nurse asks what to do if it leaks. A farmer asks what falls on the field. A parent asks what the child breathes at school. The mayor asks who pays and who answers for it.")
def views(c):
    page(c, FULL, 3.0)
    c.rounded_rect(1.0, 3.0, 12.6, 4.6, 0.3, color="#7C4A2D", width=1.3, fill=tint("#7C4A2D", 0.8), layer=BACK)
    paper(c, 6.0, 3.35, 7.6, 4.25, GREY)
    words(c, 6.8, 3.8, "the map")
    for i, (name, ask, col) in enumerate(CHAIRS):
        x, up = 2.6 + 4.2 * (i % 3), i < 3
        y = 5.0 if up else 2.6
        c.rounded_rect(x - 0.45, y - 0.3, x + 0.45, y + 0.3, 0.12, color=col, width=1.2, fill=tint(col, 0.6), layer=FILL)
        words(c, x, y + (0.6 if up else -0.6), name, colour=col)
        words(c, x, y + (1.45 if up else -1.45), ask)
