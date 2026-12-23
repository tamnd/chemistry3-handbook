---
title: One assumption
---

We have counted ways and turned them into chances. For squares of paper nobody objects. You can see that a square has two sides. But who says that the ways of a gas are all equally likely?

Nobody can prove it. It is the one assumption of this volume, and everything after this page stands on it.

::: law law:thr-equal-ways (Each way has the same chance) {lean="none: an assumption about nature, not a theorem"}
A sample is closed: no energy and no molecule goes in or out, and its volume is fixed. It was left alone for long enough. Then each of its ways has the same chance.
:::

P2 used this sentence as a model (@mod:why-equal-arrangements). Here we read it slowly, because each half of it can be misunderstood.

::: figure fig:thr-one-assumption {fig=p6-01-one-assumption width=1}
The assumption on a card. Left: what it says. Right: what it does not say.
:::

**"Closed."** The energy is fixed. Only ways with the same total energy are compared. A sample on your table is not closed, since it trades energy with the room. Then its ways do *not* have the same chance, and Chapter 2 finds what they have. It does so by putting the sample and the room into one large closed box and using this law for the whole box.

**"Left alone for long enough."** A gas that was let out of its flask a microsecond ago is still near the valve. Glass can wait for longer than there have been people to look at it, and its molecules never get round to the other ways. The law does not say how long is enough. That is a question for P4.

**"Each way."** Not each distribution. This is the difference of the first section, and it does all the work.

## Not every way gets its turn {#sec:thr-not-visited}

It is tempting to give a reason: the sample runs through all its ways, one after the other, and spends the same time in each. Let us test the reason with a number.

Take 100 atoms, and ask only for the half in which each one is. There are $1.27\times10^{30}$ ways. With ten thousand million looks each second you see $3\times10^{17}$ of them in a year. That is one way in 4 million million. And this was for 100 atoms, not for a gas.

::: figure fig:thr-not-every-way {fig=p6-01-not-every-way-is-visited width=1}
A map of ways, drawn as an idea and not to scale. Nearly all of the area belongs to ways that look alike from outside. A gas walks a short path on this map, and the path is typical anyway.
:::

So no real sample ever sees more than a trace of its ways. Why does the count work, then? Because nearly all ways look the same from outside. In @fig:thr-not-every-way the special ways are a few specks in a wide field. A path that begins somewhere and goes anywhere is in the field nearly all the time. You do not have to read each book of a library to know that most of its pages are printed in black.

Is this a proof? No. It makes the law plausible, and people still work on the rest. What we can do is use it and test what comes out. This volume does so in each chapter, with a number that somebody measured.

## A count is not a mess {#sec:thr-not-a-mess}

You may have read that entropy is disorder. In 2007 Judith Bennett and Mustafa Sözbilir reported on tests and interviews with 91 chemistry students in Turkey. To take entropy for disorder was one of the common wrong ideas [@bennett2007]. (We read only the abstract.) P2 warned you too (@sec:why-not-disorder). Now you have the tools to see what is wrong with it.

::: figure fig:thr-tidy-or-many {fig=p6-01-tidy-or-many width=1}
Three boards with eight marks on sixteen fields. Each board is one way. Below each board stands a rule that it obeys, and the number of boards that obey the rule.
:::

Look at the boards in @fig:thr-tidy-or-many. Which has the largest entropy? The question has no answer. Each board is *one* way, and one way has $\ln 1 = 0$. Entropy belongs to a rule, the rule that says which ways you would count as the same. "Eight marks anywhere" has 12 870 ways. "Two marks in each row" has 1296. "Two in each row and two in each column" has 90, and the board for it may look rather messy.

So the word "disorder" asks your eyes, and the count asks how many. Sometimes the two agree. When water freezes in a bottle that was cooled below 0 °C, your eyes see order grow out of nothing. The ways of the water do get fewer. But the heat that is set free goes into the room, and the ways of the room grow by more (@ex:why-ice). In the count of both together there is no contradiction.

::: remark rem:thr-second-law (Where the second law comes from)
A closed sample moves from few ways to many, because many are more. The other direction is not forbidden. It is as rare as $W_1/W_2$, and with $10^{22}$ molecules this is a number like $10^{-10^{21}}$. The second law (@law:why-second-law) says "does not", and it is right to say so. A law that fails once in $10^{10^{21}}$ looks has earned the word.
:::

::: check chk:thr-which-has-entropy
A friend shows you two photographs of 100 squares on a floor. In the first one 50 dots are up, and they form a neat chessboard. In the second one 50 dots are up, and they lie about without any pattern. She says that the second photograph has more entropy. What do you answer?
:::

::: answer chk:thr-which-has-entropy
Each photograph shows one way, and both ways have the same chance, $2^{-100}$. A single way has no entropy. If the rule is "50 dots up", both photographs obey the same rule with the same number of ways, $1.0\times10^{29}$. If she means the rule "no pattern", she must first say what a pattern is. Then she can count, and she will find many more ways without a pattern than with one. The entropy belongs to that rule and not to the photograph.
:::
