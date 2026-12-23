"""O1, Chapter 5, fig:trn-table. Two groups on a chair: which places do they take? One chair of each pair is drawn."""

from _o1_05r import OUTWARD, UPRIGHT, chair, draw_chair, page, words

from chb.figlib import FULL, figure

H = 3.35
# the corner of the second group, and the ways (up or down) of the two groups when they stand on one side of the ring
ROWS = (("1,2", 1), ("1,3", 2), ("1,4", 3))
TEXT = {(1, True): "one outward, one upright", (1, False): "both outward", (2, True): "both outward", (2, False): "one outward, one upright",
        (3, True): "one outward, one upright", (3, False): "both outward"}


@figure("o1-05-two-groups-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows, 1,2 and 1,3 and 1,4, and two columns, cis and trans. Both groups can be outward in 1,2 trans, 1,3 cis and 1,4 trans. "
            "In 1,2 cis, 1,3 trans and 1,4 cis one group is outward and one upright in each chair.")
def two_groups(c):
    page(c, FULL, H)
    high = [q[3] > 0 for q in chair()]
    words(c, 4.2, 8.1, r"\textit{cis}")
    words(c, 10.0, 8.1, r"\textit{trans}")
    for r, (name, j) in enumerate(ROWS):
        y = 6.75 - 2.65 * r
        c.segment((0.2, y + 1.05), (13.2, y + 1.05), color="muted", width=0.6)
        words(c, 0.75, y - 0.15, name)
        for x, same in ((4.2, True), (10.0, False)):
            one = "down"                                       # corner 0 is a high one, so its lower place is outward
            two = one if same else "up"
            draw_chair(c, (x, y), {0: {one: "R"}, j: {two: "R"}}, 0.85, reach=0.72, colors=(UPRIGHT, OUTWARD))
            upright = (two == "up") == high[j]
            assert TEXT[j, same] == ("one outward, one upright" if upright else "both outward")
            words(c, x, y - 1.32, TEXT[j, same])
