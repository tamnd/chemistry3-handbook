"""T1, Chapter 3, Section 5. Two accounts are added, and the stream between the boxes drops out."""

from _t1 import MASS, page, words

from chb.figlib import FULL, figure

H = 1.75


@figure("t1-03-cancelled-stream", size=(FULL, H), kind="drawing",
        alt="Three lines like an addition. First box: 0 is stream 1 minus stream 2 minus stream 3. Second box: 0 is stream 3 minus stream 4 minus stream 5. The two terms with stream 3 stand under each other and both are crossed out. Under a line stands: both, 0 is stream 1 minus stream 2 minus stream 4 minus stream 5.")
def way(c):
    page(c, FULL, H)
    xs = (4.3, 5.9, 7.5, 9.1, 10.7)
    rows = (("first box", 3.6, ("$m_1$", "$-m_2$", "$-m_3$", "", "")), ("second box", 2.65, ("", "", "$+m_3$", "$-m_4$", "$-m_5$")), ("both", 1.05, ("$m_1$", "$-m_2$", "", "$-m_4$", "$-m_5$")))
    for name, y, terms in rows:
        words(c, 0.4, y, name, pos="right")
        words(c, 3.1, y, "$0=$")
        for x, t in zip(xs, terms):
            if t:
                words(c, x, y, t)
    for y in (3.6, 2.65):
        c.segment((7.0, y - 0.25), (8.05, y + 0.25), color="#B91C1C", width=1.6)
    c.segment((0.4, 1.95), (11.5, 1.95), width=1.1)
    words(c, 11.7, 1.95, "added", pos="right", colour="mutedtext")
    c.rounded_rect(6.75, 2.15, 8.25, 4.1, 0.15, width=0.9, color=MASS, dash="dashed")
    words(c, 8.45, 3.6, "out of one, into the other", pos="right", colour="mutedtext")
