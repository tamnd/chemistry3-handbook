---
title: Counters down Ten Plates
---

A plate is a step that nobody can see. So build ten of them on a table, and be the heat yourself, which lets each molecule go or stay.

**Write down a guess.** Forty counters begin in box 0. In each round about half of the counters in every box go on by one box. After ten rounds the middle of the crowd stands at box ______ . The first one stands at box ______ , and the last one at box ______ .

:::: lab lab:clm-coins-down-plates (Counters down ten plates) {kind=home kit=models,kitchen adult=true materials="card-counter 40 pieces, paper 5 pieces"}

::: safety {}

**Nobody has done this lab yet.** We planned it on paper and computed the numbers. If you do it, you are the first.

- **Whom to call:** the emergency number and the poison centre of your country. Write both here before you start: ______ and ______. The kit page has what to do then (@sec:a3-first-aid).
- **Small parts:** a counter can stick in the throat of a small child. No child under six and no animal is in the room until all counters are put away. A counter never goes into the mouth. Take no coins and no buttons instead.
- **Count before and after.** There are 40 counters. If one is missing at the end, look for it on the floor at once, because a small child or an animal finds it later.
- **Scissors:** an adult cuts the counters before the lab, on a table. A child cuts only beside an adult. The scissors are put away before the first round.
- **The floor:** a piece of card on a smooth floor slips under a foot. Pick it up at once.
- **Food:** nobody eats or drinks at this table during the lab. Safety glasses are not needed here, for nothing is heated and the counters fall from a hand's width only.
- **Waste, and afterwards:** the counters go into a closed bag or box, out of the reach of small children, for the next time. Counters that nobody wants and the paper go into the waste bin. Wash your hands.

:::

**You need.** Forty counters of thick card, 2 cm wide, with a dot on one face. Three sheets of paper for the road, two for your notes. Sticky tape, a pencil and a ruler. An hour, or half an hour with two people.

::: figure fig:clm-lab-road {fig=a3-09-lab-coins-on-plates width=1}
The road with its boxes after three rounds, an example. The counters with the dot on top are the ones that go on.
:::

1. **Build the road.** Tape three sheets together at their short sides. Draw eleven boxes, 8 cm long, and number them from 0 to 10.
2. **Test the counters.** Count them: 40. Drop all of them on the table and count the dots on top. Do this five times. In 200 falls you expect 100 dots, and between 86 and 114 all is well. If you get more or fewer, press the card flat, and test again.
3. **Start.** All 40 counters lie in box 0.
4. **Play one round.** Begin with the *foremost* box that has counters in it. Pick up all counters of this box, shake them in your hands and drop them on the table. Those with a dot on top go on into the next box. The others go back into their box. Then take the box behind it, and so on down to box 0.
5. **Play ten rounds,** and make a mark on the notes after each one.
6. **Write down the hill:** how many counters stand in each box from 0 to 10? The sum must be 40.
7. **A second substance.** Put all counters back into box 0 and play ten rounds again with one new rule: a counter without a dot on top gets a *second* throw. It goes on if the dot is on top now.
8. **Count the counters,** and put them away.

::::

## Work it out {#sec:clm-lab-work}

**Middle and scatter.** Let $k$ be the number of a box and $c$ the number of its counters. The middle of the crowd is $\bar{k} = \sum c\,k/40$. The scatter is $\sigma = \sqrt{\sum c\,(k-\bar{k})^2/40}$. Do it for both substances.

**The gap.** A width at the foot is $4\sigma$ for a hill of this shape. Put your two hills into @eq:clm-gap. For $t$ you take the middle box.

**If you could not play,** take this game. A computer has played it with chance, so it is a model and no result of a person.

| Box | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------ | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| first | 0 | 0 | 1 | 4 | 9 | 7 | 11 | 6 | 2 | 0 | 0 |
| second | 0 | 0 | 0 | 0 | 0 | 3 | 7 | 9 | 7 | 12 | 2 |

## Compare {#sec:clm-lab-compare}

The first substance goes on with the chance $1/2$. Chapter 8 foretells the middle $np = 5$ and the scatter $\sqrt{10 \times 0.5 \times 0.5} = 1.58$. The second one fails only if both throws fail, so it goes on with the chance $3/4$. That gives 7.5 and 1.37.

How near should you come? The middle of 40 counters scatters by $1.58/\sqrt{40} = 0.25$ boxes. So in 96 of 100 games it lies between 4.5 and 5.5. A middle of 6 would be news, and one of 5.3 is not.

And the gap? It is $R_\mathrm{s} = 2 \times 2.5/(4 \times 1.58 + 4 \times 1.37) = 0.42$. That is a bad gap, and your two hills lie on top of each other over many boxes. By @law:clm-root-of-length it grows with the root of the number of rounds. For $R_\mathrm{s} = 1.0$ you would have to play about 56 rounds, and for 1.5 about 125. You see why a column needs its thousands of plates, and why nobody shakes them by hand.

## Change one thing {#sec:clm-lab-change}

*Now with a clock.* In a column nobody looks at the boxes. So draw a thick line behind box 4 and play the first substance once more, for twenty rounds. Each counter that crosses the line is taken off the road, and you write down the *round* in which it crossed. This list is a chromatogram. The middle should be near round 10, and the scatter near 3.2. By @def:clm-theoretical-plate that makes $(10/3.16)^2 = 10$ plates.

*If something does not work.* Your counters go on too often or too seldom? A bent card falls on one side more than on the other. You lost the overview? Then you began with the last box, and some counters moved twice in one round. All rules of the box hold for this game, too.
