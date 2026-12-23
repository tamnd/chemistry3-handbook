---
title: Keep only the cloud
---

Benzene has 42 electrons. The two chapters before this one needed all their pages for one electron and for two. Hückel's first step is brave: he looks at six of the 42 and at nothing else.

## The frame and the cloud {#sec:huc-frame-and-cloud}

In a flat molecule the electrons come in two sorts, and the plane of the molecule tells them apart.

The first sort lies *in* the plane, along the lines between the atoms. These pairs hold the carbon atoms and the hydrogen atoms in their places. Call them the *frame*. For benzene the frame takes 36 electrons, with the inner ones of the carbon atoms.

The other sort stands on the plane. Each carbon atom has one 2p function left, with one half above the plane and one half below, and the two halves have opposite signs. It brings one electron. These functions touch their neighbours at the side and mix. The books call this the π system, and you know its smallest case, the second bond of ethene (@fig:huc-frame-and-cloud).

::: figure fig:huc-frame-and-cloud {fig=q1-12-frame-and-cloud width=1}
Benzene taken apart. On the left the frame, which lies in the plane. In the middle the six functions that stand on it, one for each carbon atom. On the right the lowest cloud that they build. Blue and orange are the signs of the function and not charges.
:::

Why may you look at one sort without the other? The mirror helps. The plane of the molecule is a mirror. A function of the frame is the same on both sides of it, and a function of the cloud changes its sign. Now take the energy integral $H_{ab}$ between one of the first sort and one of the second. Whatever it collects above the plane, it loses below. The integral is zero, and so the two sorts never mix. This part is exact for a flat molecule.

The next part is not. The electrons of the cloud and those of the frame still push each other. Hückel puts this push into the two numbers that come now, and then he does not ask any more.

## Two letters {#sec:huc-two-letters}

