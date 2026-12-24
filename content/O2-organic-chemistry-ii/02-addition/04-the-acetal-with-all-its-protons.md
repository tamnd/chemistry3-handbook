---
title: The Acetal with All Its Protons
---

A hemiacetal has one OH group and one OR group. If a second alcohol molecule takes the place of the OH group, both groups are OR. This is an *acetal*. The exchange looks simple on paper. But put a hemiacetal into pure alcohol, with nothing else, and it does not happen. Add a base, and it still does not happen. Add a trace of a strong acid, and it runs. What can the acid do here that a base cannot?

::: definition def:add-acetal {lean="none: a definition, with nothing to prove"}
**Acetal.** An **acetal** is a molecule with two OR groups and no OH group on the same carbon atom, and this carbon atom was the carbon atom of C=O.
:::

## The OH group has to leave {#sec:add-leave}

You know this problem from O1, Chapter 8. An OH group that leaves takes the pair of its bond with it and becomes a hydroxide ion. This is a strong base, and strong bases leave badly. In an acid solution there is a better way. The OH group takes a proton first, and then it leaves as a water molecule. Water is a weak base, and it leaves well.

But that is only half of the answer, for the OH groups of common alcohols leave slowly even then. Here a second thing helps. When water has left, the carbon atom is short of a pair and has a positive charge. Right beside it sits an oxygen atom with lone pairs.

::: figure fig:add-cation {fig=o2-02-cation-with-help width=1}
Two drawings of one cation. In the right one each atom except hydrogen has eight electrons, and it counts more. The sign between them says "one particle, two drawings".
:::

The oxygen atom gives one of its pairs, and @fig:add-cation shows the result. The cation has a second drawing with C=O. In this drawing no carbon atom is short of electrons. So the cation lies much lower than one without such a neighbour, and the way to it is open. Do you see what this drawing looks like? It is the C=O with a proton of @fig:add-acid-route, with a chain in the place of the proton. A poor C=O is there again, and the next partner can do move A.

## Seven frames {#sec:add-seven-frames}

Now you can write the whole way from ethanal to its acetal. In the solution there is much ethanol and a trace of a strong acid. The acid gives its proton to the ethanol, so the ion $\ce{CH3CH2OH2+}$ is the acid that we draw. Take a sheet of paper and cover @fig:add-seven-frames. Uncover one frame at a time. Before each frame, say what comes next: a proton goes on, a proton goes off, move A, or move L.

::: figure fig:add-seven-frames {fig=o2-02-acetal-frame-by-frame width=1 interactive=acetal-steps}
From ethanal to its acetal with ethanol, in seven steps. The proton traffic is grey. The last field has the products. The whole charge is +1 in each frame.
:::

Read the frames as sentences.

1. A proton goes on the oxygen atom of C=O. The group is poorer now.
2. *Move A.* Ethanol gives a pair to the carbon atom.
3. The oxygen atom that came in gives its proton away. This is the hemiacetal.
4. A proton goes on the OH group.
5. *Move L.* Water leaves with the pair of its bond. The cation of @fig:add-cation remains.
6. *Move A.* A second ethanol molecule gives a pair to the carbon atom.
7. The oxygen atom that came in gives its proton away. This is the acetal.

The word of this reaction is A, L, A. Four of the seven steps are proton traffic. That is typical: most of the ink goes into protons, and the story is in three moves. When you write a mechanism with an acid, write the moves first and then ask at each oxygen atom whether it needs a proton before the next move.

Count the charges as well. In each frame there is one positive charge in the whole field, no more and no less. A frame with a charge of zero or of +2 has lost or won something. A quick count finds most errors.

## Which water leaves? {#sec:add-which-water}

There are oxygen atoms everywhere in this mixture. One was in ethanal, and two came with the ethanol. Which one is in the water at the end?

::: figure fig:add-which-water {fig=o2-02-which-water-leaves width=1}
The oxygen atom of the old C=O has a colour of its own. Follow it from the aldehyde to the end.
:::

The mechanism gives a clear answer. In both moves A the bond from oxygen to the chain of the alcohol stays as it is. So the two oxygen atoms of the ethanol end in the acetal. The oxygen atom that was in C=O becomes the OH group of the hemiacetal, and this group leaves in the fifth step. The water has the oxygen atom of the aldehyde.

A mechanism that says something so clear can be tested. Suppose that the aldehyde has the heavy oxygen of @sec:add-heavy-oxygen, and the alcohol has the common one. Then the heavy atoms must be in the water at the end, and none of them in the acetal. If you found them in the acetal, the seven frames would be wrong.

## Half of the way, and then a push {#sec:add-push}

How far does the reaction go? The balance is

