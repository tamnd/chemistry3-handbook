---
title: Four bonds and two levels
---

Now methane. Its four hydrogen atoms stand at four corners of a cube, and its box $\mathrm{T_d}$ has 24 moves.

## Why one and three {#sec:cmb-one-and-three}

Count how many of the four clouds stay in place: 4 for $E$, 1 for a turn by 120°, 0 for a half turn, 0 for $S_4$, and 2 for a mirror. Take the list 4, 1, 0, 0, 2 apart with the table of the tetrahedron (@ex:apt-table-of-td), and you get $\mathrm{A_1} + \mathrm{T_2}$.

One and three. Could it be another way? If you count only directions, $4 = 2 + 2$ and $4 = 1 + 1 + 2$ would be possible too. The half turns forbid it. Each of them moves all four atoms, so its character is 0. But the row $\mathrm{E}$ has a 2 there, and the rows $\mathrm{A_1}$ and $\mathrm{A_2}$ have a 1. Neither 2 + 2 nor 1 + 1 + 2 gives zero. Only a row with a −1 can help, and such a row has three directions.

::: example ex:cmb-methane-four (Four atoms on a cube)
Put the atoms at (1, 1, 1), (1, −1, −1), (−1, 1, −1) and (−1, −1, 1), as in Chapter 1. Which combinations belong to $\mathrm{T_2}$?

*Start from the first atom.* The sum over all 24 moves gives $(3, -1, -1, -1)$, up to a factor. This is right, but it has no direction that you know.

*Take a shortcut.* The carbon atom has 2p clouds that behave as $x$, $y$ and $z$, and they belong to $\mathrm{T_2}$. So give each hydrogen atom the sign that $x$ has at its place: + + − −. With $y$ you get + − + −, and with $z$ you get + − − +. Together with + + + + these are four patterns. Any two of them stand at right angles: for the second and the third the sum is $1 - 1 - 1 + 1 = 0$.

*The check.* The sum of the three is (3, −1, −1, −1). The pattern that you got from the first atom is a mixture of the three.
:::

On the side of carbon, 2s is $\mathrm{a_1}$ and the three 2p are $\mathrm{t_2}$. So 2s meets only the pattern of four equal signs, and 2p along $x$ meets only + + − −. There are sixteen pairs of one orbital of carbon with one of hydrogen, and after sorting only four of them count. Three of the four have the same size, because they belong to one row.

::: figure fig:cmb-methane-one-three {fig=f7-10-methane-one-and-three width=1 interactive=methane-one-and-three}
The four filled orbitals of methane: one $\mathrm{a_1}$ and three $\mathrm{t_2}$. In each of the three, two hydrogen atoms have plus and two have minus, as with the drummers.
:::

The eight electrons fill $2\mathrm{a_1}$ with two and $1\mathrm{t_2}$ with six. So there must be two prices, in the ratio 3 to 1 of electrons. The measured ones are 14.5 and 23.0 eV [@marie2024].

::: remark
P1 has 13.6 eV for the six electrons, and here it is 14.5 eV. The signal of these electrons is broad. The first of them leave at 12.6 eV [@linstrom2026], and the signal reaches past 14.5 eV. One number for so broad a signal is a choice, and two tables have chosen differently. A computation that holds the nuclei still gives 14.4 eV [@marie2024]. For the count of the levels this makes no difference.
:::

## Where are the four equal bonds? {#sec:cmb-where-are-bonds}

None of the four orbitals looks like a bond. Each of them reaches over the whole molecule. And yet the four bonds are equal: a turn carries each into each other one. Where are they?

They are in the sum. Take a half of each of the four orbitals and add them with the signs of the first atom, + + + +. At the first hydrogen atom all four agree. At the other three, two agree and two disagree. What comes out is a cloud between carbon and the first hydrogen atom. With the signs of the second atom, + + − −, you get the second bond, and so on.

::: figure fig:cmb-four-from-one-three {fig=f7-10-four-bonds-from-one-and-three width=1 interactive=four-bonds-from-one-and-three}
The same electrons twice. Above, one and three orbitals over the whole molecule. Below, four bonds, each of them half the sum of the four with the signs of one atom.
:::

::: proposition prop:cmb-two-pictures (Two pictures of one cloud) {lean="none: the sum of squares does not change under a turn, proved on the page"}
Let some orbitals each hold two electrons. Mix them by numbers that keep right angles and lengths. The orbitals change. The cloud of all electrons does not change at any place.
:::

::: derivation der:cmb-two-pictures (Why the cloud does not change) {lean="none: one line about the length of an arrow"}
Choose one place in space. The four orbitals have four heights there, $a$, $b$, $c$ and $d$. The cloud at this place is $2\,(a^2 + b^2 + c^2 + d^2)$. Think of the four heights as an arrow in a space with four directions. Then the cloud is twice its squared length. A mixture that keeps right angles and lengths is a turn or a mirror in this space. It gives the arrow other numbers, and it leaves its length as it was. This holds at each place.
:::

P1 did this with four numbers (@sec:mixing-for-directions). Here you see why it cannot fail. *You also see when it fails:* all orbitals of the mixture must hold the same number of electrons. If one of them holds one electron and the others two, the sum has unequal weights and is no longer a length.

This is the end of the contradiction. A bond is a question about the cloud of all eight electrons, and there you may cut as you like. The price of *one* electron is another question. When one electron leaves, the four orbitals no longer hold equal numbers, and the free choice is gone. The electron leaves from a level, and a level must do what the molecule does: each move carries it into itself. A single bond is carried to another bond. So a single bond is not a level.

::: figure fig:cmb-two-true-pictures {fig=f7-10-two-true-pictures width=1}
Two pictures and their questions. Lengths, angles and one bond at a time go to the left. Prices of electrons go to the right.
:::

::: misconception mis:cmb-hybrid-measured (The hybrid orbitals are what is measured)
**The idea:** The carbon atom of methane has four equal sp³ orbitals. This is why the four bonds are equal, and an instrument can see them.

**What is true:** The place of the atoms was measured, and so were the prices of the electrons. The places do not tell how the cloud is cut, and the prices show one and three (@sec:cmb-where-are-bonds). The four hybrids are a good way to cut a full cloud. They say nothing about one electron that leaves. P1 tells of a study in which some of 167 future teachers had wrong ideas about hybrids [@nakiboglu2003]. We read only its summary.
:::

::: figure fig:cmb-error-hybrid {fig=f7-10-error-hybrid-is-a-thing width=0.95}
What a lamp would show if each electron sat in one of four equal and separate hybrids, and what it does show. The two places are measured, the shape and the height of the curves are drawn.
:::

::: check chk:cmb-methane
1. Tetrafluoromethane has the shape of methane. Into which rows do its four bonds fall apart? How many of these eight electrons are in each level?
2. Why can the two levels of methane not hold four electrons each?
3. In water, one lone pair costs 12.6 eV and the other one 14.8 eV. How can P1 draw two equal lone pairs?
4. You mix a full orbital with an empty one. Does the cloud stay the same?
:::
