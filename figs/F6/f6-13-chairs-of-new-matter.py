"""F6, Chapter 13, fig:nmt-chairs. Twelve empty chairs: ten cards with a name, two with a question mark."""

from _f6_13 import FULL, GREY, INK, SLIP, SOFT, WOOD, bold, box, chair, figure, page, say, tint

CHAIRS = ((["Magda", "Staudinger"], ["25 years of", "one work"]), (["Julian", "Hill"], ["the thread", "of 1930"]), (["Donald", "Coffman"], ["the next", "thread"]), (["Joseph", "Labovsky"], ["from an ounce", "to a ton"]),
          (["Norman", "Heatley"], ["vessels and", "measuring"]), (["Margaret", "Jennings"], ["animals, and", "the paper"]), (["Mary Ethel", "Florey"], ["the doctor", "at the beds"]), (["Ruth Callow", "and five more"], ["grew the", "mould"]),
          (["Percy", "Julian"], ["no post for", "a Black man"]), (["St. Elmo", "Brady"], ["doctor's", "degree, 1916"]), (["?"], ["the patients", "of Kalihi"]), (["?"], ["the people of", "the Putumayo"]))


@figure("f6-13-chairs-of-new-matter", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Twelve empty wooden chairs in two rows. Cards with names stand on ten of them: Magda Staudinger, Julian Hill, Donald Coffman, Joseph Labovsky, Norman Heatley, Margaret Jennings, Mary Ethel Florey, Ruth Callow and five more, Percy "
            "Julian, St. Elmo Brady. On two chairs, for the patients of Kalihi and for the people of the Putumayo, the card has only a question mark.")
def chairs(c):
    page(c, FULL, 2.95)
    for k, (name, what) in enumerate(CHAIRS):
        x, y = 1.15 + 2.23 * (k % 6), 4.75 - 3.75 * (k // 6)
        c.segment((x - 1.0, y), (x + 1.0, y), color=SOFT, width=1.2)
        chair(c, x + 0.06, y, 1.2, WOOD)
        lost = name == ["?"]
        box(c, x - 1.03, y + 1.3, x + 1.03, y + 2.2, SLIP if lost else INK, tint(SLIP, 0.9) if lost else "white", 1.0, "dashed" if lost else "solid", 0.05)
        if lost:
            say(c, x, y + 1.75, bold("?"), color=SLIP, size="large")
        else:
            say(c, x, y + 1.95, [bold(w) if k_ else w for k_, w in enumerate(name)] if k != 7 else name, lead=0.4)
        say(c, x, y - 0.3, what, color=GREY, lead=0.38)
