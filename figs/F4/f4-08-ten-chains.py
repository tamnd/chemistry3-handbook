"""F4, Chapter 8, fig:chn-ten-chains. Ten skeletons for the check: how long is the longest chain?"""

from _f4_chain import bent, longest, page, skeleton

from chb.figlib import FULL, figure, molecules

TEN = (bent(molecules.structure("structures/hexane.yaml"), 30, -30, -90, -30, 30),
       bent(molecules.structure("structures/3-methylpentane.yaml"), -90, -30, -150, 30, -30),
       bent(molecules.structure("structures/2-methylpentane.yaml"), 30, 90, -30, 30, -30),
       bent(molecules.structure("structures/2-3-dimethylbutane.yaml"), 30, 90, -30, 30, -90),
       bent(molecules.structure("structures/3-ethylpentane.yaml"), 30, -30, -90, -30, 30, -30),
       bent(molecules.structure("structures/2-2-4-trimethylpentane.yaml"), 90, 30, 180, 90, 30, 90, -30),
       bent(molecules.structure("structures/3-methylhexane.yaml"), 210, 270, 210, -30, 30, -30),
       bent(molecules.structure("structures/2-3-dimethylpentane.yaml"), -30, -90, 30, 90, -30, 30),
       bent(molecules.structure("structures/4-ethyl-3-methylheptane.yaml"), -30, -90, 210, -30, 30, 90, -90, -30, -90),
       bent(molecules.structure("structures/2-methylhexane.yaml"), -30, 30, -90, -150, -90, -30))
ANSWERS = [len(longest(m)[0]) for m in TEN]
assert ANSWERS == [6, 5, 5, 4, 5, 5, 6, 5, 7, 6]


@figure("f4-08-ten-chains", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Ten skeletons with the letters a to j, bent in many ways. Each has between six and ten carbons.")
def ten_chains(c):
    page(c, FULL, 2.5)
    for k, mol in enumerate(TEN):
        x, y = 1.4 + 2.62 * (k % 5), 4.85 - 3.1 * (k // 5)
        skeleton(c, mol, (x, y), bond=0.6)
        c.text((x - 1.1, y + 1.2), rf"\strut {'abcdefghij'[k]}", color="mutedtext")
