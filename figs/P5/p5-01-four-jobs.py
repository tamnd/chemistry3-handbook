"""P5, Chapter 1, fig:wlt-four-jobs. The four jobs of a molecule of carbon monoxide, each with its smallest packet."""

from _p5_01 import CO, FULL, JUMP, JUMP_CO, LOSE_CO, LOST, SHAKE, TURN, EV, figure, molecule, page, photon, say

H = 2.75
PACKETS = (2 * CO.b(), CO.step(), JUMP_CO, LOSE_CO * EV)
JOBS = (("turn", TURN, "it turns faster", 1, "3.845"), ("shake", SHAKE, "it shakes harder", 4, "2143"),
        ("jump", JUMP, "a wider cloud", 8, "64,750"), ("lose", LOST, "an electron leaves", 12, "113,000"))


@figure("p5-01-four-jobs", size=(FULL, H), kind="drawing",
        alt="Four pictures of a molecule of carbon monoxide. It turns faster, with a packet of 3.845 waves for each centimetre. It shakes harder, 2143. One electron goes to a wider cloud, 64,750. One electron leaves, 113,000. The photon above each molecule has more waves from left to right.")
def draw(c):
    page(c, FULL, H)
    assert abs(PACKETS[0] - 3.845) < 0.001 and abs(PACKETS[1] - 2143.3) < 0.1 and round(PACKETS[2], -1) == 64750 and round(PACKETS[3], -3) == 113000
    for k, (job, colour, words, waves, packet) in enumerate(JOBS):
        x = 1.7 + 3.4 * k
        photon(c, (x - 1.1, 6.3), (x + 1.1, 6.3), colour, waves=waves, height=0.14, width=1.2)
        molecule(c, x, 3.95, job=job, angle=25 if job == "turn" else 0)
        say(c, x, 2.15, words, pos="center", color=colour)
        say(c, x, 1.35, packet, pos="center", size="normalsize", color=colour)
    say(c, 6.8, 0.45, r"the smallest packet for this job, $\text{cm}^{-1}$", pos="center", color="mutedtext")
