"""F6, Chapter 3, fig:scp-old-letter. Five pieces of the report on the mint, pages 110 and 111 of the edition of 1680, typed again."""

from _f6_03 import FULL, W, canvas, figure, letter, page

LINES = ("I took a Top of Spearmint, about an Inch Long, and put it into a good Vial full of Spring water",
         "within a few Dayes this Mint began to shoot forth Roots into the Water", "and in a short time it had numerous Roots and Leaves",
         "and these very strong and fragrant of the Odour of the Mint", "but the Heat of my Chamber, as I suppose, kill'd the Plant")
SHOWN = ["I took a Top of Spearmint, about an Inch Long,", "    and put it into a good Vial full of Spring water", *LINES[1:]]
assert " ".join(x.strip() for x in SHOWN[:2]) == LINES[0]


@figure("f6-03-problem-old-letter", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="An old page with five numbered pieces and an empty circle beside each. 1: I took a Top of Spearmint, about an Inch Long, and put it into a good Vial full of Spring water. 2: within a few Dayes this Mint began to shoot forth Roots into the Water. "
            "3: and in a short time it had numerous Roots and Leaves. 4: and these very strong and fragrant of the Odour of the Mint. 5: but the Heat of my Chamber, as I suppose, kill'd the Plant.")
def mint(c):
    canvas(c, FULL, 1.95)
    lines = [("" if x.startswith(" ") else f"{n}  ") + x.strip() for n, x in zip((1, 0, 2, 3, 4, 5), SHOWN, strict=True)]
    lines[1] = r"\quad " + lines[1]
    at = page(c, 1.0, 0.1, W - 0.1, 4.85, lines, "Boyle, pages 110 and 111: the mint", lead=0.56)
    for k in (1, 3, 4, 5, 6):
        letter(c, 0.5, at[k], "?")
