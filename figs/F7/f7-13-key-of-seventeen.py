"""F7, Chapter 13, fig:wlp-key. The key that leads to the 17 names. Its lines are made from the table of the groups."""

from _f7_13 import GROUPS, TURN, mark, page

from chb.figlib import FULL, figure

ORDER = ["cm", "pm", "pg", "p1", "p2mm", "c2mm", "p2mg", "p2gg", "p2", "p3m1", "p31m", "p3", "p4mm", "p4gm", "p4", "p6mm", "p6"]
LAST = {"cm": "with a glide between the mirrors", "pm": "without such a glide", "pg": "with a glide", "p1": "without a glide",
        "p2mm": "two directions, all centres on mirrors", "c2mm": "two directions, not all centres", "p2mg": "only one direction of mirrors", "p2gg": "with a glide",
        "p2": "without a glide", "p3m1": "all centres on mirrors", "p31m": "not all centres on mirrors", "p3": "", "p4mm": "all centres on mirrors",
        "p4gm": "not all centres on mirrors", "p4": "", "p6mm": "", "p6": ""}


@figure("f7-13-key-of-seventeen", size=(FULL, 3.55), kind="drawing",
        alt="A tree that begins with the largest turn, 1, 2, 3, 4 or 6, and branches by the questions: is there a mirror, in one or more directions, does every centre lie on a mirror, is there a glide. At its 17 ends stand the names of the plane groups.")
def f(c):
    page(c, FULL, 3.55)
    rows, y = [], 8.05
    last = None
    for name, g in sorted(GROUPS.items(), key=lambda q: (int(q[1]["largest_turn"]), q[1]["mirror"] == "no", ORDER.index(q[0]))):
        n = int(g["largest_turn"])
        y -= 0.44 if n == last else 0.66 if last else 0.0
        last = n
        rows.append((name, n, g["mirror"] == "yes", y))
    for x, words in ((1.1, "largest turn"), (3.6, "mirror?"), (8.0, "next question"), (12.6, "name")):
        c.text((x, 8.65), words, size="small", color="mutedtext")
    for n in (1, 2, 3, 4, 6):
        all_ = [r for r in rows if r[1] == n]
        mid = sum(r[3] for r in all_) / len(all_)
        c.text((0.55, mid), str(n))
        if n > 1:
            mark(c, (1.1, mid), n, r=0.17)
        for yes in (True, False):
            part = [r for r in all_ if r[2] == yes]
            h = sum(r[3] for r in part) / len(part)
            c.path([(1.45, mid), (2.1, mid), (2.6, h), (3.1, h)], color="muted", width=0.9)
            c.text((3.6, h), "yes" if yes else "no", size="small")
            for name, _, _, at in part:
                words = LAST[name]
                c.path([(4.05, h), (4.45, h), (4.85, at), (5.15, at)] if len(part) > 1 or words else [(4.05, h), (11.95, h)], color="muted", width=0.9)
                if words:
                    c.text((5.25, at), words, size="small", pos="right")
                    c.segment((10.9, at), (11.95, at), color="muted", width=0.9)
                c.text((12.6, at), name, color=TURN)
