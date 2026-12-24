---
title: Near or Far?
---

An enone has two doors, and both are open. So a partner that brings a pair can make two products. Which one do you find in the flask? You have seen a question of this sort in O1, when hydrogen bromide met a diene. The answer there was "it depends on how long you wait". Let us see whether it is the answer here.

## Two ways in {#sec:mic-two-ways}

At the near door nothing is new. The pair attacks the C=O carbon, the π pair goes up to oxygen, and a proton comes (@fig:mic-near). The product is an alcohol, and its C=C has stayed where it was.

::: figure fig:mic-near {fig=o2-08-near-frames width=1}
The near door. The nucleophile adds to C=O, and oxygen gets a proton. The C=C bond looks on.
:::

At the far door the pair attacks the beta carbon. The π pair of the C=C has to give way, and it moves over to the alpha carbon and on to the oxygen atom (@fig:mic-far). What is this ion? A C=C, an $\ce{O-}$ on it: it is an enolate, the same one that a base would make from the finished product. It takes a proton at the alpha carbon, and the C=O is back.

::: figure fig:mic-far {fig=o2-08-far-frames width=1}
The far door. Two arrows and one enolate. In the end the nucleophile sits on the beta carbon, the new H sits on the alpha carbon, and the C=O is still there.
:::

::: definition def:mic-conjugate-addition (Conjugate addition) {lean="none: a definition, with nothing to prove"}
In a **conjugate addition** a nucleophile adds to the beta carbon of an enone or of a relative, and a proton adds to the alpha carbon. The C=O group is left as it was. We call it addition at the *far* end. Many books call it 1,4-addition, and they call the attack at C=O 1,2-addition.
:::

The word for the far way is "A", one letter, as in Chapter 2. Only the place is another one.

Compare the two products. Both have the same atoms, so they are isomers. The near one has lost its C=O and kept its C=C. The far one has kept its C=O and lost its C=C.

## Which one lies lower? {#sec:mic-which-lower}

A C=O bond is one of the strongest bonds that carbon makes, and the π pair in it is held firmly. The π pair of a C=C is held less firmly. So the product that keeps its C=O should lie lower. How much lower? For one small case there are measured numbers. Let both "partners" be hydrogen atoms: two on the C=C of propenal, or two on its C=O.

| Two H atoms on | Product | Heat of formation, gas |
| ------------ | -------------------- | ------------ |
| the C=C (far) | propanal | \qty{-188.7}{kJ/mol} |
| the C=O (near) | prop-2-en-1-ol | \qty{-123.6}{kJ/mol} |

The two numbers are from the tables of NIST [@webbookpropanal2026]. (Prop-2-en-1-ol is a poisonous liquid that burns. It is a number in a table here.) The product with the C=O lies \qty{65}{kJ/mol} lower, and this is a gap of more than eleven powers of ten.

So the far product is the stable one. But is it also the fast one? Often it is not. The near carbon has the larger plus and less in its way, and a strong nucleophile finds it first (@fig:mic-two-hills).

::: figure fig:mic-two-hills {fig=o2-08-two-hills-again width=1}
One enone between two valleys. The way to the near product has the lower hill, and the way to the far product ends in the lower valley. The heights are drawn by us and stand for no special partner.
:::

You know this picture (@sec:cjg-crossing). The hills say who is first. The valleys say who is last. Whether the valleys ever get their word depends on one thing: can a molecule climb back out of the near valley?

## Start and end {#sec:mic-start-end}

