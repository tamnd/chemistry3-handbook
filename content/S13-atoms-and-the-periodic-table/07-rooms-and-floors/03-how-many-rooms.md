---
title: How many rooms?
---

You have met rooms of the forms s, p and d. Now we put them in order, and an atom becomes a house (@fig:roo-house-with-floors).

::: figure fig:roo-house-with-floors {fig=s13-07-house-with-floors width=1}
The first three floors of the house. Each small box is one room with two places.
:::

The floors are the shells. We number them 1, 2, 3 from below, as Chapter 6 did from the inside. On each floor there are flats, and each flat has rooms of one form.

::: informal (In this book we say)
A [subshell]{.idx} is all the orbitals of one shell that have the same form. Its name is the number of the shell with the letter of the form: 1s, 2s, 2p, 3s, 3p, 3d. In the house a subshell is a flat.
:::

Each floor has one flat more than the floor below. The first floor has s only. The second has s and p. The third has s, p and d. There is no flat 1p and no flat 2d: the clouds of the first two steps do not have these forms.

An s flat has one room, a p flat has three and a d flat has five. The numbers 1, 3, 5 are the odd numbers. On the fourth floor a new flat comes, and you can guess how many rooms it has.

## Count the places {#sec:roo-count-the-places}

@fig:roo-rooms-per-floor adds up the rooms of each floor. There are 1, 4 and 9. Each room has two places. So the first shell has room for 2 electrons, the second for 8 and the third for 18.

::: figure fig:roo-rooms-per-floor {fig=s13-07-rooms-per-floor width=1}
The rooms of the first three shells. The arrows show how many electrons fit in, and not how many are there in some atom.
:::

Look at the numbers 1, 4, 9 once more. They are 1 × 1, 2 × 2 and 3 × 3. You can lay the rooms of a floor as a square of tiles (@fig:roo-twice-the-square).

::: figure fig:roo-twice-the-square {fig=s13-07-twice-the-square width=1}
Each tile is a room with two electrons. The rooms of a floor fill a square.
:::

Is this so on every floor, or only on the first three? You can see the reason on the tiles.

::: derivation der:roo-square (Why the rooms fill a square)
1. The first shell has one flat with one room. That is a square of 1 × 1 tiles.
2. Now make a square one row and one column larger. A square with the side 2 needs 2 tiles for the new row, 2 for the new column and 1 for the corner. That is 5, the tiles with the letter d in @fig:roo-twice-the-square. A square with the side $n$ needs $n + n + 1$, and that is $2n + 1$.
3. The next shell has the same flats as the shell below and one new flat. The new flats have 3, 5 and 7 rooms, always two more. The new tiles are 3, 5 and 7 too, and $2n + 1$ grows by 2 each time $n$ grows by 1. So the new flat always fills the new row and the new column, and the square of side $n$ becomes the square of side $n + 1$.
4. We begin with 1 × 1, and each step keeps the square. So shell $n$ has $n \times n$ rooms. With two electrons in each room it has $2n^2$ places.
:::

::: lean der:roo-square
**A computer checked this.** Lean checked both numbers for every shell $n$. That the flats have 1, 3, 5 rooms and so on, and that each room has two places, went in as they are. This proof cannot tell you why. The atoms tell you that it is so.
:::

::: example ex:roo-places (The places of the third shell)
Shell 3 has the subshells 3s, 3p and 3d. The rooms are
$$ 1 + 3 + 5 = 9 = 3 \times 3. $$
Each room has two places, so the shell has room for
$$ 2 \times 9 = 18 $$
electrons. In words: *twice the square of the number of the shell*. Test it on the first two shells: 2 × 1 = 2 and 2 × 4 = 8.
:::

## Does the table agree? {#sec:roo-does-the-table-agree}

A house on paper is worth nothing if the elements do not live in it. So we test it.

If a p flat has six places, there must be six elements in which it fills. In the row of lithium they are boron, carbon, nitrogen, oxygen, fluorine and neon. That is six. In the row below they are aluminium to argon, and that is six again.

If a d flat has ten places, there must be ten elements in which it fills. From scandium to zinc there are ten.

Johannes Rydberg had seen that the lengths of the rows are twice a square, before anybody knew a reason. In 1925 Pauli's rule gave the reason [@pauli1946]. So the table is the oldest picture of the house.

## Where the picture fails {#sec:roo-where-the-house-fails}

This picture is wrong about the walls. In a house you are in one room, and the wall keeps you there. In an atom all the clouds lie over each other, around the same nucleus. The cloud 2s even reaches into the middle of 1s.

It is also wrong about the empty rooms. A room in a house is there when nobody lives in it. An empty orbital is nothing that you could find in an atom. It says which cloud an electron *would* have.

And it can mislead you about the floors. In a house the third floor lies above the second in each corner. In an atom the energies of the higher flats come so close that their order is a question of its own. The next section asks it.

::: misconception mis:roo-full-with-eight (Each shell is full with eight)
Potassium has the shells 2, 8, 8, 1. So the third shell seems to be full with eight, and "eight is full" becomes a law in the head. The idea has a strong helper. In a study with over 300 college students, many agreed that a full shell makes any particle stable [@taber2003].

Count the rooms, as in @sec:roo-count-the-places. Only the second shell is full with eight. The first one is full with 2, and the third has 18 places. In argon the third shell holds 8 electrons, and its ten places in 3d are empty. The numbers of zinc are 2, 8, 18, 2.
:::

Now go back to your prediction at the beginning of the chapter. The third shell can hold more than eight, and the list 2, 8, 8, 1 is right all the same. So the last electron of potassium had ten free places in the third shell, and it went to the fourth. The house does not say why.

::: check chk:how-many-rooms
1. How many electrons fit into 2p? How many into 3d?
2. Which of these names cannot exist: 1s, 1p, 2p, 2d, 3d?
3. The second shell is full. How many arrows go up in it, and how many go down?
4. Argon has the shells 2, 8, 8. Which subshells of the third shell are full, and which one is empty?
:::
