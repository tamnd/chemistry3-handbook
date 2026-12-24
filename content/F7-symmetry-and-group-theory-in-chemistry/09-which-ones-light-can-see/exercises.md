---
title: Exercises
---

The rows of infrared and of Raman light are in the table of @sec:see-table. In $\mathrm{C_{2v}}$ the rows are $\mathrm{A_1}$ (1, 1, 1, 1), $\mathrm{A_2}$ (1, 1, −1, −1), $\mathrm{B_1}$ (1, −1, 1, −1) and $\mathrm{B_2}$ (1, −1, −1, 1), in the order $E$, $C_2$, $\sigma(xz)$, $\sigma(yz)$. All of the problems are on paper.

## First steps

::: exercise exr:see-four-gases {level=1 kind=context}
A camera for infrared light looks for gas that leaks out of a pipe. It sees a gas only if the gas takes infrared light.

(a) The pipe can hold oxygen $\ce{O2}$, hydrogen chloride $\ce{HCl}$, dinitrogen oxide $\ce{N2O}$ or carbon monoxide $\ce{CO}$. For which of them is the camera blind?

(b) In $\ce{N2O}$ the three atoms stand on a line in the order N, N, O. Has the molecule a centre? How many infrared bands do you expect?

(c) Somebody wants a camera that sees oxygen, and asks for a more sensitive one. What do you say?
:::