::: derivation der:mic-two-products (The ratio at the start and at the end) {lean="none: two rate laws and one equilibrium, no step for a machine"}
1. *Write the four rates.* The enone E goes to the near product N with the constant $k_\mathrm{N}$ and comes back with $k_{-\mathrm{N}}$. It goes to the far product F with $k_\mathrm{F}$ and comes back with $k_{-\mathrm{F}}$. The nucleophile is there in plenty, so its amount is inside the constants.
2. *Look at the start.* There is no product yet, so nothing comes back. Both products form from the same E:
$$\frac{[\mathrm{N}]}{[\mathrm{F}]} = \frac{k_\mathrm{N}}{k_\mathrm{F}} \qquad \text{at the start.}$$ {#eq:mic-start}
3. *Look at the end.* Each way is at rest by itself: as much goes as comes. So $k_\mathrm{N}[\mathrm{E}] = k_{-\mathrm{N}}[\mathrm{N}]$, and the same holds for F. With $K_\mathrm{N} = k_\mathrm{N}/k_{-\mathrm{N}}$ and $K_\mathrm{F} = k_\mathrm{F}/k_{-\mathrm{F}}$,
$$\frac{[\mathrm{N}]}{[\mathrm{F}]} = \frac{K_\mathrm{N}}{K_\mathrm{F}} \qquad \text{at the end.}$$ {#eq:mic-end}
The hills have dropped out of the second line. They only say when the end comes.
:::

Between the start and the end something happens that surprises people. The near product goes up, reaches a top and comes down again, although nobody has taken it away (@fig:mic-time).

::: figure fig:mic-time {fig=o2-08-two-counts-in-time width=1 interactive=near-far-time}
Both products against time. The four constants are invented for this page: 1.0 and 0.10 for the near way and back, 0.10 and 0.0002 for the far way and back. Change the way back from the near product and watch the crossing move.
:::

::: example ex:mic-four-constants
**Read the curves.** *The four constants of @fig:mic-time are $k_\mathrm{N} = 1.0$, $k_{-\mathrm{N}} = 0.10$, $k_\mathrm{F} = 0.10$ and $k_{-\mathrm{F}} = 0.0002$, all in the same unit. What is the ratio of near to far at the start and at the end?*

*Solution.* At the start it is $1.0/0.10 = 10$, so ten near ones come for each far one. For the end we need $K_\mathrm{N} = 1.0/0.10 = 10$ and $K_\mathrm{F} = 0.10/0.0002 = 500$. The ratio is $10/500 = 0.020$, which means fifty far ones for each near one.

*Check.* At the end the shares are $1/511$ for the enone, $10/511$ for the near product and $500/511$ for the far one: 0.2 %, 2 % and 98 %. They add up to 100 %. A computer that follows the curves gets the same numbers at a time of 3000.
:::

And when there is no way back? Then $k_{-\mathrm{N}}$ is zero, the start ratio is the end ratio, and the near product stays for good.

## Three questions {#sec:mic-three-questions}

Now you can foretell the door. You need no list, only three questions (@fig:mic-three-questions).

::: figure fig:mic-three-questions {fig=o2-08-three-questions width=1}
Three questions for a partner. The first one counts most. If the partner can fall off again, the far product has all the time that it needs.
:::

1. **Can the partner fall off again?** It can when it is a good leaving group, as you judge it with its acid number (@sec:acy-who-leaves). A thiolate, an amine and the enolate of a 1,3-diester can leave. A carbon group from a carbon-lithium reagent cannot: its acid would have a number near 50. What goes in at the near door stays there.
2. **Which end does its pair suit?** The near carbon holds a large plus in a small space. It draws small partners whose charge sits on one atom. The far carbon is part of a wide cloud. It draws partners whose pair is large and gives way, such as the pair of sulfur. Chemists call the first sort *hard* and the second one *soft*. These words sum up experience. They are not a law.
3. **How crowded is each door?** A ketone with two large groups is hard to enter at C=O, and an aldehyde is open. Groups on the beta carbon close the far door.

::: example ex:mic-give-back
**It falls off again.** *The enolate of diethyl propanedioate, whose acid has the number 13.3 [@williamspka2022], attacks the near door of an enone. Compare it as a leaving group with an ethoxide ion, whose acid has 15.9.*

*Solution.* The weaker base leaves better. The two numbers differ by $15.9 - 13.3 = 2.6$, so the enolate is a weaker base by a factor of $10^{2.6} \approx 400$. If the rate of leaving followed the strength of the base in full, the enolate would leave some hundreds of times faster than ethoxide does, and ethoxide does leave from such a carbon atom (@sec:acy-ladder).

*Check.* Is the rule good enough for a number? No. A carbon atom rebuilds its shape when it leaves, and this costs time. So take from this the direction and not the factor: the near product of this partner is not for ever, and in the end the far one has it all.
:::

@fig:mic-who-goes-where puts eight partners into two columns. It answers the question of the first page: the carbon-lithium reagent goes near, and the amine, the thiol and the diester enolate go far.

::: figure fig:mic-who-goes-where {fig=o2-08-who-goes-where width=1}
Eight partners and their usual door. "Nearly always" and "often" are said for simple enones. Hydride can go either way, and the reagent decides.
:::

One pair in this figure is worth a second look. A group R on lithium goes near. The same group R on copper, in a reagent with the ion $\ce{R2Cu-}$, goes far [@wikipediagilman2026; @wikipediaconjugateaddition2026]. So the metal can choose the door. Copper has filled d orbitals that reach out to a wide cloud. All these reagents are for trained people, for they catch fire with air or water (Chapter 4 has the warning).

## A sulfur atom and a sting {#sec:mic-sulfur}

Back to the store of the cell. Glutathione is made of three amino acids, and the middle one brings an SH group (@fig:mic-glutathione). A cell has between 0.5 and \qty{10}{mmol/L} of it [@wikipediaglutathione2026].

::: figure fig:mic-glutathione {fig=o2-08-glutathione-catches width=1}
Glutathione and propenal. The thiolate attacks the far end, and an enolate takes a proton. The new bond between sulfur and carbon is the only one that has formed.
:::

::: example ex:mic-thiol
**A small share does the work.** *A thiol with the acid number 10.61, that of ethanethiol, is in water at pH 7.4. Which share of it is the anion? The anion attacks far better than the thiol. How can so few ions do all the work?*

*Solution.* The share follows from the pH and the acid number, as in Chapter 6:
$$\frac{1}{1 + 10^{10.61 - 7.4}} = \frac{1}{1 + 1620} = 6.2 \times 10^{-4}.$$
This is 0.06 %, one in 1600. But the ions are not a fixed crew. When one has reacted, the next thiol gives its proton at once, so the share is always filled up again.

*Check.* The protons come back: the enolate takes one in the last frame. No acid and no base is used up. In a cell the enzymes help too. They hold the thiol of glutathione in a place where it loses its proton more easily.
:::

How fast is the catch? For propenal and glutathione at pH 7.4 a review gives the rate constant \qty{120}{L/(mol.s)} [@jackson2017]. With \qty{5}{mmol/L} of glutathione the half-life of propenal in a cell is
$$t_{1/2} = \frac{\ln 2}{120 \times 0.005\,\mathrm{s^{-1}}} = \qty{1.2}{s}.$$
For but-2-enal, which has one $\ce{CH3}$ on its far carbon, the constant is \qty{0.78}{L/(mol.s)}, and the half-life is three minutes. One small group in the doorway makes the attack 150 times slower.

And here is the way back in measured numbers. Benzenethiol adds to three ring enones, with this equilibrium constant [@jackson2017]:

| Enone | $K$ in L/mol | Energy at \qty{1}{mol/L} |
| ------------------------------ | -------- | -------- |
| cyclopent-2-en-1-one | 3900 | \qty{-20.5}{kJ/mol} |
| its 2-methyl relative | 1.28 | \qty{-0.6}{kJ/mol} |
| its 3-methyl relative | 0.88 | \qty{+0.3}{kJ/mol} |

One $\ce{CH3}$ group on either end of the C=C, and the thiol no longer stays. So a sulfur group can come and go. This is why a thiol finds the far end in the first place.

Some medicines carry an enone or a relative of it on purpose (@fig:mic-medicine). The rest of the molecule fits into one place of one protein, and there a cysteine waits with its SH group. The bond forms, and the medicine holds on. The danger of the idea is the same as its strength. There are SH groups everywhere, and a molecule that catches all of them does harm.

::: figure fig:mic-medicine {fig=o2-08-medicine-that-holds-on width=1}
Left, a molecule that fits one pocket and holds on there. Right, one that fits nowhere and catches every SH group that it meets.
:::

::: figure fig:mic-check-near-far {fig=o2-08-check-near-or-far width=1}
Five pairs for @chk:mic-near-far. The letter R stands for a chain of carbon atoms.
:::

::: check chk:mic-near-far
1. Near or far? Decide for the five pairs in @fig:mic-check-near-far, and name the question that decided.
2. Which of the two products of a thiol and an enone has an OH group?
3. In @fig:mic-time the near product comes down after its top. Where do its molecules go, and by which way?
4. What does @fig:mic-time look like when $k_{-\mathrm{N}}$ is zero? Sketch it.
5. In a flask with a carbon-lithium reagent somebody waits a week for the far product. What do you tell him?
:::
