---
title: A Line With Two Humps
---

First the numbers, and only the numbers. We do not explain anything on the next pages. We draw.

## From the gas into water {#sec:hmp-into-water}

::: figure fig:hmp-three-views {fig=i2-07-three-views-ion-goes-in-water width=1}
A nickel ion goes from the gas into water, in three views. The number on the right is counted with the hydrogen ion in water as zero, see below.
:::

Take one mole of nickel ions that fly about singly in a gas, far from each other and from everything else. Nobody has such a bottle, but one can think of it. Now let them go into a large amount of water. Each ion pulls six water molecules close, and more of them gather further out. All this sets heat free, and a great deal of it.

You cannot do this in a glass. You can compute it from two things that were measured in other ways.

::: figure fig:hmp-cycle {fig=i2-07-where-the-numbers-come-from width=1}
Nickel metal is the common start. The way up to the ion in the gas is known, and so is the way to the ion in water. The long arrow is their difference. Data: [@wagman1969].
:::

@fig:hmp-cycle shows the detour. From a piece of nickel to the ion in the gas it takes 2930.1 kJ/mol. (Turn the metal into a gas, take one electron off, take a second one off, and add.) From the piece of nickel to the ion in water the book gives $-54.0$ kJ/mol. So from the gas into the water the ion comes down by
$$2930.1 - (-54.0) = \qty{2984.1}{kJ/mol}.$$

We shall call this the *heat given out in water*, and write it as a positive number. More heat given out means a point further up. Many books write the same thing with a minus sign, and then their humps hang down.

There is one catch, and you should know about it. Nobody can put positive ions into water without negative ones. So a table of heats needs an agreement: the hydrogen ion in water gets the number zero. This agreement adds the same fixed amount to each ion with the charge 2+. The 2984 is therefore not the heat of nickel by itself, and a sentence such as "four percent of 2984" has no meaning. But if you compare two metals, the fixed amount falls out. That is why we compare metals with each other in this chapter, and nothing else.

## Eight points {#sec:hmp-eight}

Here is the row. The heats of formation are in the book in kcal/mol, and we have turned them into kJ/mol. (One kcal is 4.184 kJ.)

| Ion | d electrons | To the ion in the gas | To the ion in water | Heat given out in water |
| --- | --: | --: | --: | --: |
| $\ce{Ca^2+}$ | 0 | 1925.9 | −542.8 | 2468.7 |
| $\ce{Cr^2+}$ | 4 | 2653.5 | −143.5 | 2797.0 |
| $\ce{Mn^2+}$ | 5 | 2519.2 | −220.7 | 2739.9 |
| $\ce{Fe^2+}$ | 6 | 2752.2 | −89.1 | 2841.4 |
| $\ce{Co^2+}$ | 7 | 2841.6 | −58.2 | 2899.8 |
| $\ce{Ni^2+}$ | 8 | 2930.1 | −54.0 | 2984.1 |
| $\ce{Cu^2+}$ | 9 | 3054.0 | 64.8 | 2989.3 |
| $\ce{Zn^2+}$ | 10 | 2782.7 | −153.9 | 2936.6 |

All in kJ/mol at 25 °C [@wagman1968; @wagman1969; @parker1971]. The last digit can be off by one, because we rounded at the end.

::: figure fig:hmp-eight {fig=i2-07-eight-points width=1}
The last column of the table, against the number of d electrons. Three places are empty.
:::

Why are there three empty places? Scandium is at home with the charge 3+. Titanium(II) and vanadium(II) stand in the book as ions in the gas, but there is no heat for them in water [@wagman1971]. An empty place is better than an invented point. For vanadium you will fill it yourself in the next section, and we shall say what this is worth.

Look at the points for a moment before you read on. Is there anything that you would not have expected? Chromium gives out *more* heat than manganese, its neighbour on the right. Nickel and copper give out more than zinc, though zinc is the last in the row. If only the size decided, neither should happen.

## The pencil {#sec:hmp-pencil}

Now lay a line. But through which points?

One could lay it through all eight as well as possible. Then half of the points would lie above it and half below, and the line would tell us nothing. We want a line that shows what the ions would do *without* the thing that we are looking for. So we need points where that thing is zero. From the opening page you have a suspicion: calcium, manganese, zinc. Follow it for now. The reason comes in @sec:hmp-count.

::: figure fig:hmp-lay-the-line {fig=i2-07-lay-the-line width=1 interactive=lay-the-line}
Above, the points with one line from calcium to manganese and one from manganese to zinc. Below, how far each point lies above the lines. In the moving figure you lay the line yourself. (It works with whole numbers, so a value can differ by one.)
:::

It takes two lines, with a small bend at manganese. The first climbs by $(2739.9 - 2468.7)/5 = 54.2$ kJ/mol for each electron, the second by $(2936.6 - 2739.9)/5 = 39.3$. What is left over the lines stands in the lower part of @fig:hmp-lay-the-line.

::: example ex:hmp-read-nickel (How far is nickel above the line?)
*The question.* Read the hump of nickel from the two ends of its line.

*The line.* Nickel has eight d electrons, three more than manganese. The line there is at $2739.9 + 3 \times 39.34 = 2857.9$ kJ/mol.

*The distance.* $2984.1 - 2857.9 = 126$ kJ/mol.

*The others.* In the same way you get 111 for chromium, 62 for iron, 81 for cobalt and 92 for copper.

*What it says.* Water holds nickel(II) by 126 kJ/mol more strongly than one would think from the line of its neighbours. How sure is this number? The book says that a value is uncertain by 2 to 20 units in its last figure. For the iron ion in water this means between 0.8 and 8 kJ/mol. A later edition of the tables [@wagman1982] moves the five humps by 3 kJ/mol at most. So do not trust the last digit, and trust the hump.
:::

Two humps, then. One we see only in part, with its slope at chromium. The other is complete: iron, cobalt, nickel, copper, up and down again. The top is at nickel.

::: figure fig:hmp-check-hump {fig=i2-07-check-read-the-hump width=1}
The right half of the row on a finer grid. The lines of the grid are 20 kJ/mol apart.
:::

::: check chk:hmp-read
Look at @fig:hmp-check-hump and use nothing else.

1. How far above the pencil line are iron, cobalt and copper? Read them to about 5 kJ/mol.
2. Copper has the highest point of all. Is its hump the largest?
3. Two neighbours in the row have points at almost the same height. Which?
4. A friend moves the whole table up by 100 kJ/mol, by another agreement about the hydrogen ion. Which of your answers change?
:::