::: exercise exr:see-rows-by-moves {level=1 kind=computation}
In the table of @sec:see-table the rows of $x$, $y$ and $z$ in $\mathrm{D_{3h}}$ are $\mathrm{E'}$ and $\mathrm{A_2''}$. Find them yourself. The axis of order 3 is $z$. Take one move of each class: $E$, the turn $C_3$ about $z$, the half turn $C_2$ about $x$, the mirror $\sigma_\mathrm{h}$ in the plane $xy$, $S_3$, and the mirror $\sigma_\mathrm{v}$ in the plane $xz$.

(a) What does each move do with $z$? Write the six characters.

(b) What does each move do with the pair $x$, $y$? Write the six characters of the pair.

(c) Multiply the two lists place by place. This is the row of the pair $xz$, $yz$. Is it in the infrared column or in the Raman column of the table?
:::

::: exercise exr:see-rectangle {level=1 kind=computation views=true}
A flat plate goes from $-a$ to $a$ along $x$ and from $-b$ to $b$ along $y$. On it lies the pattern $x^2 - y^2$.

(a) Take a square plate, $a = b = 1$. Draw the pattern as you see it from above, with a plus or a minus in each region. Then draw it as you see it from the side, looking along $y$: the height of the pattern over the line $y = 0$.

(b) Which move of the square finds the partners? Does the rectangle with $a = 2$, $b = 1$ have this move?

(c) Compute the integral over the plate for any $a$ and $b$. When is it zero?

(d) Is the integral over $xy$ zero for the rectangle too? Name the move.
:::

::: exercise exr:see-three-factors {level=1 kind=computation}
Each line has a start, a push and an end, for a molecule with the group $\mathrm{C_{2v}}$. In this group $z$ is $\mathrm{A_1}$, $x$ is $\mathrm{B_1}$ and $y$ is $\mathrm{B_2}$.

| | Start | Push | End |
| --- | --- | --- | --- |
| 1 | $\mathrm{A_1}$ | $z$ | $\mathrm{A_1}$ |
| 2 | $\mathrm{A_1}$ | $x$ | $\mathrm{B_2}$ |
| 3 | $\mathrm{B_2}$ | $y$ | $\mathrm{A_1}$ |
| 4 | $\mathrm{B_1}$ | $y$ | $\mathrm{A_2}$ |
| 5 | $\mathrm{A_2}$ | $z$ | $\mathrm{B_1}$ |

: Five steps that light could make.

(a) Which of the five integrals must be zero?

(b) A molecule starts in the row $\mathrm{A_2}$. To which row can it go with light along $x$, along $y$ and along $z$?

(c) Is there a row that no light reaches from the start $\mathrm{A_2}$?
:::

::: exercise exr:see-bf3-or-ammonia {level=1 kind=data}
An unknown gas has molecules of the form $\ce{XY3}$. Its infrared bands lie at 344, 487, 860 and 892 cm⁻¹. The liquid shows lines in Raman light at 486, 840 and 890 cm⁻¹ [@shimanouchi1972].

(a) If the molecule were flat like $\ce{BF3}$, with $\mathrm{A_1'} + \mathrm{A_2''} + 2\mathrm{E'}$, how many infrared bands could it have at most? How many if it were a pyramid like ammonia, with $2\mathrm{A_1} + 2\mathrm{E}$?

(b) Which shape is refuted? By which observation?

(c) One line is missing in the Raman light. Does this speak against the pyramid?

(d) Another gas $\ce{XY3}$ shows three infrared bands. Is it flat?
:::

## With more thought

::: exercise exr:see-xef4 {level=2 kind=data}
Xenon tetrafluoride, $\ce{XeF4}$, is flat and square, with the group $\mathrm{D_{4h}}$. Its nine vibrations are $\mathrm{A_{1g}} + \mathrm{B_{1g}} + \mathrm{B_{2g}} + \mathrm{A_{2u}} + \mathrm{B_{2u}} + 2\mathrm{E_u}$. A database gives them these places: 554, 524 and 218 cm⁻¹ for the rows with g, 291 and 586 and 161 for $\mathrm{A_{2u}}$ and the two $\mathrm{E_u}$, and 216 for $\mathrm{B_{2u}}$ [@cccbdbfundamentals2022].

(a) How many bands do you expect in the infrared, in Raman light, in both, and in neither? Which wavenumbers are they?

(b) Suppose that the molecule were a low pyramid with a square base and the xenon atom at the top. Then it would have the group $\mathrm{C_{4v}}$ and the vibrations $2\mathrm{A_1} + 2\mathrm{B_1} + \mathrm{B_2} + 2\mathrm{E}$. Give the same four numbers.

(c) Suppose that it were a tetrahedron like methane. Give them again.

(d) You have an infrared spectrum and a Raman spectrum of the gas, and they fit your answer to (a). Which of the two other shapes is refuted by the count, without any wavenumber, and which one is only made hard to believe?
:::

::: exercise exr:see-dichloroethene {level=2 kind=data}
Go back to the two substances of @fig:see-centre-check. Both are $\ce{C2H2Cl2}$ with a double bond between the carbon atoms and one chlorine atom on each carbon atom. *Trans* has the group $\mathrm{C_{2h}}$ and the vibrations $5\mathrm{A_g} + \mathrm{B_g} + 2\mathrm{A_u} + 4\mathrm{B_u}$. *Cis* has $\mathrm{C_{2v}}$ and $5\mathrm{A_1} + 2\mathrm{A_2} + \mathrm{B_1} + 4\mathrm{B_2}$.

(a) Check that both have the right number of vibrations.

(b) How many places can each show at most in the infrared, in Raman light, and in both?

(c) Count the places of A and of B in the figure. Which molecule showed all that it was allowed to show?

(d) There is a third form, with both chlorine atoms on the *same* carbon atom. It has the group $\mathrm{C_{2v}}$ and $5\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 4\mathrm{B_2}$. Could you tell it from the cis form by counting?
:::

::: exercise exr:see-fac-mer {level=2 kind=computation}
In $\ce{M(CO)3L3}$ three molecules of carbon monoxide sit at three of the six corners around the metal M. In the form *fac* any two of them are neighbours, and the group is $\mathrm{C_{3v}}$. In the form *mer* two of them stand opposite each other, the third one stands between them, and the group is $\mathrm{C_{2v}}$.

(a) Put an arrow on each bond of carbon monoxide. For fac, how many arrows stay under $E$, $C_3$ and $\sigma_\mathrm{v}$? Take the three characters apart. (The rows of $\mathrm{C_{3v}}$ are $\mathrm{A_1}$: 1, 1, 1; $\mathrm{A_2}$: 1, 1, −1; $\mathrm{E}$: 2, −1, 0, with 1, 2 and 3 moves in the classes.)

(b) Do the same for mer. The third bond lies on the axis $z$, and the two others lie along $y$.

(c) How many infrared bands do you expect for each form?

(d) A spectrum has two bands. Write the sentence for your notebook.
:::

::: exercise exr:see-ten-kilometres {level=2 kind=estimation}
Heat light goes straight up from the ground. How much carbon dioxide does it meet?

(a) A cubic metre of air near the ground has about $2.5 \times 10^{25}$ molecules. In a million molecules of dry air 425 are carbon dioxide. How many molecules of carbon dioxide are in a column that is 10 km high and stands on one square metre, if the air is as dense everywhere as at the ground?

(b) Think of all this carbon dioxide as a layer by itself, with the same number of molecules in a cubic metre as air has at the ground. How thick is the layer?

(c) Is your result for (b) too large or too small for the real air?

(d) Do the same as in (b) for nitrogen, which is 78 % of the air. Why does a layer of this thickness not matter to the light?
:::

::: exercise exr:see-overtone-of-a-pair {level=2 kind=derivation}
Ammonia has the group $\mathrm{C_{3v}}$, with the rows of @exr:see-fac-mer. Two of its vibrations form a pair of the row $\mathrm{E}$. Call the amounts of the two patterns $q_1$ and $q_2$. Under a move they mix like $x$ and $y$.

(a) Multiply the characters of $\mathrm{E}$ with themselves, and take the product apart. Is the first row in it? How often?

(b) Show with the turn by an angle $\theta$, $q_1' = q_1\cos\theta - q_2\sin\theta$ and $q_2' = q_1\sin\theta + q_2\cos\theta$, that $q_1^2 + q_2^2$ does not change. What does a mirror $q_1' = q_1$, $q_2' = -q_2$ do with it?

(c) Can a double step of this pair take infrared light?

(d) Show for *any* row with whole or decimal characters $\chi(R)$ that the product with itself contains the first row. Use only that a sum of squares is not zero.
:::

::: exercise exr:see-ethene-two-lights {level=2 kind=data views=true}
Ethene, $\ce{C2H4}$, is flat and has a centre. The places of its bands are in the figure [@shimanouchi1972].

::: figure fig:see-ethene {fig=f7-09-problem-ethene-two-lights width=1}
Ethene: the places in the infrared above, those in Raman light below, and the molecule seen from two sides.
:::

(a) How many vibrations has ethene? How many places do you see? What do you say about the missing one?

(b) Two of the Raman places lie within 10 cm⁻¹ of an infrared one. Somebody says: "So ethene has no centre." Find two reasons why this is not convincing.

(c) The missing vibration is a twist: the two hydrogen atoms at one end turn one way about the line C-C, and the two at the other end turn the other way. Draw it twice: as you see it along the line C-C, with the near end in front, and as you see it from above, looking down on the flat molecule. Use a dot for "toward me" and a cross for "away from me".

(d) In your second drawing, do the inversion. Is the twist a row with g or with u? Why can it not take infrared light all the same? Use the half turn about the line C-C, and call this line $z$.
:::

::: exercise exr:see-which-statement {level=2 kind=context}
Which of these sentences are true? Correct the wrong ones with as few new words as possible.

(a) "The symmetric stretch of a molecule never shows in the infrared."

(b) "In a molecule with a centre, each vibration shows in one of the two lights."

(c) "Each vibration of water is allowed in both lights, because in $\mathrm{C_{2v}}$ the rows of $x$, $y$ and $z$ are all among the rows of the squares and products, and water has no vibration of the row $\mathrm{A_2}$."

(d) "I see no band at 700 cm⁻¹, so the molecule has no vibration there."

(e) "Two bands of the same strength in the infrared have the same row."
:::

## Harder

::: exercise exr:see-benzene-silent {level=3 kind=data}
Benzene has the group $\mathrm{D_{6h}}$ and the vibrations
$$ 2\mathrm{A_{1g}} + \mathrm{A_{2g}} + 2\mathrm{B_{2g}} + \mathrm{E_{1g}} + 4\mathrm{E_{2g}} + \mathrm{A_{2u}} + 2\mathrm{B_{1u}} + 2\mathrm{B_{2u}} + 3\mathrm{E_{1u}} + 2\mathrm{E_{2u}} . $$
In this group $z$ is $\mathrm{A_{2u}}$, and $x$, $y$ are $\mathrm{E_{1u}}$. The squares and products are $\mathrm{A_{1g}}$, $\mathrm{E_{1g}}$ and $\mathrm{E_{2g}}$.

(a) How many vibrations are these, and at how many places?

(b) How many places can show in the infrared, how many in Raman light, how many in both, and how many are silent?

(c) Think of two ways to see a silent vibration of benzene with one of the two lights.

(d) Somebody replaces one hydrogen atom of benzene with the heavy one, deuterium. The springs stay the same. Which moves are left? In the new group $\mathrm{C_{2v}}$, with the axis through the changed corner, the 30 vibrations are $11\mathrm{A_1} + 3\mathrm{A_2} + 6\mathrm{B_1} + 10\mathrm{B_2}$. How many can now take infrared light? Do you expect 27 strong bands?
:::

::: hint exr:see-benzene-silent
Count each $\mathrm{E}$ as two vibrations and as one place. For (c) and (d), ask what happens to a forbidden band when the molecule loses moves.
:::

::: exercise exr:see-same-count {level=3 kind=computation}
A compound $\ce{MA2B2}$ could be a tetrahedron, or flat with the two atoms A side by side (cis), or flat with the two atoms A opposite (trans). The vibrations are:

| Shape | Group | Vibrations |
| ---------------- | ------ | ---------------- |
| tetrahedron | $\mathrm{C_{2v}}$ | $4\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 2\mathrm{B_2}$ |
| flat, cis | $\mathrm{C_{2v}}$ | $4\mathrm{A_1} + \mathrm{A_2} + \mathrm{B_1} + 3\mathrm{B_2}$ |
| flat, trans | $\mathrm{D_{2h}}$ | $2\mathrm{A_g} + \mathrm{B_{1g}} + 2\mathrm{B_{1u}} + 2\mathrm{B_{2u}} + 2\mathrm{B_{3u}}$ |

: Three shapes of one formula.

(a) How many infrared bands, Raman lines and common places does each shape allow?

(b) Which two shapes can the count never tell apart? Does it help to count only the stretches of the bonds M-A?

(c) Think of a way to decide between these two that has nothing to do with light. How many *different* substances $\ce{MA2B2}$ can there be if the shape is a tetrahedron, and how many if it is flat?
:::

::: hint exr:see-same-count
For (c), put the two atoms A at two corners of a square in all possible ways, and then at two corners of a tetrahedron. Count only the forms that no turning makes equal.
:::

::: exercise exr:see-atom-at-the-centre {level=3 kind=derivation}
An atom sits exactly at the centre of a molecule, like carbon in carbon dioxide.

(a) Let the arrow of this atom in some vibration be $\mathbf{u}$. What does the inversion make of the arrow, and where does the atom go? Show that $\mathbf{u} = 0$ in each vibration of a row with g.

(b) So does the atom at the centre move in any vibration that shows in Raman light?

(c) Somebody replaces the common carbon atom of carbon dioxide, with mass number 12, with the heavier one, 13. The springs stay the same. Say which of the three places of the molecule must stay and which will go down. Then compare with the table [@shimanouchi1972].

| Vibration | Row | With carbon-12 | With carbon-13 |
| ---------------------- | ------ | ---- | ---- |
| both bonds longer | g | 1333 | 1334 |
| bend | u | 667 | 649 |
| one longer, one shorter | u | 2349 | 2283 |

: Carbon dioxide with two kinds of carbon, in cm⁻¹.

(d) In sulfur hexafluoride the three arrows of the sulfur atom, along $x$, $y$ and $z$, have the row $\mathrm{T_{1u}}$. In how many of its six places does the sulfur atom move? Is it enough to say "it has a u"?
:::

::: hint exr:see-atom-at-the-centre
In a vibration of a row with g, the pattern after the inversion must be the *same* pattern. Look at the one place that the inversion does not exchange with another.
:::
