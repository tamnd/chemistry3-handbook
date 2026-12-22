---
title: The shape of the table
---

In 1871 a chemist described an element that nobody had seen. Dmitri Mendeleev had written the known elements in the order of their atomic weights and had started a new row each time the same habits came back. In the column of silicon and tin his order had a hole. He did not close it. He left the place empty and used its neighbours to say what should stand there. In 1886 Clemens Winkler found a new element in a silver ore from Saxony. @fig:per-mendeleev-gap puts the forecast beside the finding [@mendeleev1897].

::: figure fig:per-mendeleev-gap {fig=p1-07-mendeleev-gap width=1}
The empty place between silicon and tin. X stands for the unknown element. All numbers are the ones that Mendeleev printed, his own and those of Winkler. The element is called germanium today.
:::

So the table was a good tool long before anybody knew of electrons. But the question of this chapter stayed open. *Why* do the habits come back, and why after 2, 8, 8, 18, 18, 32 and 32 steps? You now hold the two things that Mendeleev did not have. One is the true order: the elements are counted by the charge of the nucleus, as @sec:nuc-what-is-counted shows, and so by the number of electrons in the atom. The other is the list of rooms.

## A new row begins with a new shell {#sec:per-a-new-row}

Go back to the cheapest electron, the one at the right edge of the mountains. In neon it costs 21.6 eV, and in the next element, sodium, it costs 5.1 eV. From argon to potassium the price falls from 15.8 to 4.3 eV, and from krypton to rubidium from 14.0 to 4.2 eV [@kramida2024]. Each time the new electron has to open a new shell, far outside the others. It does this in an s room: 3s in sodium, 4s in potassium, 5s in rubidium.

This is the place to start a new line on the paper. The rule is short: *begin a new row with each s subshell*. Then fill the row with what comes in the list until the next s. @fig:per-row-lengths does it for the whole list.

::: figure fig:per-row-lengths {fig=p1-07-row-lengths width=0.95}
The subshells in the order of filling, with a new row at each s. One box is one electron, and so one element.
:::

There they are: 2, 8, 8, 18, 18, 32, 32. We put in only two things, the size of each kind of room and the order of filling. The row lengths came out.

::: example ex:per-rows (The row that ends at krypton)
Which subshells fill in the fourth row, and how many elements does it have? The row begins with 4s. The sum $n + \ell$ of 4s is 4. The subshells with the sum 5 come next: 3d, then 4p, then 5s. But 5s opens the next row. So the fourth row has 4s, 3d and 4p, and its length is
$$ 2 + 10 + 6 = 18. $$
There is a check that uses only element numbers. The row begins at potassium, element 19, and ends at krypton, element 36. From 19 to 36, both counted, there are $36 - 18 = 18$ elements.
:::

You can do this for any row at once. One line of thought is enough.

::: derivation der:per-lengths (The length of each row)
Let $k$ be the number of the row. The row begins with $k\mathrm{s}$. This subshell has the sum $n + \ell = k$, and it is the last one with this sum, because it has the largest $n$. So after it come the subshells with the sum $k + 1$, in the order of growing $n$. The last of them would be $(k+1)\mathrm{s}$, and that one opens the next row.

What is in row $k$ is therefore $k\mathrm{s}$ and all subshells with the sum $k + 1$ and $\ell \ge 1$. A subshell exists only when $\ell$ is smaller than $n$. With $n = k + 1 - \ell$ this means that $2\ell$ is at most $k$. So $\ell$ runs up to a largest value $L$, which is $k/2$, rounded down.

