---
title: Springs and Masses
---

What must you know about a molecule to foretell its dances? How stiff each spring is, and how heavy each atom is. Nothing else. In this section these two things get a table each, and the dances come out.

## One bond pulls on the other {#sec:nmd-coupling}

Take two equal balls. Each hangs on its own spring, and a weak spring joins the two. Somebody pulls the left ball and lets it go. At first only the left one swings. But it pulls on the weak spring with each swing, and the right ball begins to move. After some time the left ball stands still, and the right one has all the energy. Then it all goes back (@fig:nmd-two-masses).

::: figure fig:nmd-two-masses {fig=p5-06-two-hanging-masses width=1}
Two equal balls with a weak spring between them. The energy goes from one to the other and back. The curves are calculated for a coupling that is much weaker than the one in water.
:::

::: definition def:nmd-coupling (Vibrational coupling) {lean="none: a definition"}
Two motions have a **vibrational coupling** when a displacement of one of them changes the force on the other.
:::

In a molecule there are two ways to be coupled. The first one needs no extra spring. The two O-H bonds of water share the oxygen atom. When the left bond gets longer, the oxygen moves a little to the left, and this changes the right bond as well. The second way goes through the electrons. When one bond is stretched, the electrons arrange themselves anew, and the other bond becomes a little stronger or weaker.

How fast does the energy change its place in water? The two dances of the stretching are 99 cm⁻¹ apart. A bond that has been pulled is a sum of these two dances. After a time $1/(2c\,\Delta\tilde\nu)$ one of them is half a swing ahead, and the sum stands in the other bond:
$$ t = \frac{1}{2 \cdot (\qty{2.998}{} \times 10^{10}\ \text{cm/s}) \cdot \qty{99.14}{}\ \text{cm}^{-1}} = \qty{1.68}{} \times 10^{-13}\ \text{s} = 168\ \text{fs}. $$
One swing takes 9 fs. So the left bond gives its energy to the right one within 19 swings.

## Two tables {#sec:nmd-tables}

Look at three atoms in a row, as in carbon dioxide, and let them move only along the row. Atom 1 is moved by $u_1$, atom 2 by $u_2$, atom 3 by $u_3$. How large is the force on each of them?

If the whole molecule moves by the same amount, nothing is stretched, and no force acts. If only atom 1 moves out by 1, its bond pulls it back, and the same bond pulls atom 2 after it. So each displacement gives a force on each atom. For three atoms these are nine numbers. We write them in the *table of springs* $\mathbf F$. The row says which atom feels the force, and the column says which atom has moved.

The *table of masses* $\mathbf M$ is simple. It has the masses on its diagonal and zero everywhere else (@fig:nmd-tables).

::: figure fig:nmd-tables {fig=p5-06-springs-table-masses-table width=1}
The two tables for carbon dioxide along its row. $k$ is the spring of a bond, and $k_{12}$ says how much one bond feels the other. Each row of the left table has the sum zero.
:::

Now ask for a dance. In a dance each atom swings with the same $\omega$. So the force on atom $i$ must be $-\omega^2 m_i u_i$. This is Newton's law for something that swings. The table of springs says what the force *is*, and the table of masses says what it *must be*. Both agree only for special motions.

