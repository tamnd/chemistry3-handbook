---
title: The Oxygen Auction
---

**Not yet tested by a person.** This is a game with paper cards for two to six people. You need 28 slips of paper, a pencil and half an hour. The time is a guess. A program has played it, and its results are below.

@sec:gds-too-little-oxygen has told you that the strong metals get the oxygen, and iron gets the rest. But no planet has an auctioneer. Atoms meet by chance, and nobody sees the whole list. *Does the right order still come out?* Try it.

::: lab lab:gds-oxygen-auction (The oxygen auction) {kind=activity materials=none}

*The question.* Oxygen is dealt out by chance, and then only two metals at a time can bargain. Who sits without oxygen at the end?

*Before you start.* Guess: how many of the four iron cards will have oxygen at the end? And how many different ends are possible?

| Card | Bid in kJ | Card | Bid in kJ |
| :--- | ---: | :--- | ---: |
| calcium | 603 | chromium | 351 |
| magnesium | 569 | iron (four cards) | 245 |
| aluminium | 527 | nickel | 211 |
| titanium | 444 | copper | 148 |
| silicon | 428 | gold | no bid |
| manganese | 363 | | |

: Fourteen metal cards. The bid is what the metal gains with one mole of oxygen atoms, from @fig:gds-ladder. Each card stands for as much metal as one mole of oxygen atoms needs.

*What you do.*

1. Write the fourteen metal cards, and ten cards with the letter O.
2. Mix the metal cards and lay them out in a row, face up. Lay gold a little aside, for it takes no oxygen.
3. Now deal the ten oxygen cards *by chance* among the other thirteen metals, one for each. Three metals get none.
4. Choose any metal without oxygen and any metal with oxygen. If the one *without* has the higher bid, it takes the card. If not, nothing happens.
5. Go on until no such trade is possible any more. Count the trades.
6. Lay all metals without oxygen in a heap. This is your core.
7. Mix again and play a second time. Is the core the same?
8. Play a planet with only *seven* oxygen cards, and one with *fourteen*. For the second one you write four more cards with the letter O.

*Questions.*

- *(a)* What is in the core with ten oxygen cards? Was it the same both times?
- *(b)* How many trades did you need? Why does the number change, though the end does not?
- *(c)* What is in the core with seven cards? What does this planet look like from outside?
- *(d)* What happens with fourteen cards?
- *(e)* The iron cards are all alike. What does this do to the end?

*What we found with a program.* It dealt the cards 100,000 times for each planet and chose each trade by chance.

| | 7 oxygen cards | 10 oxygen cards |
| :--- | :--- | :--- |
| with oxygen at the end | Ca, Mg, Al, Ti, Si, Mn, Cr | the same seven and three irons |
| in the core | four irons, Ni, Cu, Au | one iron, Ni, Cu, Au |
| how many different ends | one | one |
| trades, mean | 5.7 | 3.5 |
| trades, most | 15 | 12 |

: The results of the program. The deals and the choices are random, the bids are measured.

*(a)* One iron, nickel, copper and gold, every time.

*(b)* Three or four trades on average, and sometimes none. The number depends on the deal. The end does not, because each trade lowers the total energy, and only one distribution cannot be lowered any more.

*(c)* All four irons, nickel, copper and gold. The rocks have no iron. They would be pale, and the core would be large.

*(d)* All thirteen metals have oxygen, and one card is left over. There is no iron core. Gold sits by itself in the stone, and there is free oxygen. A planet of rust.

*(e)* You cannot say *which* iron stays metal, only how many. So iron sits in both places, and this is what you see in @fig:gds-two-hearts.

*What it does not show.* The game knows only "yes" and "no". In a planet at 3000 K the choice is less sharp, and a little nickel stays with the oxygen (@sec:gds-nickel-changes-sides). The game has no sulfur, and copper would go there. The amounts are invented: a real planet has far more magnesium and silicon than titanium.
:::

**Change one thing.** Add three sulfur cards. A metal that has sulfur instead of oxygen pays the price of @fig:gds-soft. Can you invent rules so that copper ends with the sulfur?
