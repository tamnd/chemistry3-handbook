"""O2, Chapter 3, fig:imi-problem-judge. The last two frames as three students drew them, for the problem. The charges of A and C are wrong."""

from _o2_03 import FULL, card, figure, general, page, sign, tag

H = 3.45
ION = "[CH3:1][C:2]([H:4])=[N+:5]([H:7])[CH3:22].[O:10]([H:11])[H:12]"
END = "[CH3:1][C:2]([H:4])=[N:5][CH3:22].[O+:10]([H:7])([H:11])[H:12]"
XY = {1: (-.5, .866), 2: (0, 0), 4: (-.5, -.866), 5: (1, 0), 7: (1.5, .866), 22: (1.5, -.866), 10: (3.0, .6), 11: (3.3, 1.55), 12: (3.95, .3)}
XY2 = XY | {10: (3.1, .4), 7: (2.6, 1.25), 11: (3.6, 1.25), 12: (3.1, -.6)}


@figure("o2-03-error-iminium-with-minus", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows A, B and C. In each row an ion with a double bond between carbon and nitrogen, a hydrogen atom on nitrogen and a water molecule "
            "beside it goes to the imine and H3O plus. In A nitrogen has a minus sign in the first frame, in B a plus sign, and in C no sign. The "
            "second frame is the same in all rows.")
def judge(c):
    page(c, FULL, H)
    for k, (t, q) in enumerate((("A", -1), ("B", 1), ("C", 0))):
        y = 5.9 - 2.88 * k
        card(c, 0.1, y - 0.0, 13.36, y + 2.75)
        tag(c, 0.55, y + 2.35, t)
        general(c, ION, 1.5, y + 1.4, XY, names={22: "R"}, bond=0.76, letters=(1,), pairs=(10,), charge={5: q})
        sign(c, 6.7, y + 1.4, "<=>", 0.8)
        general(c, END, 8.1, y + 1.4, XY2, names={22: "R"}, bond=0.76, letters=(1,), pairs=(5, 10))
