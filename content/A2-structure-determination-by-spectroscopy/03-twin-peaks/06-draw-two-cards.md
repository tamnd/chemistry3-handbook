---
title: Draw Two Cards
---

**Not yet tested by a person.** We planned this lab on paper and with a small program. Nobody has drawn these cards for the book yet, so every result that we print here is computed.

## The question {#sec:twp-lab-question}

Do playing cards know the spectrum of dichloromethane? In a pack of 52 cards one suit of four is a quarter of the cards: 25 percent. Of all chlorine atoms, 24.24 percent are ³⁷Cl. That is nearly the same. So a card can play a chlorine atom, and two cards play a molecule with two of them.

Write your prediction first. Of 100 pairs of cards, ______ will have no heart, ______ will have one heart, and ______ will have two.

::: lab lab:twp-cards (A pattern from a pack of cards) {kind=home kit=kitchen adult=true materials="paper 3 pieces"}

You need a pack of 52 cards, a sheet of squared paper and a pencil. The lab takes about 40 minutes. If you have no cards, make 52 equal slips of paper and mark 13 of them with a cross. Two people are faster: one draws, one writes.

::: safety

- **Scissors:** only for the slips. A child cuts only beside an adult. Lay the scissors down closed, away from the edge of the table.
- **Small children:** no child under six years plays with the slips, because paper can go into a mouth.
- **Eyes and gloves:** safety glasses and gloves are not needed here. Nothing can splash or fly.
- **Throw away:** the slips go to the waste paper. Pick up the ones on the floor, because people slip on paper.
- **If somebody has a cut:** wash it with clean water and cover it. Get medical help if it does not stop bleeding. Write the emergency number of your country here before you start: ______

:::

@fig:twp-lab-cards shows the rules. A heart is ³⁷Cl. Each other card is ³⁵Cl.

::: figure fig:twp-lab-cards {fig=a2-03-lab-cards width=1}
One round of the game. Draw a card, look, put it back, mix, and draw again. The sum tells you in which of the three piles you make your mark. A drawing.
:::

1. Mix the cards. Draw one card and look at it. A heart counts 37, and each other card counts 35.
2. *Put the card back* and mix again.
3. Draw a second card. Add the two numbers: 70, 72 or 74.
4. Make a mark in the pile of this sum.
5. Do this until you have 100 pairs.
6. Count the marks in each pile. Set the tallest pile to 100 and compute the other two.

| | Computed for cards | Computed for chlorine | Yours |
| --- | --- | --- | --- |
| Pairs with 70 | 56 ± 5 | 57 | |
| Pairs with 72 | 38 ± 5 | 37 | |
| Pairs with 74 | 6 ± 2 | 6 | |
| Pattern | 100 : 67 : 11 | 100 : 64 : 10 | |

:::

## Compare {#sec:twp-lab-compare}

The numbers after the ± are the scatter of chance, $\sqrt{N P (1-P)}$ with $N = 100$ pairs (@eq:cha-spread). In about two games of three, a pile lies within this range. @fig:twp-lab-hundred shows the ranges, and one game that a program played. Two of its three piles lie outside their range, with 50 and 43 pairs. That is no fault of the program. The two numbers belong together: pairs that are missing in one pile must turn up in another.

::: figure fig:twp-lab-hundred {fig=a2-03-lab-hundred-draws width=1}
What 100 pairs of cards should give. Bars: computed for a share of one quarter. The line on each bar goes one spread up and one spread down. Dots: one game, simulated by a program. Crosses: the shares of real dichlorine and dichloromethane.
:::

- **Your three numbers are inside the ranges.** Then chance with the right shares is all that you need for a pattern. No force between the two atoms took part in your game.
- **The pile with 74 is empty or has only one mark.** This can happen, but in 100 pairs it happens less than twice in a hundred games. Did you mix? A heart that goes back on top and is drawn again gives too *many* pairs of hearts, and a heart that you put aside gives too few.
- **The cards cannot part 25 from 24.24 percent.** For 72 the two computed numbers differ by less than one pair, and the scatter is five pairs.

**Why does the card go back into the pack?** Without this step the second draw knows something about the first. After a heart only 12 hearts are left among 51 cards, 23.5 percent. For atoms there is no such memory. The bag of nature holds so many atoms that one drawn atom changes nothing. Putting the card back makes a small pack behave like an endless one.

## Change one thing {#sec:twp-lab-change}

Use *red or black* in place of *heart or not*. Now the share is one half, and the card plays bromine. What will the three piles be? Predict them with a table, and then draw 40 pairs.
