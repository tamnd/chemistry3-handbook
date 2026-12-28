---
title: Who Went Where?
---

**Not yet tested by a person.** This lab needs a pencil, a calculator, four coloured pencils and about 45 minutes. The time is a guess. So far only a program has done it.

Ten elements, two columns of numbers and one friend. You find out who left, you guess where to, and then you compare with the periodic table. Two of the ten will not behave.

::: lab lab:gds-who-went-where (Who went where?) {kind=data data=E4/crust-and-chondrite materials=none}

*The question.* Can you read the class of an element from what the crust has lost?

*Before you start.* Colour the boxes of the ten elements in your own copy of a periodic table, as @fig:gds-table would have it, but from memory. Then guess: the *smallest* factor of the ten belongs to ______.

| Element | Crust in ppm | CI chondrite in ppm |
| :--- | ---: | ---: |
| potassium | 20,900 | 544 |
| titanium | 5700 | 442 |
| calcium | 41,500 | 9148 |
| magnesium | 23,300 | 95,600 |
| chromium | 100 | 2616 |
| iron | 56,300 | 185,000 |
| nickel | 75 | 11,180 |
| gold | 0.004 | 0.150 |
| copper | 55 | 133 |
| sulfur | 260 | 51,800 |
| *aluminium* | 82,300 | 8470 |

: The numbers for the lab, from [@parker1967; @lodders2025]. Aluminium is the friend.

*What you do.*

1. Divide the two numbers of aluminium. Write the result at the top of your sheet. You will need it ten times.
2. For each element divide the crust by the chondrite, and then divide by the number of step 1. Keep two digits.
3. Put the ten factors in order, from large to small.
4. Draw a line between 0.1 and 1. Write *kept* above it and *lost* below it.
5. Colour each element with its class from the table.
6. Compare. What do you expect for a green element, and what for all the others? Mark each one that does not fit.

*Questions.*

- *(a)* Which factors do you get?
- *(b)* Which two elements do not fit, and what is wrong with them?
- *(c)* Look for both on the ladder of oxides (@fig:gds-ladder). Can they be in the core?
- *(d)* The rock of the whole Earth has 23.4 percent magnesium and 2.36 percent aluminium. Compute the factor of magnesium for this rock. What do you learn?
- *(e)* Two of the lost elements have a second reason, besides the metal, to be missing. Which reason, and for which element does it surely not count?

*What we found with a program.*

*(a)*

| Element | Factor | Class | Does it fit? |
| :--- | ---: | :--- | :--- |
| potassium | 4.0 | rock | yes |
| titanium | 1.3 | rock | yes |
| calcium | 0.47 | rock | yes |
| copper | 0.043 | sulfur | yes |
| iron | 0.031 | iron | yes |
| magnesium | 0.025 | rock | *no* |
| chromium | 0.0039 | rock, disputed | *no* |
| gold | 0.0027 | iron | yes |
| nickel | 0.00069 | iron | yes |
| sulfur | 0.00052 | sulfur | yes |

: The ten factors in order.

*(b)* Magnesium and chromium. They are green, and nevertheless most of them is missing, chromium even more than copper.

*(c)* No, or hardly. Both oxides are far below iron: −569 and −351 kJ for one mole of oxygen atoms, against −245. Metallic iron does not get their oxygen. (In great heat some chromium may have gone, and this is why it is disputed.)

*(d)* $(23.4/9.56)/(2.36/0.847) = 0.88$. Nearly all the magnesium is in the rocks of the Earth. But it is in the *mantle*, and the crust did not take it along. This is the second door of @sec:gds-two-doors.

*(e)* They may have been lost as gases. For sulfur this counts, and in part perhaps for copper. It does not count for gold and nickel, and surely not for calcium or titanium, which are not lost at all.

*What it does not show.* The factor compares the crust with the building material and does not know about the mantle. "Lost for the crust" is all that it can say. Your last step, *into the core*, came from the ladder and not from the factor.
:::

**Change one thing.** Take magnesium as the friend, and compute all again. Which elements now look as if the crust had kept them? Is the order of the list still the same?
