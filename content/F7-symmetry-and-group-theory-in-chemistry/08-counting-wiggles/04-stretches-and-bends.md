---
title: Stretches and bends
---

You can say that methane has nine vibrations at four places. In a book of tables you find 1306, 1534, 2917 and 3019 cm⁻¹. Which of them stretch the bonds, and which of them bend the angles? The count can answer this too, if you ask it about bonds in place of atoms.

## One arrow on each bond {#sec:wig-bonds}

Up to now you put three arrows on each atom. Now put *one* arrow on each bond, along the bond. It means "this bond gets longer". Do a move, and ask the old question: which arrow is at its place again? There is no angle to think of now. An arrow that stays on its bond gives 1, because "longer" stays "longer" under every move. One that goes to another bond gives 0.

::: figure fig:wig-bond-arrows {fig=f7-08-arrows-on-the-bonds width=1}
One arrow on each bond of water, ammonia and methane. The question is only which of them stay.
:::

::: proposition prop:wig-stretches (Stretches) {lean="none: a count of the bonds that a move leaves in their places"}
For the stretches of a molecule the character of a move is the number of bonds that stay in their places. The vibrations without the stretches are the bends:
$$ \Gamma_\mathrm{bend} = \Gamma_\mathrm{vib} - \Gamma_\mathrm{stretch} . $$
This holds when the bonds make no ring.
:::

The word "bend" is a little wide here. In ethene or in hydrogen peroxide one of these movements is a *twist*: one half of the molecule turns against the other one about a bond.

::: example ex:wig-methane (Methane: four stretches and five bends)
*All movements.* 5, 2, 1, 1, 3 atoms stay under $E$, $C_3$, $C_2$, $S_4$, $\sigma_\mathrm{d}$. So $\chi_{3N} = 15,\ 0,\ -1,\ -1,\ 3$, and $\Gamma_{3N} = \mathrm{A_1} + \mathrm{E} + \mathrm{T_1} + 3\mathrm{T_2}$. Travel is $\mathrm{T_2}$ and turning is $\mathrm{T_1}$. There stays
$$ \Gamma_\mathrm{vib} = \mathrm{A_1} + \mathrm{E} + 2\mathrm{T_2}, \qquad 1 + 2 + 2 \times 3 = 9 . $$

*Stretches.* Four bonds stay under $E$. A $C_3$ holds one. $C_2$ and $S_4$ go between them and hold none. A mirror $\sigma_\mathrm{d}$ holds two. The characters are 4, 1, 0, 0, 2, and
$$ \Gamma_\mathrm{stretch} = \mathrm{A_1} + \mathrm{T_2} . $$

*Bends:* $\Gamma_\mathrm{bend} = \mathrm{E} + \mathrm{T_2}$. These are five.

*Compare.* The database gives $\mathrm{A_1}$ at 2917 and $\mathrm{E}$ at 1534 cm⁻¹. These rows come once, so there is no doubt: the first is a stretch and the second a bend. The row $\mathrm{T_2}$ is there twice, at 3019 and 1306. The count says that one of them is mainly a stretch. Which one? For this you need the next paragraph.
:::

It costs more to stretch a bond than to bend an angle by a similar way. This is chemistry and not symmetry, and you know it from the springs of Volume F1. For bonds to hydrogen the gap is wide. The stretches lie near 3000 cm⁻¹ and above, and the bends below 1700. In @fig:wig-where the two groups stand apart like two villages with fields between them.

::: figure fig:wig-where {fig=f7-08-where-bands-lie width=1}
Measured places for water, ammonia and methane. Dark marks are stretches, light marks are bends. The number of marks and their rows come from the count. Where they stand comes from the instrument.
:::

::: figure fig:wig-stretch-table {fig=f7-08-stretches-counted width=1}
The stretches of five molecules, from the bonds that stay. The classes of $\mathrm{D_{4h}}$ stand in the order $E$, $2C_4$, $C_2$, $2C_2'$, $2C_2''$, $i$, $2S_4$, $\sigma_\mathrm{h}$, $2\sigma_\mathrm{v}$, $2\sigma_\mathrm{d}$, and those of $\mathrm{O_h}$ in the order of @sec:wig-sf6.
:::

Do not carry the two villages over to all molecules. In sulfur hexafluoride all six places lie below 1000 cm⁻¹, because fluorine is heavy and hydrogen is light. The highest bend is at 616 and the lowest stretch at 642. The count still tells you the rows. The gap is no longer there to help you.

