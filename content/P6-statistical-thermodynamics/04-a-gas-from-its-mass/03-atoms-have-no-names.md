---
title: Atoms have no names
---

One atom has the sum $q$. A crowd of $N$ molecules at fixed places had $q^N$ (@law:prt-product). A gas has no fixed places. What does it have?

## Beads with numbers and beads without {#sec:mon-beads}

**Count it first.** Take three beads and ten boxes. A box may hold more than one bead. The beads have the numbers 1, 2 and 3. How many ways are there? The first bead has ten boxes, and so has each other: $10\times10\times10 = 1000$ ways.

::: figure fig:mon-beads-named {fig=p6-04-three-beads-named width=1}
Three beads with numbers in ten boxes. Six of the 1000 ways are drawn. In all six the same three boxes are full.
:::

Now rub off the numbers. The six ways of @fig:mon-beads-named look the same: a bead in box 2, one in box 5, one in box 9. They *are* the same, for there is nothing left by which you could tell them apart. So they count as one.

::: figure fig:mon-beads-alike {fig=p6-04-three-beads-alike width=1}
The same beads without numbers. The six ways have become one.
:::

Why six? The first full box can hold each of three beads, the next one each of two, the last one the bead that is left. That is $3! = 6$. So it seems that we only have to divide: $1000/6 = 166.7$. But this is no whole number. A count cannot give two thirds of a way. What went wrong?

## Two in one box {#sec:mon-two-in-one}

The six ways become one only when the three beads sit in *three* boxes. With beads 1 and 2 in one box and bead 3 in another, there are only three ways with numbers: the lonely one can be 1, 2 or 3. With all three in one box there is one way. In both cases a division by six takes away too much.

So we have to ask what the rule of the boxes is. There are two rules, and nature uses both.

::: figure fig:mon-sharing {fig=p6-04-sharing-a-box width=1}
Three beads that are alike, in ten boxes. If each box holds at most one, there are 120 ways. If a box may hold any number, there are 220. The division by six gives 166.7 and lies between the two.
:::

::: example ex:mon-beads (Three beads in 10, 100 and 1000 boxes)
*At most one in a box.* The first bead has 10 boxes, the second 9, the third 8. Then divide by six, and here this is right: $10\times9\times8/6 = \qty{120}{}$.

*As many as you like.* The 120 ways stay. There are $10\times9 = 90$ ways with two beads in one box and one in another. There are 10 ways with three in one box. Together these are $120 + 90 + 10 = \qty{220}{}$.

| Boxes | At most one | Marked, divided by six | Any number |
| ----: | -----------: | -----------: | -----------: |
| 10 | 120 | 166.7 | 220 |
| 100 | 161,700 | 166,667 | 171,700 |
| 1000 | 166,167,000 | 166,666,667 | 167,167,000 |

Table: Three beads that are alike, counted with both rules and with the division.

*Look back.* With ten boxes the three numbers are far apart. With a thousand they differ by 0.3 %. The more empty boxes there are, the less it matters which rule holds.
:::

::: figure fig:mon-counts-meet {fig=p6-04-counts-meet width=1}
The two true counts, each divided by the simple one, against the number of boxes. Both go to one.
:::

So @fig:mon-counts-meet settles the question for us. If there are many more boxes than beads, two beads share a box so seldom that both rules give the same number. And this number is the count with names, divided by $N!$.

## The boxes of a gas {#sec:mon-no-names}

For a gas the boxes are the *states* of one atom, and there are ten million of them for each atom. The atoms have no numbers. Every atom of one kind has the same mass and the same charge, and no spot of paint sticks to it. Q1 showed what follows. If you exchange two electrons, nothing that you can measure may change (@sec:spi-exchange). They never share a state. For whole atoms the same holds. Some kinds never share a state, and other kinds may. For a gas such as argon you need not know which kind it is.

::: definition def:mon-indistinguishable (Particles without names) {lean="none: a definition, with nothing to prove"}
**Indistinguishable particles** are particles of one kind that share the same room. An exchange of two of them is no new state.
:::

