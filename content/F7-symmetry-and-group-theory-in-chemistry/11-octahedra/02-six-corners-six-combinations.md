---
title: Six corners, six combinations
---

Now the balls. Each of the six ligands brings one cloud that looks at the middle. It is round about the line to the metal. This can be the lone pair of a water molecule or of ammonia. Such a cloud is called a σ cloud, and we write $\sigma$ with the place as a small letter: $\sigma_z$ and $\sigma_{-z}$ stand on the $z$ axis, and so on.

## Who stays? {#sec:oct-six-balls}

::: figure fig:oct-six-balls {fig=f7-11-six-balls-under-moves width=1 interactive=six-balls-under-moves}
One move of each kind that leaves at least one ball at its place. The balls that stay have a ring.
:::

::: example ex:oct-six-sigma (The list of the six)
Count the balls that stay at their places, for the ten kinds of moves.

*Turns.* $E$: all 6. $C_3$, about the middle of a face: 0. $C_2'$, about the middle of an edge: 0. $C_4$ and $C_2$, about a corner: 2, the ones on the axis.

*With the centre.* $i$ exchanges opposite balls: 0. $S_6$ leaves none. The mirror $\sigma_\mathrm d$ goes through two balls and between the others: 2. $S_4$ leaves none. The mirror $\sigma_\mathrm h$ contains four balls: 4.

The list is 6, 0, 0, 2, 2, 0, 0, 2, 0, 4. Take it apart. For $\mathrm{A_{1g}}$ add all with their numbers:
$$ (6 + 6\cdot2 + 3\cdot2 + 6\cdot2 + 3\cdot4)/48 = 48/48 = 1 . $$
For $\mathrm{E_g}$ only $E$, $C_2$ and $\sigma_\mathrm h$ count, each with a 2: $(12 + 12 + 24)/48 = 1$. For $\mathrm{T_{1u}}$ you find $(18 + 12 - 6 + 12 + 12)/48 = 1$. *The check:* $1 + 2 + 3 = 6$. Nothing is left.
$$ \text{six clouds} = \mathrm{a_{1g}} + \mathrm{e_g} + \mathrm{t_{1u}} $$
:::

::: figure fig:oct-one-two-three {fig=f7-11-six-into-one-two-three width=1}
The list of the six balls, and the three rows that add up to it.
:::

## Draw them {#sec:oct-draw-six}

::: definition def:oct-ligand-group-orbital (Combination of the ligands) {lean="none: a name"}
A symmetry-adapted combination of the clouds of all ligands round one middle atom is a **ligand group orbital**.
:::

::: derivation der:oct-six-combinations (Six combinations without a long sum) {lean="none: values of six functions at six places, checked on the page"}
**The metal shows the way.** The metal has orbitals of all three rows: s is $\mathrm{a_{1g}}$, the three p are $\mathrm{t_{1u}}$, and two of the d are $\mathrm{e_g}$. Take one of them and walk to the six places of the ligands. Write down the value that the function has there. The six numbers are a pattern on the ligands.

**The pattern is in the same row.** A move carries the function to other places and the ligands to the same other places. So the pattern does what the function does.

**The numbers,** in the order $z$, $-z$, $x$, $-x$, $y$, $-y$:

| Row | orbital of the metal | pattern | factor for the length 1 |
| ---- | ------ | ------------------ | ---- |
| $\mathrm{a_{1g}}$ | s | 1, 1, 1, 1, 1, 1 | $1/\sqrt6$ |
| $\mathrm{t_{1u}}$ | $\mathrm p_z$ | 1, −1, 0, 0, 0, 0 | $1/\sqrt2$ |
| | $\mathrm p_x$ | 0, 0, 1, −1, 0, 0 | $1/\sqrt2$ |
| | $\mathrm p_y$ | 0, 0, 0, 0, 1, −1 | $1/\sqrt2$ |
| $\mathrm{e_g}$ | $z^2$ | 2, 2, −1, −1, −1, −1 | $1/\sqrt{12}$ |
| | $x^2-y^2$ | 0, 0, 1, 1, −1, −1 | $1/2$ |

**They are all.** Any two of the six patterns stand at right angles: multiply them place by place, and the sum is zero. Six clouds make six independent combinations and no more. So the list is complete.
:::

In the first pattern all ligands have one sign. If you think of the cloud as a balloon, it breathes: all six sides go out together. In the second set one side has plus and the opposite one has minus, and this is what a p orbital looks like from outside.

::: figure fig:oct-breathing {fig=f7-11-breathing-combination width=1 interactive=breathing-combination}
The combination $\mathrm{a_{1g}}$: six equal signs. It meets the s orbital of the metal.
:::

::: figure fig:oct-opposite-pairs {fig=f7-11-three-opposite-pairs width=1 interactive=three-opposite-pairs}
The three combinations $\mathrm{t_{1u}}$: plus on one ligand, minus on the opposite one. Each of them meets one p orbital.
:::

The pair $\mathrm{e_g}$ is the interesting one. Its two patterns look as different as the two d orbitals do. The first uses all six ligands, in the sizes 2 and 1. The second uses only four of them. You can also get the pair without the metal, by the sum over the moves:

::: example ex:oct-the-pair-of-the-ligands (The pair from one ligand)
Start with $\sigma_z$ and take the row $\mathrm{E}$ with 2, −1, 0, 0, 2 for the 24 turns.

