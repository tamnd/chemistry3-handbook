"""I2, Chapter 7, fig:hmp-six-distances. The two kinds of copper in the blue crystal of copper sulfate."""

from _i2_04 import model
from _i2_07 import WRONG, np, page, panel, say
from chb.figlib import FULL, figure


@figure("i2-07-six-distances-of-copper", size=(FULL, 2.95), aspect="auto", kind="molecule-3d",
        alt="Two copper ions of the same crystal, each with six oxygen. Left: 196.9 and 197.6 pm, two of each, to water, and 236.2 pm above and below. Right: 193.6 and 196.8 pm to water, and 241.0 pm above and below. The far ones belong to "
            "sulfate.")
def six_distances(c):
    page(c, FULL, 2.95)
    sites = (("one half of the copper, distances in pm", ((196.9, (1.3, 1.2, 0.8)), (197.6, (0.5, -1.5, 1.2)), (236.2, (1.6, -0.9, -1.6))), ("196.9", "197.6", "236.2")),
             ("the other half, distances in pm", ((193.6, (0.5, 1.7, 0.9)), (196.8, (1.7, 0, -1.0)), (241.0, (1.0, -1.1, 1.9))), ("193.6", "196.8", "241.0")))
    for k, (title, rows, far) in enumerate(sites):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.55, 7.35)
        say(c, x0 + 3.3, 6.95, title, hue="muted")
        up = np.array(rows[2][1]) / np.linalg.norm(rows[2][1])
        side = np.array(rows[0][1]) - up * (up @ np.array(rows[0][1]))
        side /= np.linalg.norm(side)
        turn = np.array([side, np.cross(up, side), up])
        atoms = []
        for r, v in rows:
            w = turn @ (np.array(v) / np.linalg.norm(v) * r)
            atoms += [("O", tuple(w)), ("O", tuple(-w))]
        model(c, (x0 + 2.1, 3.6), "Cu", atoms, 32, 14, 0.0106, rm=0.42, r=0.36)
        for y, words, hue in ((5.55, f"two at {far[2]}", WRONG), (3.95, f"two at {far[0]}", "ink"), (3.4, f"two at {far[1]}", "ink")):
            say(c, x0 + 4.45, y, words, pos="right", hue=hue, bold=hue == WRONG)
        say(c, x0 + 4.45, 5.05, "to sulfate", pos="right", small=True, hue="muted")
        say(c, x0 + 4.45, 2.9, "to water", pos="right", small=True, hue="muted")