::: law law:mon-no-names (The sum of a gas) {lean="none: a count of ways in the limit of many states for each particle, tested in the text with three beads"}
A gas has $N$ indistinguishable particles that do not feel each other. Each of them has the sum $q$. When $q$ is much larger than $N$,
$$ Q = \frac{q^N}{N!}. $$ {#eq:mon-no-names}
:::

::: remark rem:mon-how-good (How good is it for a real gas?)
In a litre with $10^{22}$ atoms there are always some that share a state. Is the count then wrong? The count itself is a number with more than $10^{22}$ digits, and nobody asks for it. We need its logarithm, for each atom. For beads the division by $N!$ makes $\ln Q$ wrong by at most about $N/(2M)$ for each bead, where $M$ is the number of boxes. For argon at 25 °C this is a few parts in a hundred million. @exr:mon-cold-helium finds the error for a gas.
:::

::: law law:mon-when (When the count is good) {lean="none: a rule of thumb that follows from the size of the error"}
Compute $q/N = kT/(p\Lambda^3)$. If it is a hundred or more, divide by $N!$ and trust the result. If it is near one or below, do not.
:::

What about the crystal of Chapter 3? There we had $Q = q^N$ and divided by nothing. That was right too. In a crystal you can say "the atom in the third row, fourth place". *The place is the name.* An atom at another place is another way of filling the ladder, and nobody exchanges the places.

::: figure fig:mon-crystal {fig=p6-04-names-in-a-crystal width=1}
Left: atoms in a crystal. Each one has an address, so two atoms with exchanged energies are a new way. Right: atoms in a gas. They have no address, so an exchange is nothing new.
:::

## The wall that was not there {#sec:mon-wall}

Now to the question on the first page. The two halves of a vessel hold argon, and somebody takes the wall away.

With names, each atom has now twice as many states. So $q$ grows by 2 for each atom, and the entropy of each mole grows by $R\ln2$, as in Chapter 1 (@law:thr-expansion). But this cannot be. Put the wall back, and everything is as before: argon left, argon right, the same pressure. A wall that slides in slowly changes no entropy. So the entropy would grow each time you play with a wall, and you could never get it back.

Without names the matter is simple. Let each half have $N$ atoms and the sum $q$ for one atom. Then before
$$ \frac{q^N}{N!}\times\frac{q^N}{N!}, \qquad\text{and after}\qquad \frac{(2q)^{2N}}{(2N)!}. $$
Take the logarithms with $\ln N! = N\ln N - N$. Before it is $2N\ln(q/N) + 2N$. After it is $2N\ln(2q/2N) + 2N$. *The two are the same.* The atom has twice the room, but the room holds twice as many atoms. What counts is $q/N$, the number of states for each atom, and this did not change.

::: figure fig:mon-mixing-self {fig=p6-04-mixing-with-itself width=1}
A wall between two halves is taken away. Upper row: argon on both sides, and nothing happens to the entropy. Lower row: argon and neon, and the entropy of each mole grows by $R\ln2$.
:::

So the answer is "by nothing". In @fig:mon-mixing-self the lower row has argon on one side and neon on the other. There the entropy grows by $R\ln2$ for each mole, because each gas gets twice the room and finds no atoms of its own kind there. So its $q/N$ doubles. @exr:mon-mixing asks you to do this count.

But the first chapter was not wrong. There a gas went into an *empty* half. The atoms got more room, and nobody came from the other side.

::: pitfall pit:mon-not-only-secret (No secret names)
You may think that the atoms do have names, and that we only cannot read them. Then the entropy would grow when the wall goes away, and we would not notice. What speaks against it is the exchange that changes nothing that you can measure. The heats say something smaller. They compare a gas with its crystal. If the crystal counts as one way, the gas must be divided by $N!$. Without the division a mole of argon would have about $R\ln(6\times10^{23}) - R = 447$ J/(K mol) more, and the test in the fifth section would see this at once. But somebody can give secret names to the crystal too. Its $N$ atoms then sit on their $N$ places in $N!$ ways, both entropies get the same $k\ln N!$, and no heat sees the names.
:::

::: check chk:mon-divide-or-not
@fig:mon-check-divide shows four samples. *(a)* A litre of neon. *(b)* A crystal of argon. *(c)* A litre with neon and argon mixed. *(d)* A few atoms of argon that stick to fixed places on a surface. In which of them do you divide, and by what?
:::

::: figure fig:mon-check-divide {fig=p6-04-check-divide-or-not width=1}
Four samples: a gas, a crystal, a mixture of two gases, and atoms on fixed places of a surface.
:::
