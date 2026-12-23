---
title: Count the ways
---

A chemist has a new substance. It contains carbon, hydrogen and oxygen, and nobody knows its formula. A mass spectrometer shows a tall line at the mass 302. Beside it, at 303, stands a small line, 22 % as high as the tall one. The chemist divides 22 by 1.07 and says: "About twenty carbon atoms in each molecule."

How can a scale for molecules *count atoms*?

It cannot, but we can. A few of all carbon atoms are a little heavier than the rest. They have the mass number 13 and not 12, and their share is 1.06 % [@iaealivechart2026]. A molecule with one such atom is found at 303. The more carbon atoms a molecule has, the more places there are for a heavy one. So the small line grows with the number of carbon atoms. To turn "the more" into a number, we have to count places.

We learn it from a molecule with only four of them.

## Five lines {#sec:cha-five-lines}

Carbon tetrabromide, $\ce{CBr4}$, has four bromine atoms around one carbon atom. Bromine is a mixture of two isotopes, ⁷⁹Br with 50.65 % and ⁸¹Br with 49.35 % [@iaealivechart2026]. That is nearly half and half. Leave the heavy carbon out for a moment. Then the lightest molecule has the mass number $12 + 4\times79 = 328$, and the heaviest one has 336. Between them are 330, 332 and 334.

So there are five kinds of molecules. How high are their five lines? "Both isotopes are equally frequent," says a friend, "so there is no reason for a difference. Each line gets a fifth." @fig:cha-five-lines shows this guess, and beside it the pattern that we will find.

::: figure fig:cha-five-lines {fig=f1-11-five-lines width=1}
The lines of $\ce{CBr4}$ over the mass number, in percent of all molecules. (a) A guess. (b) Computed from the shares of the two isotopes. A real instrument also shows pieces of molecules that broke in it.
:::

The line in the middle is six times as high as those at the ends. No bromine atom prefers the middle. An atom that becomes a part of a molecule does not know what the other three are. Where does the pattern come from?

## One place after the other {#sec:cha-tree}

Give the four places numbers and fill them one after the other. The first place gets a light atom or a heavy one. That makes two ways. Each of them goes on in two ways at the second place, so there are four. The third place makes eight of them and the fourth place sixteen. @fig:cha-tree has them all.

::: figure fig:cha-tree {fig=f1-11-tree width=1}
Each step to the right fills one place. The tree has $2\times2\times2\times2 = 16$ ends. The number beside an end is the number of heavy atoms on the way to it.
:::

Follow the molecules through the tree. At the first fork half of them go up and half go down. At the next one each stream halves again. At the end each of the 16 branches has 1/16 of all molecules. Our friend was right after all: there *is* no reason for a difference. But the equal shares belong to the *ends of the tree*, and not to the lines of the spectrum.

The instrument does not see the ends. It weighs. All ways with the same number of heavy atoms have the same mass, and they fall together in one line. @fig:cha-ways sorts them.

::: figure fig:cha-ways {fig=f1-11-ways width=1}
The 16 ways to build $\ce{CBr4}$, sorted by mass. The line at 332 is high because six ways lead to it, and only one way leads to 328.
:::

The heights 1, 4, 6, 4 and 1 of 16 are 6.25, 25, 37.5, 25 and 6.25 %. You may know the picture. In @fig:why-four-particles four particles were spread over the two halves of a box, and the same five columns came out. Molecules in a box and isotopes in a molecule have nothing to do with each other, but the *count* is the same count. That is what makes it worth learning.

::: pitfall pit:cha-same-molecule (Four ways, one molecule)
A molecule turns all the time, and its places have no numbers. The four pictures above 330 show the *same* molecule from four sides. Should it not count as one? This is how the guess of five equal lines comes about.

Think of how the molecules are made. The four bromine atoms come one after the other, and each is heavy or light. A single heavy atom can come first, second, third or last. These are four different stories with one ending, and each story happens equally often. You may forget the numbers *after* you have counted. If you forget them before, the count is wrong.
:::

## Chances multiply {#sec:cha-chance}

The two isotopes are not exactly half and half. Then a molecule meets unequal streams at each fork, and we need a word for the share of a stream.

::: definition def:cha-chance (Chance, independent) {lean="none: a definition, with nothing to prove"}
The [chance]{.idx} $P$ of a result is its share of all cases, when the number of cases is large. It is a number from 0 to 1.