A subshell has $2\ell + 1$ rooms and holds $2(2\ell + 1)$ electrons. For $\ell = 0$ these are the two electrons of $k\mathrm{s}$. The length of the row is the sum
$$ 2\,(1 + 3 + 5 + \dots + (2L+1)). $$
The sum of the first odd numbers is a square: $1 + 3 = 4$, $1 + 3 + 5 = 9$, and so on. @fig:per-rooms-make-a-square shows why it always goes on. There are $L + 1$ of them here, and so
$$ \text{length of row } k = 2\,(L+1)^2, \qquad L = k/2 \text{ rounded down}. $$ {#eq:per-lengths}
:::

::: figure fig:per-rooms-make-a-square {fig=p1-07-rooms-make-a-square width=0.85}
One box is one room. Each new kind of room has two rooms more than the one before. It fits as a corner around the square that is there and makes the next square. Two electrons go into each room.
:::

For $k = 1$ to 7 the largest value $L$ is 0, 1, 1, 2, 2, 3, 3. The lengths are twice the squares of 1, 2, 2, 3, 3, 4, 4. So @eq:per-lengths gives 2, 8, 8, 18, 18, 32, 32. It also tells why the lengths come in pairs. A new kind of room, p or d or f, joins only at every second row. The first row has no partner, because there is no row 0.

::: lean der:per-lengths
**A computer checked this.** Lean is a program that checks a proof, step by step. It got the list of all pairs $(n, \ell)$ with $\ell$ smaller than $n$, the order of filling, and the rule that each s subshell begins a row. Out came @eq:per-lengths, for each row number from 1 on, also for rows that no atom has reached. Lean did not check that atoms fill their rooms in this order. That comes from measured energies.
:::

Test it from another side. Add the lengths one after the other: 2, 10, 18, 36, 54, 86, 118. These are the numbers of the elements at the end of each row. The first six are helium, neon, argon, krypton, xenon and radon, the noble gases. The seventh is oganesson, of which people have made only a few atoms. Nobody told the rule about noble gases.

Now read the names in the building. Each kind of subshell fills a **block** of the table, with 2, 6, 10 or 14 places in a row, as in @fig:per-blocks. The place of an element tells you where its last electron went. Sulfur stands in row 3, fourth place of the p block, so it ends with $3\mathrm{p}^4$. In the d block the number is one less than the row: iron, in row 4, fills 3d.

::: figure fig:per-blocks {fig=p1-07-blocks width=1}
The four blocks. Helium has the colour of the s block, though it stands at the other end. The two rows at the bottom belong at the stars.
:::

The two rows at the bottom are no appendix. They stand there because a sheet of paper is not wide enough. Put them back, and you get @fig:per-long-table. The seven rows are complete now, and no step is missing.

::: figure fig:per-long-table {fig=p1-07-long-table width=1}
The same table with nothing cut out. It has 32 columns.
:::

One detail is not settled, and you will find books that disagree. The usual picture has 15 elements in each bottom row, from lanthanum to lutetium and from actinium to lawrencium, but an f subshell takes only 14 electrons. One of the 15 belongs to the d block. In @fig:per-blocks it is the last one, lutetium. In other books it is the first one, lanthanum, whose last electron is measured in 5d. The rows have 32 places in both cases.

## Why the columns are families

Look down a column instead. In @fig:per-outer-electrons the first column has one electron in the last s room, from top to bottom. Column 17 has two electrons in s and five in p. The core below them grows and grows, but it is out of reach: no flame and no water has the energy for it.

::: figure fig:per-outer-electrons {fig=p1-07-outer-electrons-column width=1}
The outer electrons of two columns. The number at the right of column 1 is the energy that takes the last electron away [@kramida2024].
:::

This answers what the three metals in the water left open. Lithium, sodium and potassium have 3, 11 and 19 electrons, and what water meets is the same in all three: one electron in an s room, far outside and cheap. Beryllium has four electrons, only one more than lithium, but its last room is full, and the first electron out of it costs 9.3 eV. The number of all electrons decides nothing here. The last floor does.

The outer electrons that take part in what an atom does are the **valence electrons**. They make the members of a column alike, and not equal. The price in column 1 falls from 5.39 eV in lithium to 3.89 eV in caesium, for the last room is farther out each time. And hydrogen stands on top of the metals with one electron in an s room, but it is a gas. Its electron costs 13.6 eV. There is no core around the nucleus, so the closest room, 1s, is open to it. In 2s it would cost only 3.4 eV, less than the last electron of lithium. So the arrangement of the outer electrons tells you what kind of behaviour to expect. How strong it is depends on the pull that they feel, and Chapter 8 measures this pull.

Helium shows that a table is made by people. Its two electrons are in 1s, so it could stand at the top of column 2, over beryllium. It stands over neon in nearly all tables. @fig:per-helium-where has both choices. The left one asks what helium does: it is a gas of single atoms and holds its electrons more firmly than any other element. The right one asks which room was filled last. Both are true. The left one is more useful to a chemist.

::: figure fig:per-helium-where {fig=p1-07-helium-where width=1}
Two places for helium. The energies are those of the electron that is the easiest to take [@kramida2024].
:::

::: misconception mis:per-shell-of-8 (Each shell holds eight electrons)
*"The shells take 2, 8, 8 and so on. Potassium is 2, 8, 8, 1, so the third shell is full with eight."* The numbers 2, 8, 8, 1 are right, and the last half of the sentence is wrong. The third shell has the rooms 3s, 3p *and* 3d, and that makes 18 places. @fig:per-shell-of-8 shows them. In potassium the ten places in 3d are still empty, because 4s was the lower room. They fill later, from scandium to zinc, and zinc has 2, 8, 18, 2. Eight is the length of two *rows* of the table, as @sec:per-a-new-row shows. It is the sum of an s and a p subshell, and no law that atoms obey.
:::

::: figure fig:per-shell-of-8 {fig=p1-07-misconception-shell-of-8 width=1}
Potassium and zinc. The coloured boxes are places of the third shell that are empty in potassium.
:::

## Build another table

To see how much of the shape comes from the rule, change the rule. @fig:per-table-builder has two tables of 118 elements. In the left one the rooms fill by $n + \ell$. In the right one each shell is filled to the end before the next one begins. That sounds tidier. But then argon would stand in the middle of a row, and potassium beside it. Potassium does not behave like a neighbour of argon that has one electron more in the same shell. On water it makes a gas that catches fire. The right table is a possible drawing, and it is the table of another world.

::: figure fig:per-table-builder {fig=p1-07-table-builder width=1 interactive=table-builder}
The rows that two rules of filling give. In the moving figure you choose the rule, the number of electrons that one orbital takes, and the number of elements.
:::

In the moving form you can also change how many electrons share an orbital. The number is two in our world, because an electron has two directions of spin. With one or three the rows get shorter or longer, and the staircase keeps its shape. So the shape of the table has two parents. The order of the energies makes the steps, and the spin makes the factor 2 in each length.

::: check chk:the-shape-of-the-table
1. Which subshells fill in the fifth row? Give the number of its first and last element.
2. An element stands in row 4, in the fifth place of the p block. What is the end of its configuration? Which element is it?
3. Radium, element 88, is a metal. What would you expect of it on water, and why?
4. Find the mistake: "Row 3 has 8 elements, because shell 3 has 8 places."
5. A table ends its rows at 2, 10, 28, 60. Which rule of filling did its maker use?
:::