## Six angles, but five ways to bend {#sec:wig-too-many}

Now to the surprise. Methane has four bonds. Between four bonds there are six angles, one for each pair. Four and six are ten. But there are nine vibrations. Which number is wrong?

None of them. Try to open all six angles at the same time. You cannot. If you pull two hydrogen atoms apart, they come nearer to the others. The best place for four bonds around a point is the tetrahedron, and there all six angles are 109.5°. Nobody can give all six even one degree more.

::: figure fig:wig-six-angles {fig=f7-08-six-angles-five-bends width=1 interactive=six-angles-five-bends}
Methane with its six angles. When five of them are given, the sixth has no choice.
:::

You can see the reason in one line. Give each bond an arrow of length 1, from the middle outward. The sum of the four arrows is some arrow, and the square of its length is not below zero:
$$ (\mathbf{e}_1 + \mathbf{e}_2 + \mathbf{e}_3 + \mathbf{e}_4)^2 = 4 + 2\,(\cos\theta_{12} + \cos\theta_{13} + \dots + \cos\theta_{34}) \ge 0 . $$ {#eq:wig-six-cosines}
So the six cosines together are never below −2. In the tetrahedron each of them is $-\tfrac13$, and the sum is exactly −2. It stands at the lowest value there is. If all six angles opened, each cosine would go down and the sum with them. It cannot.

::: example ex:wig-six-angles (Six angles in the table)
*Set it up.* Take the six angles as six things and ask which of them stay. An angle stays when its two bonds stay, or when they only change places with each other. Under $E$ all six stay, under $C_3$ none, under $C_2$ two, under $S_4$ none, under $\sigma_\mathrm{d}$ two. The characters are 6, 0, 2, 0, 2.

*The rows:* $\mathrm{A_1} + \mathrm{E} + \mathrm{T_2}$, which makes six.

*Compare with the bends* of @ex:wig-methane, $\mathrm{E} + \mathrm{T_2}$. There is one $\mathrm{A_1}$ too many. It is the pattern in which nothing changes under any move, so all six angles open by the same amount. This is the one that does not exist.
:::

::: proposition prop:wig-one-angle-too-many (An angle too many) {lean="none: a sum of unit arrows, or of three angles in a plane"}
This holds for three bonds in one plane, and for four bonds that point to the corners of a tetrahedron. All angles at the atom cannot open together, so one combination of them is no vibration. Take one first row out of the rows of the angles.
:::

Do not use this box for five or six bonds. The twelve right angles of sulfur hexafluoride have three combinations too many, not one. The safe way is always the one of @prop:wig-stretches: count all vibrations, take the stretches away, and keep what is left.

The same happens in a flat molecule, and there you see it without any arrow. The three angles of boron trifluoride always make 360° as long as the molecule stays flat. If two of them open by 3°, the third one must close by 6°. The three angles have the characters 3, 0, 1, 3, 0, 1, which is $\mathrm{A_1'} + \mathrm{E'}$, and the $\mathrm{A_1'}$ is a pattern that no molecule can do. So boron trifluoride has two bends in its plane. The third bend goes out of the plane: the boron atom goes up and the fluorine atoms go down.

::: figure fig:wig-bends-bf3 {fig=f7-08-bends-of-bf3 width=1 interactive=bends-of-bf3}
The three bends of boron trifluoride, two in the plane and one out of it.
:::

What about ammonia, with its three bonds and three angles? Three and three are six, and there are six vibrations. All is well here. The three angles *can* open together, because the molecule is a flat umbrella. When all three angles grow, the umbrella opens. So always ask the question before you take something away. And this settles the test of our first page. "Bonds and angles" gave the right *number* of vibrations for ammonia, by luck. But it said nothing of the pairs.

::: figure fig:wig-stretch-or-bend {fig=f7-08-check-stretch-or-bend width=1}
For the check: the ruler of methane with two of its four places, both in the row $\mathrm{T_2}$.
:::

::: check chk:wig-stretches
1. In @fig:wig-stretch-or-bend, which mark is the stretch? What helped you, symmetry or something else?
2. Count the stretches of boron trifluoride. How many bonds stay under $C_2$?
3. Water has one angle. Why is there no angle too many?
4. A stretch can never have the character −1 for a single bond that stays. Why?
:::
