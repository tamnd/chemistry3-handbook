"""O2, Chapter 2, fig:add-oxygen-places. Heavy oxygen of water goes into acetone by way of the hydrate."""

from _o2_02 import FULL, ce, figure, full, full_oh, page, say, sign, sk

H = 2.1


def water(c, x, y, heavy):
    if heavy:
        c.text((x, y), ce("H2"), pos="left", gap=0)
        full(c, (x + 0.22, y))
    else:
        c.text((x, y), ce("H2O"))


@figure("o2-02-oxygen-changes-places", size=(FULL, H), aspect="auto", kind="structure",
        alt="Acetone with a common oxygen atom and water with a heavy one, drawn as a full disc, are in balance with a hydrate that has one common OH group and one "
            "heavy OH group. The hydrate is in balance with acetone that has the heavy oxygen atom and common water. Under the hydrate stands: 1 in 500.")
def places(c):
    page(c, FULL, H)
    y = 3.1
    sk(c, "acetone", 1.05, y, bond=0.75)
    c.text((2.15, y), "$+$")
    water(c, 2.95, y, True)
    sign(c, 4.3, y, "<=>", 1.0)
    d = sk(c, "propane-2-2-diol", 6.45, y, bond=0.8, bare=(4,))
    full_oh(c, d.atom(4))
    sign(c, 8.65, y, "<=>", 1.0)
    e = sk(c, "acetone", 10.4, y, bond=0.75)
    full(c, e.atom(4))
    c.text((11.5, y), "$+$")
    water(c, 12.45, y, False)
    say(c, 6.45, 0.95, "the hydrate:", "1 molecule in 500")
    say(c, 1.8, 0.95, "the old oxygen atom", "is in acetone")
    say(c, 11.3, 0.95, "the heavy oxygen atom", "is in acetone")
    say(c, 6.45, 4.95, "either OH group can leave", colour="mutedtext")
