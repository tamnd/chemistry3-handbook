---
title: Which coin does not belong?
---

**Not yet tested by a person.** We planned this lab on paper. No person has weighed the twenty coins yet, and each mass that we print here is simulated.

## The question

You have a heap of coins with the same number on them. Do they all belong to one heap?

From the outside you cannot tell. The scale gives you twenty numbers, and one or more of them may lie far from the rest. Then you do what this chapter has done on paper. You mark the far ones by a rule that you wrote first, and you look for the cause. And here, for once, there is a good chance to find it, because each coin has its year on it.

Write down your guess before you start: ______ of my twenty coins are far ones, because ______.

::: lab lab:odd-coins (Which coin does not belong?) {kind=home kit=kitchen,measuring materials="coin 20 pieces, pocket-scale 1 piece, magnet 1 piece"}

You weigh twenty coins of one kind, find the far ones and look for the cause. It takes less than an hour.

::: safety

Read this first. Nothing here is hot or poisonous, but three things on your table are dangerous for a child who swallows them.

- **Who is there:** no small child, none under six years, and no pet is in the room. A child under twelve works with an adult beside it. Clear the table before you let the small ones in.
- **Wear:** nothing special. Nothing here can splash or jump into an eye, so the safety glasses can stay in the box.
- **The coins:** a coin never goes into the mouth, because it can block the throat. Count the coins before the lab and after it, and write both numbers down. Nobody cuts, heats or scratches a coin.
- **The magnet:** some coins have steel in them. A magnet and a piece of steel can pull at each other through the walls of the gut and hurt it badly [@poisoncontrolmagnets2026]. So take one large, weak magnet from the door of a fridge, never a small strong one, and never two. Count it with the coins.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** nothing. The coins go back into the purse and the magnet back to its door. Wash your hands, because coins have been in many hands.
- **If something goes wrong:** when somebody has swallowed a coin, a magnet or a battery, or perhaps has, call the emergency number of your country at once and go to a hospital. Do not wait for pain. Do not make the person vomit. Write the number here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Twenty coins of one kind | the smallest coin of your country is often the best; take them as they come, old and new |
| Pocket scale | a step of 0.01 g |
| Magnet | one, large and weak |
| Sheet of paper with twenty fields, numbered from 1 to 20 | one field for each coin |
| Pencil and a table with twenty rows | columns for number, mass, second mass, year, magnet |

**Before.**

1. Count the coins. Mix them, and put one on each field of the sheet. Do not look at the years yet. A person who knows which coin is odd reads the scale with other eyes.
2. Write your rule above the table: "I call a coin far when it lies more than 3.5 widths from the median. The width is 1.4826 MAD." And write: "No coin is left out for its mass."

@fig:odd-lab-sheet-of-fields shows how the table looks at step 3.

::: figure fig:odd-lab-sheet-of-fields {fig=f3-10-lab-sheet-of-fields width=1}
The third coin is on the scale, and its field on the sheet is empty until it goes back. The rule stands above the table, and the columns for the second mass, the year and the magnet stay empty for now. The displays are those of our simulated coins.
:::

**Weigh.**

3. Switch the scale on and wait five minutes. For each coin, set the scale to zero, lay the coin on the middle of the plate, wait until the display rests, and write down all its digits. Then put the coin back on its field.
4. Find the median, the MAD and the far coins (see "The analysis" below).
5. Weigh each far coin a second time, and also two that are not far. Now you know if the mass belongs to the coin or to a slip of yours.

**Look for the cause.**

6. Read the years and write them into the table.
7. Move the scale to the side. Hold the magnet over each coin, close to it, and write "hangs" or "stays".
8. Count the coins and the magnet.

:::

## Our twenty

If you have no scale, or if your coins are all alike, work with ours. They are cents of the United States from a computer, in the order of the weighing, in grams:

| Coins | | | | | |
| --- | --- | --- | --- | --- | --- |
| 1 to 5 | 2.47 | 3.10 | 2.48 | 3.06 | 2.57 |
| 6 to 10 | 2.48 | 2.44 | 2.53 | 2.51 | 2.49 |
| 11 to 15 | 2.47 | 2.47 | 2.49 | 2.55 | 2.56 |
| 16 to 20 | 3.06 | 2.42 | 2.50 | 2.43 | 2.50 |

The years come later, as in your own lab.

## The analysis

1. **The dots.** Draw a line with a scale of grams and put a dot on it for each coin. Look at it before you calculate.
2. **The middle and the width.** Put the masses in order. The median lies between the 10th and the 11th. Then find the MAD with @eq:odd-mad and the width with @eq:odd-robust-s.
3. **The far ones.** How many widths from the median does each coin lie? Mark those beyond 3.5.
4. **The other way.** Compute the mean, $s$ and $G$ with @eq:odd-grubbs. For twenty readings the limit at 5 percent is 2.71. Does the test mark the same coins?

For our coins the median is 2.495 g, the MAD is 0.030 g and the width is 0.044 g. Three coins lie far out, at 12.7, 12.7 and 13.6 widths (@fig:odd-lab-coins-on-a-line).

::: figure fig:odd-lab-coins-on-a-line {fig=f3-10-lab-coins-on-a-line width=1}
Twenty simulated coins. The bar goes one width to each side of the median. The mean stands to the right of the heap, where there is no coin.
:::

And the test of Grubbs? The mean is 2.58 g, $s = 0.22$ g, and so $G = (3.10 - 2.58)/0.22 = 2.40$. This is below 2.71. The test finds nothing, although a child would point at the three dots. They hide each other (@sec:odd-masking). With one old coin among nineteen new ones, $G$ would be about 4, and with two about 2.9. The third one makes the test blind (@fig:odd-lab-goes-blind).