$$ \ce{CH3CHO + 2 CH3CH2OH <=> CH3CH(OCH2CH3)2 + H2O}. $$ {#eq:add-acetal-balance}

Its constant at 25 °C is 1.1, and the energy is −0.3 kJ/mol. This follows from the heat and the entropy that two chemists measured, and we took their numbers from a thesis that repeats them [@thavornprasert2013]. So it is a balance in the middle once more, and one has to ask for the amounts.

You know from P2, Chapter 7, that a balance answers when one takes something away. Here both sides can be used. More alcohol pushes from the left. Less water pulls from the right. How much does each one do?

::: example ex:add-water-pushed
**More alcohol, or less water.** *Take $K = 1.1$ and count each amount as a share of all molecules in the liquid. One molecule of ethanal starts with two of ethanol. Then it starts with ten. In a third case it starts with two, and nine of ten water molecules are caught. Which share of the ethanal becomes acetal in each case? This is a sum on paper.*

*Solution.* Let $x$ be the share that has changed, and $b$ the ethanol molecules at the start for each ethanal molecule. Then $1 - x$ of ethanal, $b - 2x$ of ethanol, $x$ of acetal and $x$ of water are there, together $1 + b - x$. The law of mass action says
$$ \frac{x \cdot x\,(1 + b - x)}{(1 - x)(b - 2x)^2} = \qty{1.1}{}. $$ {#eq:add-mass-action}

For $b = 2$ try $x = 0.49$: the left side is $0.49^2 \times 2.51/(0.51 \times 1.02^2) = 1.14$. That is close, and $x = 0.487$ fits. For $b = 10$ the value is $x = 0.892$. For the third case, only $0.1\,x$ of the water is left. The formula changes in two places, and $x = 0.731$ fits.

So the three shares are 49 %, 89 % and 73 %.

*Check.* Put the shares back into the formula. For $b = 10$: $0.892^2 \times 10.108/(0.108 \times 8.216^2) = 1.10$. That is right.

*The limits.* We counted all molecules as if they did not care who stands beside them. In a real mixture they do, and the shares move by some percent. The hemiacetal is left out as well. The order of the three cases stays.
:::

::: figure fig:add-pull-water {fig=o2-02-pull-the-water-away width=1}
A box with one hundred starting molecules of ethanal, before and after water is caught. Each acetal that is new brings one more water molecule, and it is caught too.
:::

The catalyst has no part in this. A drop of acid opens the way in both directions, and the amounts decide where it ends. This gives you two handles that do different work. The acid is for the *time*. The amounts of alcohol and water are for the *end*.

## The same way back {#sec:add-back}

What do you have to do to get the aldehyde back? Nothing new. Read the frames of @fig:add-seven-frames from the last one to the first one. A proton goes on an OR group, an alcohol leaves, water comes in, and so on. The word is L, A, L. Much water and a trace of acid bring the aldehyde back, and much alcohol and a trace of acid bring the acetal back. It is one road, and the crowd at its ends decides which way most of the molecules walk.

What about a base? Look for a frame where it could help. An acetal has no proton that a base would want. Its OR groups could only leave as $\ce{RO-}$, a strong base, and they do not. So an acetal in a base just stays as it is. For the next section this is the most useful sentence on the page.

::: misconception mis:add-strong-base-in-acid
"The alcohol loses its proton first and then attacks as $\ce{RO-}$." @fig:add-error-rom has this frame. It looks natural, because an ion with a negative charge attacks well. But there is a strong acid in the same flask. An ion $\ce{RO-}$ would take a proton from it at once. Alcohol attacks as it is, and gives its proton away *afterward*, as in @sec:add-seven-frames. We found no study with a number for this error. It is the frame that you should look for first in your own drawings.
:::

::: figure fig:add-error-rom {fig=o2-02-error-rom-minus-in-acid width=1}
Left: a wrong frame, with a strong base and a strong acid in one flask. Right: the frame that belongs there.
:::

::: misconception mis:add-acid-used-up
"The acid is used up, for it gives its proton away." Count the protons in the seven frames of @sec:add-seven-frames. Two times a proton goes on, and two times a proton goes off. At the end the ion $\ce{CH3CH2OH2+}$ is there again. And a second thought of this kind: "Every step needs its own reagent." Here seven steps need one acid and one alcohol, in one flask. We know of no study on either of the two.
:::

There is one more thing to say about the bottle. An acetal has carbon atoms with C-O-C bonds, like an ether, and next to such an oxygen atom sit hydrogen atoms that air can attack. So the rule for the shelf that you know from O1, Chapter 13, holds for acetals too: a date on the bottle, and no old bottles. With air such liquids can form peroxides, and peroxides can explode.

::: check chk:add-acetal
1. @fig:add-check-back has four frames of the way back in the wrong order. Put them in order and give each one its move or the word "proton".
2. Which frame of @fig:add-seven-frames is the first one that would fail without an acid, if you start from the hemiacetal?
3. Methanal reacts with methanol to an acetal. Write its formula and name the two moves that a hemiacetal needs on the way to it.
4. A mixture is in balance. Which of these changes the share of acetal: more acid, more alcohol, less water, more time?
5. Why does an acetal need no fear of a base?
:::

::: figure fig:add-check-back {fig=o2-02-check-back-to-start width=1}
Four frames of the way from the acetal back to the aldehyde, in no order.
:::