Two results are [independent]{.idx} when the first one does not change the chance of the second one. Then the chance that both happen is the product of the two chances.
:::

If two results cannot happen together, the chances add. These two rules are all that you need. *Multiply* along a way through the tree, because one step comes after the other. *Add* the ways that end in the same line.

::: example ex:cha-cbr4 (The lines of $\ce{CBr4}$)
Take the way "light, light, light, heavy". Its chance is $0.5065 \times 0.5065 \times 0.5065 \times 0.4935 = 0.0641$. The way "heavy, light, light, light" has the same four factors in another order, so it has the same chance. Four such ways lead to 330:
$$ 4 \times \qty{0.5065}{}^3 \times \qty{0.4935}{} = \qty{0.256}{}. $$
The other lines go in the same way.

| Mass number | 328 | 330 | 332 | 334 | 336 |
| --- | --- | --- | --- | --- | --- |
| Heavy atoms | 0 | 1 | 2 | 3 | 4 |
| Ways | 1 | 4 | 6 | 4 | 1 |
| Chance of one way, in percent | 6.58 | 6.41 | 6.25 | 6.09 | 5.93 |
| Height of the line, in percent | 6.6 | 25.6 | 37.5 | 24.4 | 5.9 |

Look at the row before the last. From one end to the other the chance of a way changes by a tenth. The heights change by a factor of six, and nearly all of it comes from the number of ways.
:::

## Counting without a tree {#sec:cha-triangle}

A tree for ten places has 1024 ends. Nobody draws it. We need the number of ways without the picture.

One idea is to let the molecule grow. Say you want five places with two heavy atoms. Look at the last place only. If its atom is heavy, the first four places must have *one* heavy atom, and we know that there are 4 ways for this. If it is light, the first four must have *two*, and there are 6 ways. Together this gives 10. So each number is the sum of two numbers from the row before. @fig:cha-triangle goes on like this down to ten places. It is called the [triangle of Pascal]{.idx}.

::: figure fig:cha-triangle {fig=f1-11-triangle width=1}
The number of ways to have 0, 1, 2, 3 and so on heavy atoms. Each number is the sum of the two above it, as in $4 + 6 = 10$. For four heavy atoms on ten places there are 210 ways.
:::

For sixty places you would write for an hour. There is a direct way, and it needs only a multiplication and a division.

