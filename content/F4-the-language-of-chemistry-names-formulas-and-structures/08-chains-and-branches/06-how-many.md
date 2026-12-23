---
title: How Many?
---

You can now give a name to every alkane that you are likely to meet. A good name does more than you asked of it. If each molecule has one name, then two drawings with the same name are one molecule, and a list of names has no repeats. So names are a tool for counting.

## Five hexanes and no sixth {#sec:chn-five}

How do you find all alkanes with six carbons? Drawing at random gives you four or five quickly, and then you cannot say whether you are done. A plan can. Begin with the longest possible chain, and make it one carbon shorter at each step. The carbons that you take off come back as branches (@fig:chn-hexane-search).

::: figure fig:chn-hexane-search {fig=f4-08-hexane-search width=1}
The search for the hexanes, from a chain of six to a chain of three. A place counts once, from the end that gives the lower number.
:::

::: example ex:chn-five-hexanes (All alkanes with six carbons)
*Chain of six.* Nothing is left over: hexane.

*Chain of five.* One carbon is left. At place 1 or 5 it would make the chain longer. Place 4 is place 2 from the other end. So there are two: 2-methylpentane and 3-methylpentane.

*Chain of four.* Two carbons are left. As one ethyl group at place 2 they would make a chain of five, and we had those. As two methyl groups they sit both at 2, or at 2 and 3: 2,2-dimethylbutane and 2,3-dimethylbutane.

*Chain of three.* Three carbons are left, and only the middle carbon can carry them. It has two hands free. There is nothing here.

*Sum.* $1 + 2 + 2 = 5$, and @fig:chn-five-hexanes shows them.
:::

::: figure fig:chn-five-hexanes {fig=f4-08-five-hexanes width=1}
The five hexanes. Teal dots are the parent chain, and blue dots are the branches.
:::

If you would like to find the five with your hands, @lab:chn-count-hexanes does it with clay. The list is complete because the plan leaves no step out: each alkane has a longest chain, and we looked at all lengths. When somebody shows you a sixth one, ask for its name (@fig:chn-sixth).

::: figure fig:chn-sixth {fig=f4-08-sixth-is-a-repeat width=1}
Two drawings that look new. The band covers the longest chain, and the name is on the list already.
:::

## The hydrogens do not care {#sec:chn-hydrogens}

All five hexanes have 14 hydrogens, with branches or without. In Chapter 5 you got $2n + 2$ from the four hands of each carbon. Here is another way to see it, and it shows why branches change nothing.

::: derivation der:chn-two-n-plus-two (An alkane has 2n + 2 hydrogens)
*Start.* Methane has one carbon and four hydrogens, and $4 = 2 \times 1 + 2$.

*One step.* Take any alkane, choose any of its hydrogens and put a $\ce{CH3}$ group in its place. One hydrogen goes and three come. So the molecule gains one carbon and two hydrogens, $\ce{CH2}$, wherever you did it (@fig:chn-hydrogen-count).

*All alkanes.* Can every alkane be made in this way? Go backwards. A chain without a ring has an end, and an end is a $\ce{CH3}$ group. Replace it by a hydrogen, and an alkane with one carbon less is left. Go on, and you come to methane.

*Count.* From methane to an alkane with $n$ carbons there are $n - 1$ steps with two hydrogens each: $4 + 2(n - 1) = 2n + 2$.
:::

::: lean der:chn-two-n-plus-two
**A computer checked this.** Lean took another way than the text. It let the carbons hold together in any pattern without a ring, with four bonds for each carbon and one for each hydrogen. Each bond has two ends. Count all ends, and the hydrogens are $2n + 2$. This way needs no step backwards. Lean also checked the case with rings: when you must open one bond to have no ring left, there are two hydrogens fewer, and each further ring takes two more. That carbon has four bonds and hydrogen one went in as it is, and it is a fact of experience.
:::

