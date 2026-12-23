---
title: The cage
---

How full is water? A litre of it has 55.3 moles of molecules at 25 °C, and they fill nearly all the room. Each molecule touches several others at each moment. There is no free flight in there. The word "meeting", as Chapter 7 used it, does not even fit: in a liquid you always touch *somebody*.

What you do not always touch is the partner that you need.

## Rare visits, many bumps {#sec:cro-visits}

Let us follow one molecule A in water, with a partner B dissolved in it, 1 mol/L. For long stretches there is nothing beside A but water. Then a B arrives at its side. In a gas, B would fly on after half a picosecond. Here it cannot. The water molecules round the pair hold both of them in place, so B bumps into A, is thrown back by a neighbour, and bumps into A again. Sometimes it slips out, takes a step or two, and comes back. After a while it is gone for good (@fig:cro-visits).

::: figure fig:cro-visits {fig=p4-12-rare-visits-many-bumps width=1}
Touches of A with a partner B along the time, one stroke for each. Above, a gas: single strokes. Below, a liquid: long waits, and then many strokes in a group. Simulated with invented chances, to show the pattern.
:::

::: definition def:cro-cage (Cage) {lean="none: a definition"}
The *cage* of a molecule in a liquid is the ring of neighbours that touches it and holds it in its place. The **cage effect** is what follows from it: two partners that have met in one cage touch each other many times before they part.
:::

@fig:cro-cage has such a pair with its neighbours. A cage is not a thing that you could take out of the water. Its walls are molecules like all the others, and they change places all the time. It holds for about $10^{-11}$ seconds [@wikipediacageeffect2026], and then there is another one.

::: figure fig:cro-cage {fig=p4-12-pair-in-the-cage width=0.85}
Two partners in one cage. The ring of water molecules leaves no gap that is wide enough. So the two bump into each other until a neighbour happens to move aside.
:::

How often do two partners meet in water, and how many bumps come with one visit? You can estimate both.

::: example ex:cro-visits (Fewer meetings, more bumps)
B is dissolved in water, 1 mol/L. A molecule in a liquid has about twelve places beside it. For the number of visits take $\qty{7.4e9}{}$ in each second, which the next section computes. For the time between two bumps in a cage take 0.3 ps, which is a guess from how fast molecules rattle.

*Solution.* Out of 55.3 places in the water, B has one. So the chance that B sits in one certain place beside A is 1/55.3, and with twelve places it is $12/55.3 = 0.22$. For 22 percent of its time A has a B at its side. If there are $7.4 \times 10^9$ visits in a second and they fill 0.22 of it, one visit lasts $0.22/(7.4 \times 10^{9}) = 2.9 \times 10^{-11}$ s. With a bump in each 0.3 ps this makes *about a hundred bumps in one visit*.

*Check.* In a gas all meetings together had $1.7 \times 10^{11}$ L/(mol s). In water the first meetings are 23 times *rarer* than that. But the bumps, visits times a hundred, are about $7 \times 10^{11}$ and so *more* than in the gas. The 100 stands on a guess, and it can be wrong by a factor of three. The pattern does not depend on it.
:::

One visit is longer than one cage. A cage holds for only about $10^{-11}$ s. But a pair that slips out is still close together, and often it falls into a new cage at once. The visit counts all these cages.

So the question "do molecules in a liquid meet less often?" has two answers. New partners: yes, less often. Bumps: no, more often. *Which of the two counts for a reaction?* That depends on the partners. If they react at the first touch, only the visits count, and all later bumps come too late. If only one bump in a million succeeds, each bump counts the same, whether it comes at once or in a group. Then the crowd costs nothing. Keep these two cases in mind. The chapter goes back and forth between them.

Let the two walkers go in @fig:cro-two-in-a-cage and count.

::: figure fig:cro-two-in-a-cage {fig=p4-12-two-in-a-cage width=1 interactive=two-in-a-cage}
Two walkers on squared paper, side by side at the start. Three moments of one visit: at the start, after a few steps, and when they have parted. Filled marks count the touches. Simulated. In the reader you take the steps yourself.
:::

## How light showed the cage {#sec:cro-light}

How can you see a cage that holds for ten picoseconds? In 1934 James Franck and Eugene Rabinowitch had the idea to look at pairs that are *born* together [@franck1934]. We know their paper only from its title and from later texts. Take iodine, $\ce{I2}$. Light opens the molecule, and two iodine atoms stand where one molecule was. In a thin gas both fly away, and each molecule that was opened stays open for a long time. In a liquid the two atoms find themselves in one cage. They bump, and since two iodine atoms have no reason to wait, many pairs join again at once (@fig:cro-joined). From the outside it looks as if some of the light had done nothing.

::: figure fig:cro-joined {fig=p4-12-joined-again width=1}
Light opens a molecule in a liquid. The two atoms sit in one cage. Some pairs join again, and nothing has happened. Other pairs part, and each atom goes its own way.
:::

This can be counted. You send in a known amount of light and measure how many atoms can be caught by some other substance. In common liquids, 30 to 80 percent of the pairs escape. In a solid plastic, where the walls hardly move, only 1 to 10 percent do [@wikipediacageeffect2026]. The thicker the liquid, the fewer escape. And that is how one knows that the walls do it, and not the molecule.

Can you say what the chance depends on? Put the two partners at a distance $r_0$ (between their centres) into a liquid, and let $d$ be the distance at which they touch and join. Then the chance that they *never* meet is
$$ p_\text{escape} = 1 - \frac{d}{r_0}. $$ {#eq:cro-escape}
Problem @exr:cro-chance-to-escape derives it. It holds for neutral partners in a liquid without any grain, so it is crude for a pair that still touches. But read it. Two partners at twice the touching distance part in half of the cases. At *ten* times that distance one pair in ten still finds together again (@fig:cro-escape). In a crowd you get lost slowly.

::: figure fig:cro-escape {fig=p4-12-chance-to-escape width=0.8}
The chance to part for ever against the distance at which two partners start, as a multiple of the distance $d$ at which they touch. Computed from @eq:cro-escape.
:::

There is a trap here for everybody who draws mechanisms. If a molecule falls into two parts A and B in a liquid, and you find AB again afterwards, you may think that nothing broke. It may have broken and joined in its cage. A trick finds out. You mix two kinds of molecules, AA and BB, and let both fall apart. If the parts swim free before they join, you find AB too. If they join in the cage, you find *none*.

::: check chk:the-cage
1. Look at the two rows of touches in @fig:cro-check-cage. Which one is from a liquid?
2. A reacts with B at one bump in ten million. Is it a disadvantage for this reaction that visits in a liquid are rare?
3. Two atoms from one molecule are 1.2 nm apart, and they touch at 0.4 nm. In how many cases of a hundred do they part for ever?
4. The same molecule is opened by light in a thin oil and in a thick one. Where do you catch more free atoms?
:::

::: figure fig:cro-check-cage {fig=p4-12-check-cage width=1}
For check question 1. Two rows of touches of one molecule with a partner, with the same number of strokes.
:::
