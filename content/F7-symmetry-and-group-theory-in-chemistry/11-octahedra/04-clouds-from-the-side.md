---
title: Clouds from the side
---

So far each ligand had one cloud, and it looked at the metal. But a chloride ion has more. Two of its p clouds stand *across* the bond. The metal sees them from the side. Do they matter?

## Twelve more {#sec:oct-side}

Each of the six ligands has two clouds across its bond, at right angles to each other. That makes twelve. Clouds of this kind are called π clouds.

::: figure fig:oct-side-clouds {fig=f7-11-clouds-from-the-side width=1 interactive=clouds-from-the-side}
Two clouds from the side on each of six ligands. Those that lie in one direction have one colour of arrow.
:::

Which rows do they make? You need only one thing: which clouds are at their place after the move, and with which sign.

::: example ex:oct-twelve-side-clouds (Twelve, and two numbers do it)
*$E$* leaves all twelve: 12.

*$C_2$*, a half turn about $z$: the two ligands on $z$ stay. Each of them has two clouds across the $z$ axis, and both are reversed. This makes −4. The four other ligands leave their places.

*$C_4$* about $z$: again two ligands stay. But the quarter turn exchanges their two clouds, and nothing is left on the diagonal: 0.

*The mirrors* give 0 too. A ligand in the mirror has one cloud in the plane and one across it. The first one stays and the second one is reversed, so $1 - 1 = 0$. All other moves leave no ligand at its place.

The list is 12 for $E$, −4 for $C_2$, and 0 for all other kinds. Now try the rows. For each row $\mathrm T$, with 3 for $E$ and −1 for $C_2$, you get $(12\cdot3 + 3\cdot(-4)\cdot(-1))/48 = 48/48 = 1$. For a row with 2 and 2 you get $(24 - 24)/48 = 0$, and for a row with 1 and 1 you get $(12 - 12)/48 = 0$. So the twelve are
$$ \mathrm{t_{1g}} + \mathrm{t_{2g}} + \mathrm{t_{1u}} + \mathrm{t_{2u}} . $$
:::

There it is, the name that was missing: $\mathrm{t_{2g}}$. The three d orbitals that found nobody in Section 2 have partners now.

Look at $xy$ and at the ligand on the $x$ axis. It stands between a plus lobe and a minus lobe. Give it a cloud across the bond, in the direction of $y$, with its plus half on the side of the plus lobe. Now both halves agree. This works at four of the ligands at once.

::: figure fig:oct-fitting-side {fig=f7-11-the-fitting-side-clouds width=1 interactive=the-fitting-side-clouds}
The orbital $xy$ with the combination of side clouds that fits it. Each of the four clouds has its plus half beside a plus lobe.
:::

Each of the four gives the same share. Take one ligand from the side as the new unit, $e_\pi$. Then $xy$ has the strength 4 for clouds from the side, and so have $xz$ and $yz$. The pair $\mathrm e_g$ has the strength 0: a cloud across the bond changes its sign under a mirror that keeps a lobe of $\mathrm{e_g}$.

The rest is soon told. $\mathrm{t_{1u}}$ meets the p orbitals of the metal, which already have better partners. $\mathrm{t_{1g}}$ and $\mathrm{t_{2u}}$ find nobody among s, p and d.

## Up or down? {#sec:oct-up-or-down}

Two levels push each other apart: the lower one goes down and the upper one goes up. So it matters where the side clouds lie, below $\mathrm{t_{2g}}$ or above it.

*Full side clouds lie below.* The p clouds of a chloride ion hold electrons, and they lie lower than the d orbitals of the metal. So $\mathrm{t_{2g}}$ is pushed *up*, toward the pair. The gap becomes smaller.

*Empty clouds can lie above.* Carbon monoxide has a pair of empty orbitals that stand across its axis, and these lie high. Now $\mathrm{t_{2g}}$ is the lower partner and goes *down*. The gap becomes larger.

::: figure fig:oct-up-down {fig=f7-11-up-or-down width=1}
Three cases. No side clouds, full side clouds below the metal, and empty ones above it. Only $\mathrm{t_{2g}}$ moves.
:::

You can write it as one line. The pair is pushed up by $3e_\sigma$ and the set of three by $4e_\pi$:
$$ \text{gap in an octahedron} = 3e_\sigma - 4e_\pi . $$ {#eq:oct-gap}
Here $e_\pi$ is positive for full side clouds and negative for empty ones. The 3 and the 4 come from the shape. The two energies come from the metal and the ligand, and no table knows them.

::: remark
Two kinds of ligands can have the same six places and gaps that are far apart. Six water molecules round a titanium ion give a gap of $\qty{20300}{cm^-1}$ (@ex:cfs-how-big-is-it). I2 puts the ligands into an order by their gaps. The order is a question for the laboratory, and @eq:oct-gap tells only which two numbers are behind it.
:::

::: misconception mis:oct-symmetry-gives-the-gap (The table gives the size of the split)
**The idea:** "The table says $\mathrm{e_g}$ and $\mathrm{t_{2g}}$, so all octahedral complexes have the same gap."

**What is true:** The table says how many levels there are and how many orbitals each one holds. The numbers 3 and 4 come from the directions. The energies come from a measurement or from a computation (@sec:oct-up-or-down). Even the order can change.

We know of no study on this slip. It is easy to make, because the names stand beside the levels in each drawing, and a drawing must choose some height.
:::

::: figure fig:oct-error-gap {fig=f7-11-error-symmetry-gives-delta width=0.95}
One table and three gaps. All three drawings are allowed by the table, and it does not prefer any of them.
:::

::: check chk:oct-side
1. A ligand has only one full cloud across its bond and not two. Is the sum of all moves still possible with the whole box of the octahedron?
2. Ammonia has one lone pair, and it uses its other clouds for the bonds to hydrogen. Which of the three cases in @fig:oct-up-down fits it best?
3. Which gap is larger, the one with $e_\sigma = 7$ and $e_\pi = 1$ or the one with $e_\sigma = 6$ and $e_\pi = -1$?
4. Six ligands have three p clouds each. How many combinations do they make, and to which rows do those belong?
:::
