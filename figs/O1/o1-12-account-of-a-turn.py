"""O1, Chapter 12, fig:rad-account. The energy along one turn of the wheel: +7, then far down."""

from _o1_12 import STEPS, words

from chb.figlib import FULL, figure, reactions

H = 2.6
S = STEPS["chlorine"]
END = S["whole_kj"]


@figure("o1-12-account-of-a-turn", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="A curve of the energy. It starts at 0, goes over a pass of 17 to a valley at plus 7, over a low second pass, and falls to minus 100. The "
            "start is Cl, CH4 and Cl2. The valley is HCl, CH3 and Cl2. The end is HCl, CH3Cl and Cl.")
def account_of_a_turn(c):
    c.view(0, 2.54 * FULL, -4.7, 2.54 * H - 4.7)               # the zero of the energy is the height 0
    f = reactions.profile(c, [0, 17, S["first_step_kj"], 10, END], source="malik2026",
                          height=5.0, low=-125, high=34, xs=[3.1, 4.9, 6.8, 8.4, 11.0])
    for i, t, dy in ((0, r"\mathrm{Cl\,{\bullet} + CH_4 + Cl_2}", -0.4), (2, r"\mathrm{HCl + CH_3\,{\bullet} + Cl_2}", -0.4), (4, r"\mathrm{HCl + CH_3Cl + Cl\,{\bullet}}", -0.4)):
        p = f.at(i)
        c.label((p[0] + (0.5 if i == 0 else 0), p[1] + dy), t, pos="center")
        words(c, p[0], p[1] + 0.38, ("$0$", "$%+.0f$" % S["first_step_kj"], "$%.0f$" % END)[i // 2], "accent")
