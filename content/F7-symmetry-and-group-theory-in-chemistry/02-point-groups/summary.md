---
title: Summary
---

You began with a drawer that was sorted by colour. Now it has fourteen boxes, and you can put a new model into the right one after at most six questions. @fig:knd-summary has the whole path.

::: figure fig:knd-summary {fig=f7-02-summary-six-questions width=1}
The path with one molecule at each end. Read it from the top, and stop at the first end that you reach.
:::

1. *A box is a list of moves.* Molecules with the same list have the same point group (@def:knd-point-group). The number of moves by itself does not name the box: methane and benzene both have 24.
2. *Ask in order.* A line? A cube? Which main axis? Axes across? A mirror across? A mirror along? (@prop:knd-questions)
3. *One gives n.* One half-turn axis across a main axis of order $n$ brings $n$ of them, and one mirror along it brings $n$, each time with neighbours at $180°/n$ (@prop:knd-axes-across, @prop:knd-mirrors-along).
4. *The axes across hide.* Look along the main axis, and search halfway between an atom at the front and one at the back. This is how allene and ethane give up their secret.
5. *Count with one atom.* The places it can reach, times the moves that leave it, is the number of all moves (@prop:knd-count). Compare this with the number that belongs to the name.
6. *A marked atom takes moves away.* From methane with 24 you come to 6 and to 4 (@prop:knd-replace). In a crystal the neighbours do the same by small shifts, so say how exact the box is meant to be.

Chapter 3 uses the boxes at once. Some of them forbid a molecule to have a dipole, and some forbid it to have a hand. No calculation is needed for that.

## Formulas

| Formula | What it is good for | When it fails |
| ---------------- | ------------------------ | ------------------------ |
| $180°/n$ | the angle between neighbouring axes across, or between neighbouring mirrors along | when there is not even one such axis or mirror |
| $n$, $2n$, $4n$ | the number of moves for a name with one main axis | for the lines, and for the boxes of the cube |
| places × moves that stay | the number of all moves, from one atom | for a line, where the number has no end |

## Signs

| Sign | Meaning | Where |
| ------------ | -------------------------------------- | ------------ |
| $\mathrm{C}_n$, $\mathrm{D}_n$ | groups with one main axis, without and with half-turn axes across | @sec:knd-names |
| $\mathrm{S}_{2n}$ | groups with an improper axis and no mirror | @sec:knd-c-n-h |
| $\mathrm{C_s}$, $\mathrm{C_i}$, $\mathrm{C_1}$ | groups with one mirror, with a centre, with nothing | @sec:knd-poor |
| $\mathrm{T_d}$, $\mathrm{O_h}$, $\mathrm{I_h}$ | the groups of methane, of $\ce{SF6}$ and of $\ce{C60}$ | @sec:knd-cube |
| $\mathrm{C_{\infty v}}$, $\mathrm{D_{\infty h}}$ | the groups of the lines | @sec:knd-lines |
| $\sigma_\mathrm{h}$, $\sigma_\mathrm{v}$, $\sigma_\mathrm{d}$ | a mirror across the main axis, along it, along it between other axes | @sec:knd-c-n-v |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why does the path begin with the line and the cube, and not with the main axis? (@sec:knd-first)
2. Water is flat. Why does its name have a v and not an h? (@sec:knd-c-n-h)
3. Where do you look for the axes across in allene? (@sec:knd-allene)
4. What are the three boxes of ethane, and at which angles? (@sec:knd-ethane)
5. How many moves has a cube, counted with one corner? (@sec:knd-cube)
6. Why has $\ce{CH2Cl2}$ fewer moves than $\ce{CHCl3}$? (@sec:knd-replace)
