"""O3, Chapter 1: a model forbids."""

from _o3_01 import ACID_ION, ALCOHOL, FLAT, RULED_OUT, frame, general, heavy, lines, page, record, tag, two, words

from chb.figlib import FULL, figure


@figure("o3-01-a-model-forbids", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Model B in the middle: hydroxide comes to the CH2 group of the ester from behind. Left, what it allows: ethanoate and "
            "ethanol as products, and a rate that follows both the ester and hydroxide. Right, what it forbids: the oxygen atom of "
            "the hydroxide in the ethanoate, and a left-handed alcohol that comes out as it was in the ester.")
def a_model_forbids(c):
    page(c, FULL, 2.75)
    frame(c, 0.12, 0.2, 4.1, 6.75, k=1)
    frame(c, 9.45, 0.2, 13.4, 6.75, RULED_OUT, 0.95)
    words(c, 2.1, 6.3, "allowed")
    words(c, 11.45, 6.3, "forbidden", RULED_OUT)
    tag(c, "B", 6.78, 6.3)
    record(c, "hydroxide-and-the-ethyl-group", 1, 4.2, 3.9, wide=5.15, bond=0.78)
    lines(c, 6.78, 1.75, ["hydroxide comes from behind,", "all in one step"], "mutedtext")
    general(c, ACID_ION, FLAT, 0.3, 4.6, bond=0.66)
    general(c, ALCOHOL, FLAT, 2.3, 4.6, bond=0.62)
    words(c, 2.1, 5.55, "these two products")
    c.segment((0.5, 3.2), (3.7, 3.2), color="muted", width=0.5)
    lines(c, 2.1, 1.75, ["a rate that follows", "the ester and", "the hydroxide"])
    d, at = general(c, ACID_ION, FLAT, 10.55, 4.3, bond=0.76)
    heavy(c, at(6), side=(0.52, -0.2))
    lines(c, 11.45, 5.6, ["the O of the hydroxide", "in the ion of the acid"])
    c.segment((9.8, 3.2), (13.1, 3.2), color=RULED_OUT, width=0.5)
    lines(c, 11.45, 1.75, ["a left-handed alcohol", "that comes out", "left-handed"])
