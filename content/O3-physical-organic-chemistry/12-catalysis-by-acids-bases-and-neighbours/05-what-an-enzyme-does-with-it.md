---
title: What an Enzyme Does with It
---

An enzyme has acids and bases on its chain. They are no better acids and bases than the ones in your buffer. Glutamic acid is a relative of vinegar. So why is the enzyme so much faster than the buffer?

Part of the answer needs no new chemistry at all. It is the rope.

## The bill for meeting {#sec:nbr-bill}

What does it cost when two free molecules become one pair on the pass? In energy perhaps nothing. In *freedom* a lot.

::: figure fig:nbr-freedom {fig=o3-12-freedom-lost-before width=1}
Left, two free molecules: each can go in three directions and turn in three ways. Right, a pair: it goes and turns as one body. Six of the twelve ways to move freely are gone. What is left of them are small shakes of one piece against the other.
:::

A free molecule goes anywhere in the flask and turns as it likes. In a pair it cannot (@fig:nbr-freedom). Fewer ways to be means less entropy, and you know that a loss of entropy makes a rate constant smaller (@def:pas-entropy-of-activation). In 1971 M. I. Page and W. P. Jencks worked out how much. We read the abstract of their paper [@page1971]. For two molecules that become one, with a standard state of 1 mol/L, moving and turning costs about 45 old units of entropy. An old unit is 1 calorie per mole and kelvin. Some of it comes back, for the pair shakes in new ways.

Now tie the two partners together beforehand, and tie them well. Then this bill is paid before the reaction begins. Somebody paid it when the molecule was made.

::: example ex:nbr-entropy (From entropy to molarity)
*The whole bill.* 45 old units are $45 \times 4.184 = 188$ J/(mol K). In the rate constant this is a factor of
$$ e^{188/\qty{8.314}{}} = e^{\qty{22.6}{}} \approx 7 \times 10^{9}. $$

*The usual bill.* Page and Jencks take the shakes into account and say that a rate can gain about $10^8$ mol/L. Go backwards: $8.314 \times \ln 10^8 = 153$ J/(mol K), that is 37 old units. So about 8 of the 45 come back on the pass.

*In energy.* At 25 °C a factor of $10^8$ is $8.314 \times 298 \times \ln 10^8 = 45.6$ kJ/mol of barrier. No bond was made stronger or weaker for it.
:::

::: figure fig:nbr-entropy-paid {fig=o3-12-entropy-paid-in-advance width=1}
The bill at 25 °C, for a standard state of 1 mol/L. Left, a free pair with a model barrier of 100 kJ/mol. Right, the same step in a held pair, if all of $10^8$ mol/L is won: 54 kJ/mol. The difference is entropy only.
:::

Why "with a standard state of 1 mol/L"? Because the number changes with it. A free pair in a thin solution has more freedom to lose than one in a thick solution (@sec:pas-standard-state). An effective molarity has the unit mol/L for the same reason.

So $10^8$ mol/L is about the best that pure order can do. Many real neighbours stay far below. They are tied, but loosely, like the DNA pair with its 25 mol/L. And if somebody measures *more* than $10^8$, order cannot be the whole story. Then look for something else, for example a strain in the start that goes away on the pass.

## A pocket {#sec:nbr-pocket}

Now look into an enzyme.

::: figure fig:nbr-pocket {fig=o3-12-pocket-of-an-enzyme width=1}
Lysozyme from the white of a hen's egg, with an empty pocket. Left, the chain as a line through its 129 α carbon atoms. Right, the two side chains at the two walls of the pocket, larger. The closest two of their oxygen atoms are 5.5 Å apart. Data: entry 193L of the Protein Data Bank [@pdb193l].
:::

Lysozyme cuts the chains of sugar in the walls of bacteria. Two side chains in its pocket do the work, glutamic acid 35 and aspartic acid 52 (@fig:nbr-pocket). At the pH where the enzyme works best one of them has its proton and the other one has lost it [@wikipedialysozyme2026]. Think about how odd that is. Both are acids of nearly the same strength. In a buffer you would get the acid *and* the base side by side only as a random mixture. Here they stand 5.5 Å apart, with the sugar between them, one ready to give and one ready to take. That is general acid catalysis, and it needs no 0.1 mol/L of buffer. It needs one molecule, in the right place.

The entry of the data bank does not show the protons. X-rays hardly see them. That one group has it and the other one not comes from other experiments.

## Cut the enzyme in two {#sec:nbr-pieces}

Is this only a nice story? You can test it. Cut away a piece of the enzyme or a piece of its partner, so that the rope is gone. The enzyme gets slow. Then add the missing piece to the solution, as a free small molecule. Does the enzyme work again?

It does, for more than one enzyme. And from the two rate constants you get an effective molarity: how much of the free piece would you need to be as good as the tied one? J. P. Richard has collected such numbers. They go from 4 mol/L to $10^9$ mol/L [@richard2026]. He puts about 25 kJ/mol of the difference down to entropy, which is a factor of some ten thousand. The rest is different from enzyme to enzyme, for a free piece can also sit badly or not fit in.

So "order" is a large part of the answer, and it is not all of it. Say it with care: entropy gives a *limit*, and it says how much needs no other reason. If an enzyme is $10^{12}$ times as fast as the buffer, order can be good for $10^8$ at best. For the other $10^4$ you must find something else. That is the work of the volume on enzymes.

William Jencks and others argued for years about how exactly two groups must point at each other. One side said that a few degrees decide all. The title of a paper from 1974 puts the word in quotation marks: "'Orbital steering', entropy, and rate accelerations" [@jencks1974].

## Before you go on {#sec:nbr-check-five}

::: figure fig:nbr-check-order {fig=o3-12-check-what-order-can-do width=1}
Four model molecules with a neighbour and their effective molarities. The band shows what order can do at best.
:::

::: check chk:nbr-order
1. For which of the four molecules of @fig:nbr-check-order can order explain everything? For which not?
2. An enzyme gains a factor of $10^{11}$ against the free partners at 1 mol/L. How much of it must have another reason, at least?
3. Why is the entropy bill larger for two partners than for one molecule that only has to bend?
:::
