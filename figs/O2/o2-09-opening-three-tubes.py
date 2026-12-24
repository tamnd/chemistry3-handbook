"""O2, Chapter 9, fig:bnz-opening. Three closed tubes with clear liquids, and the ring of each."""

from _o2_09 import HEAT, OUT, page, sticks, tube, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-09-opening-three-tubes", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three closed glass tubes in a rack, each with a clear liquid. Below them stand three rings of six: cyclohexene with one double bond, cyclohexa-1,3-diene with two, "
            "benzene with three. Beside the first two stand the heats 118.6 and 229.6 kJ/mol, and beside the third a question mark.")
def tubes(c):
    page(c, FULL, H)
    for y in (4.05, 5.45):
        c.rounded_rect(1.0, y, 12.46, y + 0.2, 0.05, fill="#D6C7B0", color="#8B6F47", width=0.8, layer=0)
    for x, name, d in ((2.6, "cyclohexene", (1,)), (6.73, "cyclohexa-1,3-diene", (1, 3)), (10.86, "benzene", (0, 2, 4))):
        tube(c, x, 3.55, 0.85, 2.75, "#93C5FD", 0.6, 0.72)
        sticks(c, x, 2.05, 6, d, bondlength=0.75)
        words(c, x, 0.85, name)
        heat = "?" if name == "benzene" else f"{HEAT[name][0]} kJ/mol"
        words(c, x, 0.35, heat, OUT)