*Where does the ligand go?* Four turns leave it at $z$: $E$, two quarter turns and one half turn about $z$. Their characters add up to $2 + 0 + 0 + 2 = 4$. Four turns carry it to $-z$: two half turns $C_2$ about $x$ and $y$, and two half turns $C_2'$. They add up to $2 + 2 + 0 + 0 = 4$. Four turns carry it to $x$: two of the kind $C_3$, one $C_4$ and one $C_2'$, and this makes $-1 - 1 + 0 + 0 = -2$. The three other places are like $x$.

*The sum* is (4, 4, −2, −2, −2, −2). Up to a factor this is 2, 2, −1, −1, −1, −1.

*The partner.* Start with $\sigma_x$, and you get −1, −1, 2, 2, −1, −1. Start with $\sigma_y$, and you get −1, −1, −1, −1, 2, 2. The difference of these two is 0, 0, 3, 3, −3, −3. A factor does not matter, so the partner is 0, 0, 1, 1, −1, −1.
:::

::: figure fig:oct-two-of-e {fig=f7-11-the-two-of-e width=1 interactive=the-two-of-e}
The pair $\mathrm{e_g}$ of the ligands, each beside the d orbital that it meets. A large ball is a large share.
:::

## Nobody for three of them {#sec:oct-nobody}

Compare the lists. The ligands have $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ and $\mathrm{e_g}$. The metal has these three, and it has $\mathrm{t_{2g}}$ too. On the other side there is nobody with this name.

::: proposition prop:oct-no-partner-no-bond (No partner, no bond) {lean="none: it is the same row or nothing, used for one atom in the middle"}
If the row of an orbital of the metal does not occur among the combinations of the ligands, then this orbital takes no part in these bonds. It keeps its energy, as far as these clouds decide it.
:::

This is @prop:cmb-same-row once more, and it is proved there. But look at it with your eyes too. Put $xy$ into the middle. The ball on the $x$ axis stands between a plus lobe and a minus lobe. It meets as much of the one as of the other. The mirror $xz$ shows it: it holds the ball and exchanges the lobes. And the balls on $z$ look at the place where the four lobes meet, and nothing is there.

::: figure fig:oct-nobody {fig=f7-11-nobody-for-t2g width=1 interactive=nobody-for-t2g}
The d orbital $xy$ among the six balls. Each ball in its plane meets one lobe of each sign, and the two parts cancel.
:::

Now you can draw the diagram. The rule is the one of water: lines go only between equal names (@sec:cmb-water).

::: figure fig:oct-diagram {fig=f7-11-octahedron-diagram-by-rows width=1}
The levels of a metal with six σ ligands. At the left the orbitals of the metal, at the right the combinations of the ligands. The names follow from symmetry. The heights are a sketch.
:::

The six electron pairs of the ligands go into the six levels at the bottom: $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ and $\mathrm{e_g}$. Each is a combination of the ligands that a partner on the metal has pushed down. The partner itself goes up. So the d orbitals $z^2$ and $x^2 - y^2$ are now the upper partners of a bond, and $xy$, $xz$ and $yz$ have stayed where they were. That is the reason for the order. *The two lie above the three, because they meet the ligands.*

This answers the question that I2 left open (@sec:cfs-why-it-works). There point charges pushed the two up. Here you see that no charge is needed: the overlap does it.

## Nine places {#sec:oct-nine}

Count the levels up to $\mathrm{t_{2g}}$. Six of them hold bonds, and three belong to the metal. This is nine places for 18 electrons.

::: figure fig:oct-nine-pairs {fig=f7-11-nine-pairs width=1}
Nine places: six for the bonds and three for the electrons of the metal.
:::

If the next level lies high, a complex with 18 electrons has all low places full and all high places empty. Many compounds of metals with carbon monoxide count to 18. But it is no law. The same book that lists the good cases names three compounds with 17, 19 and 20 electrons [@libretextssaitocarbonyls2024]. If the ligands push only a little, the upper pair lies low and may hold electrons too. A nickel ion with six water molecules has eight d electrons, two of them in the upper pair (@sec:cfs-sorted).

::: example ex:oct-sf6-without-d (Six bonds and four partners)
In sulfur hexafluoride, $\ce{SF6}$, six fluorine atoms stand round one sulfur atom. All six bonds are equal. Six bonds hold twelve electrons. Must sulfur use d orbitals?

*The six pairs* have the rows $\mathrm{a_{1g}}$, $\mathrm{t_{1u}}$ and $\mathrm{e_g}$. Sulfur has 3s for the first and 3p for the three of the second. For $\mathrm{e_g}$ it has nothing in its outer shell, unless a d orbital helps.

*Leave the d orbitals out.* Then the pair $\mathrm{e_g}$ stays on the fluorine atoms, and nothing pushes it down. Four combinations hold six bonds together. All six bonds are still equal, because the octahedron asks for it.

*What does the table decide?* It says that a small share of d *may* mix into $\mathrm{e_g}$ and that s and p may not. It does not say how large the share is. A computation must do this, and P1 tells what one found (@sec:lew-too-many).
:::

::: figure fig:oct-check-partner {fig=f7-11-check-who-has-a-partner width=0.85}
For the check: the seven f orbitals in an octahedron, sorted by rows, and the combinations of six ligands.
:::

::: check chk:oct-partners
1. The seven f orbitals are $\mathrm{a_{2u}} + \mathrm{t_{1u}} + \mathrm{t_{2u}}$ in an octahedron (@fig:oct-check-partner). Which of them can meet six σ ligands?
2. Which move shows at once that a ball on the $z$ axis cannot meet $yz$?
3. Why does no line go from the p orbitals of the metal to the d orbitals of the same metal?
4. Multiply the pattern of $z^2$ with the pattern of $\mathrm p_z$, place by place, and add. What comes out, and why had it to be so?
:::