::: figure fig:odd-lab-goes-blind {fig=f3-10-lab-goes-blind width=0.8}
How far a heavy coin lies from the mean of twenty, in units of $s$, when one to five of them are heavy. Computed for two kinds of coins without any scatter. The more heavy coins there are, the less the test sees.
:::

## Now the years

These are the years of our coins, in the same order:

| Coins | | | | | |
| --- | --- | --- | --- | --- | --- |
| 1 to 5 | 2021 | 1979 | 2007 | 1975 | 1984 |
| 6 to 10 | 2007 | 1987 | 1999 | 2014 | 1989 |
| 11 to 15 | 2010 | 1996 | 2013 | 2011 | 2011 |
| 16 to 20 | 1970 | 2000 | 1983 | 2014 | 1990 |

The three far coins are the three oldest (@fig:odd-lab-years). The masses do not climb slowly with the age, as they would if coins gained or lost metal in the purse. There is one step, and it lies between 1979 and 1983.

::: figure fig:odd-lab-years {fig=f3-10-lab-years width=1}
The same coins against their years. On each side of 1982 the masses are level. The far coins are no slips of the scale. They are another kind of coin.
:::

This is a cause, and you can check it in a book. Until September 1982 the cent was 95 percent copper, with 3.11 g. Since October 1982 it is zinc under a thin skin of copper, with 2.50 g [@wikipediapennyus2026]. We put these two masses into the simulation, together with a scatter of 0.03 g. A cent of 1982 can be of either kind, and the scale tells you which.

So what do you report? One mean of 2.58 g describes no coin at all. There are two heaps, and each gets its own line: 17 newer coins with the mean 2.49 g and $s = 0.04$ g, and 3 older ones with the mean 3.07 g and $s = 0.02$ g. No coin was thrown away. The heap got a second name.

## What you see, what the particles do, what the symbols say

**You see:** two coins of the same size and colour, and one is a fifth lighter.

**The particles:** a zinc atom is a little heavier than a copper atom. It has 65.4 against 63.5 atomic mass units. So if the new coin had as many atoms as the old one, it would be the heavier one. It must have fewer, and you can count them:

$$ N_\text{old} = \frac{\qty{3.11}{g}}{\qty{63.64}{g/mol}}\times\qty{6.022e23}{mol^{-1}} = 2.94\times10^{22}, $$

$$ N_\text{new} = \frac{\qty{2.50}{g}}{\qty{65.33}{g/mol}}\times\qty{6.022e23}{mol^{-1}} = 2.30\times10^{22}. $$

The two molar masses are the means of each mixture. Both coins are 19.05 mm wide and 1.52 mm thick [@wikipediapennyus2026]. So where the old coin has 100 atoms, the new one has 78. In zinc the atoms take more room (@fig:odd-lab-same-size).

::: figure fig:odd-lab-same-size {fig=f3-10-lab-same-size width=0.8}
An old and a new cent, and a square of the same size from each, drawn flat. It has 81 atoms in copper and 64 in zinc, and the dots have the ratio of the whole coins. Not to scale: a real coin has about $10^{22}$ atoms.
:::

**The magnet:** in the steel of some coins, the iron atoms are small magnets that line up when a large one comes near. In copper and zinc nothing lines up, and you feel no pull.

**The symbols:** $G$ asks how far a coin lies from the mean, and $s$ is its ruler. The median and the MAD ask how far it lies from the heap. For one far coin both see it. For three only the second does.

## Compare with other countries

A scale does not see everything. The British penny changed in 1992 from bronze to steel under a skin of copper, and its mass stayed at 3.56 g [@wikipediapennyuk2026]. Weigh twenty of them, and you find one heap and no far coin. Then the magnet comes, and some hang on it and some do not (@fig:odd-lab-magnet).

::: figure fig:odd-lab-magnet {fig=f3-10-lab-magnet width=1}
Four coins at the scale and at the magnet, with the masses from their descriptions [@wikipediapennyus2026; @wikipediapennyuk2026]. The scale tells the two cents apart, and the magnet does not. For the two pennies it is the other way round.
:::

So "no outlier" means no outlier in this one property. A coin that does not belong can sit in the middle of the heap.

The coin of 1 euro cent is steel under copper in all years, with 2.30 g [@wikipediaeurocent2026]. If you have twenty of these, you expect one heap, and all of them hang. This is a result too. Write down the median, the width and "no coin beyond 3.5 widths".

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The MAD is zero.** The step of your scale is too coarse, and more than half of the coins show the same number. Then every other coin is "far" by your rule. Put five coins on the scale at a time, or work with our numbers.
- **A far coin comes back to the heap in the second weighing.** Then the coin is good, and the first reading was a slip. Perhaps the coin touched the table, or the zero was old. You know the cause now. Report both readings and say which one you use.
- **The masses climb or fall in the order of the weighing.** The scale drifts. Set it to zero before each coin.
- **A coin is far, and neither the year nor the magnet explains it.** Look at it closely. It may come from another country, or it is badly worn or dirty. If you find nothing, say so. It stays in the table with the remark "far, no cause found".

## Change one thing

The safety box holds for these too: count the coins, one weak magnet, no small child in the room.

- Weigh one coin of the heap twenty times, in place of twenty coins once. Is the width smaller? The difference belongs to the coins and not to the scale.
- Take away the far coins one by one, the farthest first, and compute $G$ after each step. When does the test wake up?
- Sort the coins by touch and colour first, with the years covered. Then compare with the scale. How many did you get right?
