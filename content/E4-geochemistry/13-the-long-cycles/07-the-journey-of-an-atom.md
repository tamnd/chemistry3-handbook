---
title: The journey of an atom
---

**Not yet tested by a person.** This is a game on paper for one to six people. You need a pencil and about 20 minutes. The time is a guess.

You are an atom of carbon. You do not choose your way. A list of digits does it for you.

::: lab lab:lng-the-journey-of-an-atom (The journey of an atom) {kind=activity materials=none}

*The question.* One move of this game is ten million years. In thirty moves, how many do you spend in stone?

*Before you start.* Guess: ______ of 30.

*The board* is @fig:lng-lab-board. You begin at place 1, in the air and the sea. For each move read the next digit of your row.

| You are at | Your digit | You go to |
| :--- | :--- | :--- |
| 1 air and sea | 0 to 7 / 8 or 9 | 2 / 4 |
| 2 limestone on the sea floor | 0 / 1 / 2 to 9 | 5 / 3 / you stay |
| 3 limestone on land | 0 / 1 to 9 | 1 / you stay |
| 4 black mud | 0 / 1 to 9 | 1 / you stay |
| 5 in the plate | 0 to 4 / 5 to 9 | 6 / 7 |
| 6 a volcano | any | 1 |
| 7 the deep mantle | 0 / 1 to 9 | 6 / you stay |

: The rules. We invented the chances so that a round takes some hundred million years. They are not measured.

| Row | Digits |
| :--- | :--- |
| A | 44232 32218 34062 90421 47624 53789 |
| B | 65651 59478 92778 24328 54574 94629 |
| C | 78393 35216 76060 32774 26453 58293 |
| D | 73909 90599 52432 81321 69880 75180 |
| E | 24164 49917 85005 52788 87334 06822 |
| F | 46346 93539 46356 05671 10904 37786 |

: Six rows of 30 digits, drawn by a computer.

*What you do.*

1. Take a row. Each person takes another one.
2. Move thirty times. Write the number of the place after each move.
3. Count how often you were in stone. Places 2, 3, 4, 5 and 7 are stone. Places 1 and 6 are not.
4. Tell your journey aloud, in five sentences, as "I". Where was the longest wait? Did you ever see a volcano?

*Questions.*

- *(a)* How many of the 30 moves were in stone, for you and for the others?
- *(b)* Who came back to the air and the sea, and how often?
- *(c)* Rows B and E never pass a volcano. What would a person say about the wheel who followed only the atom of row B?
- *(d)* The game gives the air and the sea a larger share than @sec:lng-stores does. Which rule is to blame?
- *(e)* Change one rule so that the Earth has no plates that dive. What happens to all atoms in the end?
:::

::: figure fig:lng-lab-board {fig=e4-13-lab-board width=1}
The board. With each digit that stands at no arrow, the atom stays where it is.
:::

## Compare

Our program played all six rows.

| Row | Moves in stone | Back in air and sea | Volcanoes | At the end |
| :--- | ---: | ---: | ---: | :--- |
| A | 27 | 2 | 1 | sea floor |
| B | 30 | 0 | 0 | limestone on land |
| C | 27 | 2 | 1 | sea floor |
| D | 26 | 3 | 1 | air and sea |
| E | 29 | 1 | 0 | deep mantle |
| F | 28 | 1 | 1 | sea floor |

*(a)* From 26 to 30. When a program adds up all possible journeys with their chances, the mean is 27.2 of 30.

*(b)* All but B. In the mean over all journeys an atom comes back twice in 300 million years, and 7 in 100 never do.

*(c)* The atom of row B goes into limestone and rests there. Whoever follows it says "There is no wheel. Carbon goes into stone and stays." The atom of row D has seen the plate, a volcano, black mud and a mountain. No single atom shows the wheel. Many together do.

*(d)* The rule that a move is ten million years for each place. An atom stays in the air and the sea for half a million years only (@ex:lng-air-and-sea-run-dry), but in the game it has to wait there for a whole move. So the game gives it twenty times too much.

*(e)* Leave out the digit 0 at place 2. Then nobody comes to a volcano any more. Limestone on land and black mud still give some atoms back. But if no plate moves, nothing lifts the sea floor onto the land either, so the digit 1 goes as well. In the end all atoms sit in place 2, and the air is empty. @exr:lng-planet-without-plates asks what this does to a climate.

**What it does not show.** Real chances are not the same at all times. When a large sea closes, much limestone gets into the depth at once. And no atom sits in a queue with ten million years on its ticket. A digit is our way to say "one in ten in such a time".

**Change one thing.** Make a row of your own: write thirty digits down as they come to your mind. Then count your zeros. A fair row has three on average. A row without zeros brings no atom back from stone.