::: law law:nmd-secular (Springs against masses) {evidence=lab:nmd-foretell-light-water lean="none: Newton's law for small displacements; the algebra is in F1"}
The dances $\mathbf u$ of a molecule and their frequencies $\omega$ are the solutions of
$$ \mathbf F\,\mathbf u = \omega^2\,\mathbf M\,\mathbf u, \qquad \text{so}\qquad \det(\mathbf F - \omega^2\mathbf M) = 0. $$ {#eq:nmd-secular}
$\mathbf F$ is the table of the springs and $\mathbf M$ the table of the masses.

*Limits:* the displacements are small, so each spring pulls in proportion to its stretching.

*Evidence:* three springs from three lines foretell six other lines within 1.4 percent (@lab:nmd-foretell-light-water).
:::

In words: find the motions for which the springs give each atom just the force that it needs for one common beat. There are as many solutions as there are columns. Some have $\omega = 0$. In these the molecule only moves away or turns, and no spring is stretched.

In F1 you divided by the roots of the masses first. Then one matrix is left, and its eigenvalues are $\omega^2$ (@der:eig-co2). This is the same thing. Here we keep two tables, because in the next section we change one of them and leave the other as it is.

To get a wavenumber in cm⁻¹ from springs in N/m and masses in u, use one number for all molecules:
$$ \tilde\nu = \qty{130.28}{}\ \text{cm}^{-1} \cdot \sqrt{\lambda}, \qquad \lambda = \omega^2 \ \text{in (N/m)/u}. $$ {#eq:nmd-units}

## Let a computer do the last step {#sec:nmd-computer}

For three atoms in a row you can solve the equation by hand. For water it takes a page, and for a molecule with ten atoms nobody does it. A computer needs six lines:

```python
import numpy as np
F = np.array([[1551, -1418, -133], [-1418, 2836, -1418], [-133, -1418, 1551]])
M = np.diag([15.995, 12.000, 15.995])
squares = np.linalg.eigvals(np.linalg.inv(M) @ F)
print(130.279 * np.sqrt(np.sort(abs(squares))))
```

It prints 0.0, 1336.8 and 2348.6. The first number is the molecule that moves away. The second and the third are the two stretching dances of carbon dioxide. Where do the numbers in the table come from? From the next example.

::: example ex:nmd-carbon-dioxide (One spring is not enough)
Carbon dioxide has two equal bonds. In step they give 1337 cm⁻¹, and against each other 2349 cm⁻¹ [@nistco2vib2026]. (The first number is the middle of a pair of lines. Why it is a pair, you will see in @sec:nmd-fermi.) Can *one* spring for each bond explain both numbers?

A guess first. In which of the two dances does the carbon atom move, and what does this do to the frequency?

The sum. The two dances are known from their shape.
$$ \text{in step:}\ \ \lambda = \frac{k + k_{12}}{m_\ce{O}}, \qquad \text{against each other:}\ \ \lambda = (k - k_{12})\left(\frac1{m_\ce{O}} + \frac2{m_\ce{C}}\right). $$ {#eq:nmd-co2}
Set $k_{12} = 0$ first. Then the spring falls out of the ratio:
$$ \frac{\tilde\nu_\text{against}}{\tilde\nu_\text{in step}} = \sqrt{1 + \frac{2m_\ce{O}}{m_\ce{C}}} = \sqrt{1 + \frac{2 \cdot \qty{15.995}{}}{\qty{12.000}{}}} = \qty{1.915}{} . $$
The measured ratio is $2349/1337 = 1.757$. *No* spring can repair this. The model is too simple.

Now let the bonds feel each other. The first line gives $k + k_{12} = 1684$ N/m, and the second gives $k - k_{12} = 1419$ N/m. So $k = 1551$ N/m and $k_{12} = 133$ N/m.

*Look back.* What does the plus sign of $k_{12}$ say? When one bond gets longer, the other one wants to become shorter. Is this true? Take one oxygen atom away completely. On paper, carbon monoxide is left. This gas kills, and nobody can see or smell it, so a detector belongs in each home that burns something [@epaco2026]. On this page it is only a length. Its bond is 112.8 pm long. In carbon dioxide it is 116.2 pm [@nistgeometry2022]. The sign is right.
:::

::: figure fig:nmd-with-and-without {fig=p5-06-co2-with-and-without width=1}
The two stretching dances of carbon dioxide. The upper two rows are calculated without a coupling. The third row has the coupling, and the lowest row is measured.
:::

Do not be too proud of the third row. Two springs were made from two lines, so they *must* give these two lines. A model shows what it is worth only with a number that it has not seen. The next section does this.

## What a stronger middle spring does {#sec:nmd-stronger}

Go back to the two balls. In @fig:nmd-slide you make the middle spring stronger. The two dances move apart. But only one of them moves. When the balls swing in step, the middle spring always keeps its length, so it does nothing. When they swing against each other, it is stretched and pressed, and this dance becomes faster.

::: figure fig:nmd-slide {fig=p5-06-strength-of-the-coupling width=1 interactive=strength-of-the-coupling}
Two equal balls on equal springs. To the right the middle spring gets stronger. Without a middle spring both dances have one frequency. The curves are calculated. In the moving picture you choose the strength, pull out one ball and see both.
:::

This is the reason for the two lines of water. Two bonds that are equal and strangers to each other would have *one* line. The distance between the two lines tells you how much they feel each other.

::: figure fig:nmd-check-co2 {fig=p5-06-check-which-dance-is-lower width=1}
For the check: two dances of one molecule. The arrows are drawn thirty times too long.
:::

::: check chk:nmd-springs (Check yourself)
1. Which dance in @fig:nmd-check-co2 is lower, A or B? Give the reason with the word "carbon".
2. All springs of a molecule become twice as stiff. By what factor do its lines move?
3. Why must each row of the left table in @fig:nmd-tables have the sum zero?
4. A molecule has two equal bonds that sit far from each other. How many lines do you expect for their stretching?
:::
