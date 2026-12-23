"""A2, Chapter 4, fig:frg-six. The McLafferty rearrangement of the ion of butanal in three states, with half arrows."""

from _a2_04 import FULL, ION, LOST, figure, molecules, page, words


@figure("a2-04-six-atoms-in-a-ring", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="Three states. First, oxygen with a plus and a single electron, carbon 1, 2, 3 and 4 and a hydrogen atom of carbon 4 stand in a ring "
            "of six. Half arrows move the hydrogen atom to oxygen. Second, the hydrogen atom sits on oxygen, and carbon 4 has the single electron. Half "
            "arrows open the bond between carbon 2 and 3. Third, the ion of ethenol, 44, stays, and ethene, 28, leaves.")
def six(c):
    page(c, FULL, 2.6)
    m = molecules.mechanism("mechanisms/mclafferty-of-butanal.yaml")
    y, d = 3.9, []
    for k, x in enumerate((1.35, 5.9, 10.2)):
        d.append(molecules.state(c, m, k + 1, (x, y + 0.6), 1.1, letters="all"))
    for x in (3.65, 8.15):
        molecules.reaction_arrow(c, (x, y), "->", 0.8)
    for k in (0, 1):
        for n, (dx, dy) in {2: (-0.38, -0.3), 3: (-0.42, -0.22), 4: (0.5, -0.45), 5: (0.42, 0.3)}.items():
            p = d[k].at[n - 1 + k]  # the second record begins with the hydrogen atom
            words(c, p[0] + dx, p[1] + dy, str(n - 1), colour="mutedtext", size="footnotesize")
    words(c, 2.35, 1.35, "72")
    words(c, 7.0, 1.35, "still 72, nothing has left")
    words(c, 10.5, 1.35, "44, seen", colour=ION)
    words(c, 12.4, 1.35, "28, leaves", colour=LOST)
    c.segment((0.2, 0.95), (13.2, 0.95), color="light", width=0.6)
    words(c, 6.7, 0.5, "The small numbers count the carbon atoms from the C=O.", colour="mutedtext")