::: derivation der:cha-binomial (Choose $k$ of $N$ places)
Put four marks on ten places, one after the other. The first mark has 10 places to go to. The second has 9, because one is taken. The third has 8 and the fourth has 7. That makes
$$ 10 \times 9 \times 8 \times 7 = 5040 $$
ways to do it. But we count too much. We do not care which mark came first. If the four chosen places are fixed, the marks can come to them in $4 \times 3 \times 2 \times 1 = 24$ orders, and all 24 give the same molecule. @fig:cha-same-choice shows it for two marks. So
$$ W = \frac{5040}{24} = 210. $$
The same argument holds for $k$ marks on $N$ places. The product $N \times (N-1) \times \dots \times 1$ is written $N!$ and called "$N$ factorial". With it
$$ W = \binom{N}{k} = \frac{N!}{k!\,(N-k)!}. $$ {#eq:cha-ways}
The factor $(N-k)!$ cancels the end of $N!$, so that only the first $k$ factors stay.

Now add the chances. Let each place be heavy with the chance $p$, and light with the chance $1-p$. One way with $k$ heavy atoms has $k$ factors $p$ and $N-k$ factors $1-p$, in some order. There are $W$ such ways, and so
$$ P(k) = \binom{N}{k}\,p^k\,(1-p)^{N-k}. $$ {#eq:cha-binomial}
:::

::: lean der:cha-binomial
**A computer checked this.** Lean checked for every $k$ and $N$ that the ways to put $k$ marks on $N$ places, one after the other, are the choices times $k!$. Then it took each pattern of heavy and light places with its chance, one factor for each place. The chances of all patterns with $k$ heavy places add up to @eq:cha-binomial. That the places of a molecule do not know of each other went in as it is. It is a statement about nature.
:::

::: figure fig:cha-same-choice {fig=f1-11-same-choice width=1}
Two marks on four places. There are $4\times3 = 12$ ways to put them one after the other. Each choice is met twice, as "1, 2" and as "2, 1", so there are 6 choices.
:::

::: definition def:cha-binomial (Binomial distribution) {lean="none: a definition, with nothing to prove"}
$N$ places are filled independently of each other, and each has the property that we count with the same chance $p$. The **binomial distribution** is the list of the chances $P(k)$ of @eq:cha-binomial for $k = 0, 1, \dots, N$.
:::

Read @eq:cha-ways aloud as "N choose k". Two cases look strange at first. To choose none of ten places there is one way: leave them all free. The formula gives $10!/(0!\,10!)$, and it is right if we set $0! = 1$. To choose all ten there is also one way.

The word "independently" carries the weight. It says that the atoms do not talk to each other. For isotopes this is almost exactly true. For the seats in a train it is false, because people sit down where nobody sits yet.

## Twenty carbon atoms {#sec:cha-carbon}

Back to the chemist. A molecule has $N$ carbon atoms, and each is heavy with the chance $p = 0.0106$. The tall line, called M, is the molecule with no heavy atom. The line beside it, M+1, has one.

$$ P(0) = (1-p)^N, \qquad P(1) = N\,p\,(1-p)^{N-1}. $$

One heavy atom has $N$ places to be in. That is the $N$ in front. Divide the second line by the first, and nearly everything cancels:

$$ \frac{P(1)}{P(0)} = N\,\frac{p}{1-p} = \qty{0.0107}{}\,N. $$ {#eq:cha-carbon}

Each carbon atom adds 1.07 % to the height of M+1. @fig:cha-carbon-count has three molecules, with the line M drawn equally high in all three.

::: figure fig:cha-carbon-count {fig=f1-11-carbon-count width=1}
The lines of molecules with 1, 10 and 60 carbon atoms, from carbon only. M is set to 100. With sixty atoms the line M+2 is also easy to see, because $\binom{60}{2} = 1770$ pairs of places can have two heavy atoms.
:::

::: example ex:cha-carbon (The new substance)
The line at 303 is 22 % as high as the line at 302. Hydrogen has a heavy isotope too, ²H, with a share of only 0.0145 % [@iaealivechart2026]. A molecule of this size has perhaps 30 hydrogen atoms, and they add $30 \times 0.0145\,\% = 0.4\,\%$. So carbon makes 21.6 %, and
$$ N = \frac{\qty{21.6}{}}{\qty{1.07}{}} = \qty{20.2}{}. $$
Does it fit the mass? The formula $\ce{C20H30O2}$ has $240 + 30 + 32 = 302$. It fits.
:::

But "about" was the right word. The share of ¹³C is known as $1.06 \pm 0.06$ %, since carbon from different places is not exactly the same. This by itself moves the answer from 19 to 21, as @fig:cha-read-the-carbon shows. And $\ce{C19H26O3}$, $\ce{C21H34O}$, $\ce{C20H14O3}$ and a few others have the mass number 302 as well. Their exact masses differ, by 0.02 or more, so a finer instrument decides between them. The small line has done its part: the long list of formulas has become a short one.

::: figure fig:cha-read-the-carbon {fig=f1-11-read-the-carbon width=0.85}
From the height of M+1 to the number of carbon atoms. The wedge is what the uncertain share of ¹³C does.
:::

Go on to larger molecules, and something turns around. With 60 carbon atoms 53 % of the molecules have no heavy atom. With 100 it is 34 %, and M+1 is higher than M. A protein with 1000 carbon atoms has none in only one molecule of 42,000. The chance of a heavy atom at one place is small, but there are so many places that nearly every large molecule has some.

::: check chk:count-the-ways
1. In how many ways can three heavy atoms sit on five places? Find the number in the triangle and with the formula.
2. Phosphorus has only one stable isotope. Take the chance of a ³⁷Cl atom as one fourth. How high are the four lines of $\ce{PCl3}$, as shares of 64?
3. A substance of carbon and hydrogen has a line M+1 with 6.5 % of the height of M. How many carbon atoms does its molecule have?
4. "In a line of 100 carbon atoms a ¹³C is rare, so most of the molecules have none." What is right in this sentence, and what is wrong?
5. The line at 332 is the highest one of $\ce{CBr4}$. Say in one sentence why, without the words "prefer" and "want".
:::

The heights in this section are shares, and we spoke of them as if they were certain. In a pinch of $\ce{CBr4}$ there are more than $10^{18}$ molecules, and there you may. But take four molecules only, and see how many of them have the mass 332. One or two? It might be none. The cell with its 29 ions has the same trouble.
