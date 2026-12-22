---
title: Drop by drop
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the numbers that we print here are simulated.

## The question

What is the smallest thing that your kitchen scale can see? One drop of water lands in a cup, and most kitchen scales show nothing. The drop is there all the same. So how many drops must fall before the display moves, and can the scale tell you the mass of one drop after all?

Write down your guess before you start: my display will move after ______ drops, because ______.

::: lab lab:val-drop-by-drop (Drop by drop) {kind=home kit=kitchen,pharmacy,measuring materials="water, syringe 1 piece, coin 1 piece, measuring-jug 1 piece, safety-glasses 3 pieces"}

Two people do parts one and two in about half an hour. Part three needs three people and a quarter of an hour more.

::: safety

Read this first. Nothing here is poisonous, but small parts and water need care.

- **Wear:** safety glasses whenever the syringe is in use, also under "Change one thing". Each person at the table wears them, not only the one who pushes, because a syringe that is pushed hard squirts.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children, because they can choke on it. Take the cap off before you fill it, and never point the tip at a face. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **The coin:** a coin never goes into the mouth and stays away from small children, because they can choke on it. Do the lab where no child under six years is in the room. It is one coin, and it goes back into the purse at the end. Look that it is there. Wash your hands, since coins have been in many hands.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **The jug:** a jug of plastic is the better one. A glass jug stands in the middle of the table, and nobody carries it with wet hands.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup with soap.
- **If something goes wrong:** when somebody chokes or has swallowed a part, a coin or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.** A kitchen scale with steps of 1 g or 0.1 g. A cup, and a glass of water with the words "not for drinking" on it. A syringe of 5 or 10 mL. One coin. For part three, a measuring jug that you can see through, with lines on its side. Paper and a pencil for each person. @fig:val-lab-setup has the two places where you work.

::: figure fig:val-lab-setup {fig=f3-01-lab-setup width=1}
(a) The cup stands on the scale with some water in it, and the drops fall in one by one. (b) The jug stands on the table, and the eye is at the height of the water. Here the water stands at 4.6 steps.
:::

**Part one, the drops.**

1. Switch the scale on, wait until it shows zero, and leave it on for five minutes.
2. Put the cup on the pan, with two fingers of water in it. Do *not* press "tare". Some scales pull a slow change near zero back to zero, and then your drops would not count.
3. One person fills the syringe from the glass of water, holds it over the cup, tip down, and lets a drop fall about every two seconds. The tip touches neither the cup nor the water. The same person counts aloud.
4. The other person writes down the display after each drop. Go on to drop 60.

**Part two, the coin.** Take the cup away and press zero. Put the coin on the pan, read, write it down and take it off. Do this forty times. You may feel silly after the tenth time. That is a part of the lab.

**Part three, three people and a jug.**

5. Fill the jug so that the water stands somewhere between two lines. Count the lines from the bottom, and read in steps: 4.6 means six tenths of the way from line 4 to line 5.
6. Each of you goes to the jug, reads to a tenth of a step, and writes the number on their own paper. Nobody says a number, and nobody makes a face.
7. Pour a little in or out and read again. Do this for ten levels. Only then lay the three papers side by side.

:::

## What you see, what the particles do, what the symbols say

**You see:** the display stands still for a long time and then moves by a whole step at once. Nothing special happened in the cup at that moment.

**The particles:** a drop of 0.048 g has about $1.6\times10^{21}$ molecules. Each drop brings about as many as the one before it. The mass on the pan climbs evenly, and there is no jump in the water.

**The symbols:** the jump is in the rounding. The scale takes the mass $m$, divides it by its step $d$, and looks for the nearest whole number $n$. It shows $R = d \times n$. The display jumps when $m/d$ passes the middle between two whole numbers. @fig:val-lab-three-views has the three beside each other.

::: figure fig:val-lab-three-views {fig=f3-01-lab-three-views width=1}
Three views of drops 23 to 25 in our simulated run. (a) The display does not move at drop 24, and it jumps at drop 25. (b) Each drop brings the same small mass. (c) The rule that makes the jump.
:::