::: figure fig:chn-hydrogen-count {fig=f4-08-hydrogen-count width=1}
Three steps from methane. The last one puts the new carbon at the middle of the chain, and the gain is the same.
:::

Where does the argument use that there is no ring? In the step backwards. A ring has no end, and you cannot begin to take it apart. Indeed a ring has two hydrogens fewer.

## Ten carbons, twenty carbons {#sec:chn-growth}

Five hexanes, nine heptanes, 18 octanes. @fig:chn-growth goes on to twenty carbons. We counted with a short program. Two chemists, Henze and Blair, had worked out the same numbers by hand in 1931 [@henze1931]. The two lists agree, except for one misprint in the old paper. In @lab:chn-1931 you can find it yourself.

::: figure fig:chn-growth {fig=f4-08-growth width=1}
The number of alkanes by the count of their carbons. Each line of the scale is ten times the one below.
:::

::: example ex:chn-growth (How fast does it grow?)
*Two numbers.* There are 75 alkanes with ten carbons and 366,319 with twenty.

*The factor.* $366{,}319 / 75 = 4884$ in ten steps.

*Per carbon.* A factor $f$ that acts ten times gives $f^{10} = 4884$, so $f = 4884^{1/10} = 2.34$.

*A look at the end.* From 19 to 20 carbons the factor is $366{,}319 / 148{,}284 = 2.47$. So the growth gets a little faster as you go.
:::

This settles your guess of the first page. It also tells you why nobody has a shelf with all of them. Most of the 366,319 have never been made, and no one has a reason to make them. Their names exist already. Write down a correct name for one of them and send it to a stranger on another continent. You will both draw the same molecule, though neither of you has seen the substance.

There is a limit to what the count says. It counts ways to join atoms, and it does not ask whether there is room for them. If many branches crowd round one bond, a molecule may be too strained to last. The count knows nothing of this.

## What a branch changes {#sec:chn-boiling}

Isomers are different substances, and you can measure it. @fig:chn-boiling has the boiling points of the five hexanes [@rossini1947]. They have the same atoms and the same mass, and still 19 degrees lie between the first and the last.

::: figure fig:chn-boiling {fig=f4-08-boiling-of-hexanes width=1}
Boiling points of the five hexanes at one atmosphere, in rows by the number of branches.
:::

In this set, more branches go with a lower boiling point. A stretched molecule lies along its neighbours and touches them over its whole length. A compact one touches them less, so less energy is needed to pull it out of the liquid. But look at the middle row: two molecules with one branch each, and three degrees between them. The number of branches is a guide, and the place of the branch has a say as well.

The length of the chain matters more than the branches. That is how a refinery sorts crude oil, and @fig:chn-fuels shows how many carbons there are in things that you know.

::: figure fig:chn-fuels {fig=f4-08-candle-and-fuel width=1}
Carbons in the molecules of five mixtures [@wikipediafuels2026]. The ranges are typical ones, and they overlap.
:::

Each of these is a mixture of hundreds of substances, with rings among them. The word "petrol" names a use. It has no structure, and no systematic name can be given to it.

So how can a pentane be an octane? The pump counts all carbons and the bottle counts the chain. Both words come from the same list of numbers. The engine is the one that cares about the branches: the branched molecule with its chain of five resists knocking, and heptane, which has no branch, does it badly. A pump with one word on it had to leave out the structure, and the structure is in the name.

::: check chk:chn-count
1. Which chain lengths do you have to look at to find all alkanes with five carbons? Name them all.
2. Somebody has drawn four alkanes $\ce{C5H12}$. What do you know at once?
3. An alkane has 30 hydrogens. How many carbons has it? Does your answer need to know about branches?
4. Which of the hexanes would you expect to boil first when a mixture of all five is slowly warmed? Why is "all of it" the wrong idea?
5. The number of alkanes with 16 carbons is 10,359. Estimate the number for 17 with the factor 2.4, and compare with 24,894.
:::
