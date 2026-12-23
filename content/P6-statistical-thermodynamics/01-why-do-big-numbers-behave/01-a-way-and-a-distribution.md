---
title: A way and a distribution
---

Take a blue die and a red one. The blue die can show six numbers, and for each of them the red die can show six. So there are $6\times6 = 36$ ways to fall. The blue 3 with the red 4 is one way. The blue 4 with the red 3 is another.

But in most games nobody asks for the colours. You ask for the sum, and there are only 11 sums, from 2 to 12. @fig:thr-two-dice-table puts each of the 36 ways on the pile of its sum.

::: figure fig:thr-two-dice-table {fig=p6-01-two-dice-table width=1}
Left: the 36 ways of two dice. Right: the same 36 little squares, now on the pile of their sum. No square was lost and none was added.
:::

::: example ex:thr-two-dice (A seven against a two)
The sum 7 has 6 ways: 1 and 6, 2 and 5, 3 and 4, 4 and 3, 5 and 2, 6 and 1. The sum 2 has one way, 1 and 1. So with fair dice the chances are $6/36 = \qty{0.167}{}$ and $1/36 = \qty{0.028}{}$. A seven comes six times as often as a two.

*Look back.* Nothing favours the seven. Blue 3 with red 4 is not more likely than blue 1 with red 1. The seven only has more tickets in the draw.
:::

You need two words for this, and they go through the whole volume.

::: definition def:thr-way (Way)
A **way** says for each single thing in which state it is. When the things are the molecules of a sample, books also call it a **microstate**.
:::

::: definition def:thr-distribution (Distribution)
A **distribution** says only how many things are in each state, or it gives another number of the whole crowd, such as a sum. Its number of ways is $W$. Books also call it a **macrostate**. The distribution with the largest $W$ is the **most probable distribution**.
:::

Volume P2 had the same pair of ideas under the names arrangement and split (@def:why-ways). We need the wider word, because soon there will be more than two places for a molecule to be. "Way" is short, and you will read it several hundred times.

::: figure fig:thr-way-and-distribution {fig=p6-01-way-and-distribution width=1}
The same throw of five squares, told twice. The way has a name for each square. The distribution has forgotten the names and kept two numbers.
:::

@fig:thr-way-and-distribution shows what is lost on the road from left to right. Many ways give the same distribution, and the instrument on your table reads only the distribution. A balance does not tell you *which* molecules lie on it.

## Nine or ten {#sec:thr-nine-or-ten}

With three dice the difference between the two words costs real money. Which sum comes more often, 9 or 10?

Write down the triples. For 9 you find 1 2 6, 1 3 5, 1 4 4, 2 2 5, 2 3 4 and 3 3 3. For 10 you find 1 3 6, 1 4 5, 2 2 6, 2 3 5, 2 4 4 and 3 3 4. That is six for each. So 9 and 10 look equally likely. The players of Galileo's time knew from long practice that they are not, and somebody ordered him to find the reason [@galilei1898].

::: figure fig:thr-three-dice-by-hand {fig=p6-01-three-dice-by-hand width=1}
The triples of the sums 9 and 10, and in how many orders the three dice can show each of them. Six triples each, but 25 ways against 27.
:::

A triple is not a way. Paint the dice blue, red and green. The triple 2 3 4 can now fall in $3\times2\times1 = 6$ orders, 1 4 4 in three orders, and 3 3 3 in only one. @fig:thr-three-dice-by-hand adds them up: 25 ways for the 9 and 27 ways for the 10, out of $6^3 = 216$. The 10 wins, by one throw in 108.

So before each count, ask yourself: are the things **marked**, so that you can tell them apart, or are they **alike**? Real dice are marked, also when all of them are white. You could follow each one with your eyes. In this chapter all things are marked. Molecules of one gas are a harder case, and Chapter 4 has to pay for it.

## No way is special {#sec:thr-no-way-is-special}

Ten squares fall, and all ten show the dot. You would call your friends. You would say that this throw is rarer than an ordinary one.

@fig:thr-each-way-is-equal shows six throws of ten squares, with the squares in a row so that each has its place. One of the six is the famous one. Which is the least likely?

::: figure fig:thr-each-way-is-equal {fig=p6-01-each-way-is-equal width=1}
Six throws of ten marked squares. Each single row comes once in 1024 throws, on average. Beside each row stands the number of ways that show as many dots as it does.
:::

None of them is. The first square shows its dot with the chance ½, the second too, and so on. Whatever row you write down, its chance is $(\tfrac12)^{10} = 1/1024$. That is true for ten dots, and it is true for the second row of the picture, which nobody will ever remember.

So what makes ten dots special? You do. You gave this one row a name, "all of them", and you call 252 other rows by one name together, "half and half". The chance of a *name* is the number of ways that carry it.

::: pitfall pit:thr-pushed (Is there a pull to the middle?)
Many people feel that something drives a crowd to half and half: a law, a balance, a kind of justice. There is nothing like this. A square of paper that falls has no idea how many dots are up. The middle wins because more ways lead there, and for no other reason. If you catch yourself writing "the system wants", cross it out and write "more ways have".
:::

## More than two states {#sec:thr-many-sorts}

A square of paper has two sides, a die has six, and a molecule has a whole ladder of levels. How many ways are there for a distribution over many states?

Let $N$ marked things stand in a row. There are $N! = N\times(N-1)\times\dots\times1$ orders to put them there. Now cut the row into groups: the first $n_1$ things go to state 1, the next $n_2$ to state 2, and so on. The order inside a group makes no difference to the result, so each result was counted $n_1!\,n_2!\dots$ times. What is left is
$$ W = \frac{N!}{n_1!\;n_2!\;n_3!\cdots}. $$ {#eq:thr-ways}

For two states this is the number of Pascal (@eq:cha-ways). Try it with ten things and four states, with 4, 3, 2 and 1 things in them.

::: example ex:thr-ten-in-four (Ten things in four states)
$$ W = \frac{10!}{4!\;3!\;2!\;1!} = \qty{12600}{}. $$
All ten in one state is a distribution too, and it has $10!/10! = 1$ way. An even spread is not possible, since 10 is not divisible by 4. The nearest one is 3, 3, 2 and 2, with $10!/(3!\,3!\,2!\,2!) = \qty{25200}{}$ ways.
:::

Read @eq:thr-ways once more, now without a pencil. The numerator does not care about the states. The denominator gets large when many things crowd into one state. So $W$ is large when the things are spread, and it is largest when they are spread evenly. This will change in Chapter 2. There a state costs energy, and an even spread is more than the crowd can pay.

::: check chk:thr-more-ways
Look at @fig:thr-check-more-ways. Five marked squares are on the table, or five marked molecules in three states. Put the four distributions in order, from the fewest ways to the most. Try it first without a calculation.
:::

::: figure fig:thr-check-more-ways {fig=p6-01-check-which-has-more-ways width=1}
Four distributions of five marked things over three states. Which has the fewest ways, and which has the most?
:::

::: answer chk:thr-more-ways
The order is B, D, A, C. B has all five things in one state: 1 way. D has 4 and 1: 5 ways. A has 3 and 2: 10 ways. C has 2, 2 and 1: $5!/(2!\,2!\,1!) = 30$ ways.
:::