Give each carbon atom $r$ its function $\phi_r$. An electron of the cloud has the function
$$ \psi = c_1\phi_1 + c_2\phi_2 + \ldots + c_N\phi_N, $$ {#eq:huc-sum}
where $N$ is the number of carbon atoms. In Chapter 7 you learned what to do next. You need all the energy integrals $H_{rs}$ and all the overlaps $S_{rs}$, and then you solve a matrix. For benzene this would be 21 integrals of each kind. The **Hückel method** replaces this work by a list with three lines.

1. All $H_{rr}$ are equal, since all the atoms are carbon atoms. Call this number $\alpha$.
2. If $r$ and $s$ are neighbours, $H_{rs}$ is $\beta$. If they are not, it is zero.
3. The overlaps $S_{rs}$ of different atoms are zero, also those of neighbours.

The third line is false. With simple functions for carbon and the distance of benzene the overlap of two neighbours is 0.25. In @sec:huc-what-is-left-out we put it back and look at what changes.

::: definition def:huc-resonance-integral (The two letters) {concept=resonance-integral lean="none: names of two numbers"}
$\alpha$ is the energy of an electron in the 2p function of one carbon atom of the molecule. $\beta$ is the energy integral between two neighbours, and it is called the **resonance integral**. Both are negative. F1 writes $E_0$ for $\alpha$.
:::

Do not be misled by the name: nothing swings here. $\beta$ says how much an electron gains when its function spreads over two neighbours. Take ethene, with two atoms. The matrix is
$$ \mathsf H = \begin{pmatrix} \alpha & \beta \\ \beta & \alpha \end{pmatrix}, $$
and its levels are $\alpha + \beta$ and $\alpha - \beta$. Since $\beta$ is negative, $\alpha + \beta$ is the *lower* one. Two electrons go there, and the cloud has the energy $2\alpha + 2\beta$. Without the coupling it would have $2\alpha$. So the second bond of ethene is worth $2\beta$ (@fig:huc-alpha-and-beta).

::: figure fig:huc-alpha-and-beta {fig=q1-12-alpha-and-beta width=1}
What one neighbour does. Two separate atoms have their electrons at $\alpha$. Side by side they have two levels, one lower by the size of $\beta$ and one higher by the same amount.
:::

How large is $\beta$ in kJ/mol? Keep this question in your pocket. It has an answer in @sec:three-tests, and it is not the answer that you expect.

## From a drawing to a table {#sec:huc-drawing-to-table}

Now all is ready, and the work is short. Number the atoms. Write a table with one row and one column for each atom. Put a 1 where row and column are neighbours, and a 0 everywhere else (@fig:huc-from-drawing-to-matrix).

::: figure fig:huc-from-drawing-to-matrix {fig=q1-12-from-drawing-to-matrix width=1}
A drawing, its numbers and its table. Each line between two atoms makes two ones, because the neighbour of a neighbour is the atom itself. The double bonds of the drawing do not matter.
:::

::: law law:huc-matrix (The Hückel matrix) {concept=huckel-method evidence=lab:huc-what-is-beta lean="none: a model of a molecule; the numbers of the table are choices"}
For the cloud of a flat molecule of equal atoms the matrix has $\alpha$ on the diagonal, $\beta$ for each pair of neighbours and zero everywhere else:
$$ \mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A. $$ {#eq:huc-matrix}
$\mathsf A$ is the table of zeros and ones. If $x$ is an eigenvalue of $\mathsf A$, then $\alpha + x\beta$ is a level of the molecule. Each level takes two electrons, from the lowest one up.
:::

Look at what has happened to chemistry here. In $\mathsf A$ there is no length, no angle and no charge. There is only the question *who sits next to whom*. The left and the right drawing of benzene with their double bonds give the same table, because a double bond is not something that you put in. It must come out, if it is there.

Do not write the $\alpha$ at each step. Count the energies from $\alpha$ in units of $\beta$, and only the number $x$ is left. A large $x$ is a low level.

::: example ex:huc-allyl (Three in a row)
*What is the energy of the cloud of the allyl cation, with three carbon atoms in a chain and two electrons?*

*The table.* Atom 2 has two neighbours, and the ends have one each. The three rows of $\mathsf A c = xc$ are
$$ c_2 = x c_1, \qquad c_1 + c_3 = x c_2, \qquad c_2 = x c_3. $$
You solved them in F1: $x$ = 1.414, 0 and −1.414 (@ex:eig-allyl).

*The filling.* Both electrons go into the lowest level. The sum is $2\alpha + 2.828\beta$.

*The comparison.* One double bond that keeps to itself has $2\alpha + 2\beta$. So the third atom, which brings no electron at all, makes the cloud lower by another $0.828\beta$. This is why the plus sign of this ion does not sit at one end.
:::

What each row says is worth one more look. Take atom $r$ and add up the coefficients of its neighbours. The sum is $x$ times the coefficient of the atom itself. This *rule of the neighbours* is the whole matrix in one sentence, and with it you can test any result in this chapter with a pencil.

Try it with a molecule of your own in @fig:huc-number-your-atoms.

::: figure fig:huc-number-your-atoms {fig=q1-12-number-your-atoms width=1 interactive=number-your-atoms}
Four molecules with four carbon atoms, their tables and their levels: a chain, a branch, a square, and a ring of three with a tail. On a screen you choose which atoms are neighbours, and the table and the levels follow.
:::

::: remark rem:huc-not-only-carbon (Other atoms)
A nitrogen or an oxygen atom in the ring has another $\alpha$ and another $\beta$. One adds a number to the zero on the diagonal and changes the ones beside it. The numbers for this are in tables, and each table was made to fit something. We stay with carbon, because there the model has no number that one could turn until it fits.
:::

::: check chk:huc-tables
1. Which of the three molecules in @fig:huc-check-matrix belongs to the table?
2. How many ones has the table of naphthalene, with ten atoms and eleven bonds?
3. Somebody gives the same molecule other numbers. What changes in the table, and what does not change in the result?
4. Why is $x = 1.6$ lower than $x = 0.6$?
:::

::: figure fig:huc-check-matrix {fig=q1-12-check-matrix width=0.95}
For @chk:huc-tables. One table and three molecules with four carbon atoms.
:::