## The analysis

We foretell a drop of about 0.05 g. Then a scale with steps of 1 g jumps about once in 20 drops, and one with steps of 0.1 g about at each second drop. If your drops are larger or smaller, your number counts. The size of a drop depends on the tip.

1. **The stairs.** Draw the display against the number of drops. How high is one stair, and how many drops long? @fig:val-lab-stairs is our simulated run. The program made each drop 0.048 g on average.
2. **A drop from two jumps.** On our coarse scale the display jumped at drops 4, 25 and 46. From the first jump to the last the mass grew by two full steps, and that took 42 drops:
$$ \frac{\qty{2}{g}}{42} = \qty{0.048}{g}. $$
Do this with your own first and last jump.
3. **A drop from the beginning and the end.** You can also take the last display minus the first and divide by 60. In our run this is $(145 - 142)/60 = \qty{0.050}{g}$. Each of the two displays hides up to half a gram. So the difference can be wrong by almost 1 g, and the drop by almost 0.017 g. Why is the way with the jumps so much better? At a jump you know the mass to one drop, and in between you know it only to one step.
4. **The coin.** Look at your forty numbers. Are they all equal, or do they change between two neighbours? Write the result with the standard uncertainty that the step leaves, $0.29\,d$ by @eq:val-step. Somebody says: "Forty times the same, so the uncertainty is zero." What do you answer?
5. **The three readers.** @fig:val-lab-three-people shows how this can look. For each level compute the mean of the three readings, and how far each person lies from it. Do you find somebody who is nearly always above the others? Then compute the mean of the ten distances for each person.

::: figure fig:val-lab-stairs {fig=f3-01-lab-stairs width=1}
A simulated part one, with a fixed start of the random numbers. The same 60 drops fall on two scales. Brown: the mass on the pan. Blue: the display.
:::

::: figure fig:val-lab-three-people {fig=f3-01-lab-three-people width=0.85}
A simulated part three. Each dot is one level. The short red-brown lines are the means of the ten dots. The program gave each person the same scatter and the first one a habit of reading too high.
:::

| | Simulated | Yours |
| ------------------------------ | ----------- | ------- |
| Drops at which the 1 g scale jumped | 4, 25, 46 | |
| One drop from the jumps, 1 g scale, g | 0.048 | |
| One drop from the jumps, 0.1 g scale, g | 0.048 | |
| One drop from beginning and end, 1 g scale, g | 0.050 | |
| Mean distance of the first person, steps | +0.09 | |
| Mean distance of the second person, steps | −0.07 | |
| Mean distance of the third person, steps | −0.01 | |

In @fig:val-lab-three-people the first person is above the mean of the three at all ten levels. That is a habit and not chance, for ten throws of a coin show ten heads only once in about 1000 times. Is the first person wrong, then? The figure cannot tell. All three may be wrong together, and the mean of three habits is not the truth. If you find such a habit among yourselves, look at each other's eyes while you read. Who bends down to the height of the water, and who looks from above (@fig:val-eye-above)?

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The display never moves.** The scale takes the slow drops for a drift of its zero and removes them. Put more water into the cup first, so that the scale is far from its zero. If this does not help, lift the cup after every ten drops and put it back.
- **The scale switches itself off.** Many do this to save the battery. Let the drops fall a little faster, or note the number of drops and begin again from there.
- **The stairs are not equally long.** The drops were not equally large. This happens when you push hard and a thin stream comes out in place of drops.
- **The display goes back by one step.** The mass is close to a jump, and a draught decides. Wait for the next drop.
- **All three readers agree at all ten levels.** Did somebody see a number? If not, read to a twentieth of a step, and see how far that goes.

## Change one thing

- Hold the syringe at a slant. Are the drops still equally large? Foretell first, and count the drops from jump to jump.
- Weigh the coin with drops, as in @exr:val-letter-by-drops. By how much does this shrink the $0.29\,d$ of part two?
- Let the three readers talk before the ten levels and agree where the eye must be. Does the habit go away, and does the scatter?
