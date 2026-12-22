---
title: Ten pours of your own
---

**Not yet tested by a person.** We planned this lab on paper. No person has poured the water yet, and each mass that we print here is simulated.

## The question

The chapter began with ten pours that a computer made up. Now it is your turn, with your own jug. How good is its line for 100 mL? And if you measure the same 100 mL with a syringe in ten strokes, does that help, or do you only make ten errors in place of one?

Write down your guess before you start: my ten pours will lie typically ______ g from their mean, and the mean will be wrong by ______ g.

::: lab lab:wei-ten-pours (Ten pours of your own) {kind=home kit=kitchen,pharmacy,measuring materials="water, measuring-jug 1 piece, pocket-scale 1 piece, syringe 1 piece, safety-glasses 2 pieces"}

You measure 100 mL of water ten times with a jug and five times with a syringe, and a scale judges each of them, as in @fig:wei-lab-pours-setup. The lab takes about an hour.

::: safety

Read this first. The lab uses only water, but a syringe, a scale and a wet floor can each cause trouble.

- **Wear:** safety glasses, you and anybody who helps, because a syringe that is pushed hard squirts.
- **The jug:** take one of plastic, because wet hands drop things and broken glass cuts.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children, because they can choke on it. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **The scale:** use one that runs on a battery, and keep water away from every socket. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** a pocket scale or a kitchen scale can have a button battery in it. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the jug and the cup with soap.
- **If something goes wrong:** when somebody chokes or has swallowed a part or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Measuring jug of plastic | a line for 100 mL |
| Pocket scale | a step of 0.01 g or 0.1 g; it carries 150 g or more |
| Cup on the scale | plastic, light, and with room for 150 mL |
| Syringe of 10 mL, without a needle | marks at each 0.2 or 0.5 mL |
| Plastic bowl with a litre of water | it has stood in the room for an hour |
| Card, half black and half white | as in @fig:wei-card-behind |
| Paper towels, paper, pencil | the towels lie under everything |

You have a kitchen scale that shows whole grams? It is good enough for the jug. For the syringe it is not, and that is worth seeing too.

::: figure fig:wei-lab-pours-setup {fig=f2-04-lab-ten-pours-setup width=1}
The two ways to the same 100 mL. Left: the jug stands on the table, the card stands behind it, and the eye is as high as the line. Right: the syringe empties into the cup, ten strokes for one run.
:::

**The jug, ten times.**

1. Fill the jug to the line once, pour the water into the cup and empty the cup. This pour does not count. It makes the jug as wet as it will be before each of the others.
2. Put the cup on the scale and press the button for zero. The drops in it now belong to the cup.
3. Fill the jug to the line for 100 mL. It stands on the table, and you go down until your eye is level with the line. Hold the card behind the jug and read the lowest point.
4. Pour the water into the cup, and count to five while the jug drips. Do the same each time.
5. Read the display when it is at rest, and write the mass down to 0.1 g. Then empty the cup.
6. Go back to step 2 until you have ten numbers.

Every pour counts, also one that you do not like. If water runs down the outside of the jug, write that beside the number. Do not compute anything before number ten, because a hand that knows the mean starts to aim at it.

**The syringe, five times.** Draw water in past the mark. Turn the tip up, away from your face and from everybody else, tap until the air is at the tip. Then push slowly until the edge of the plunger stands at 10 mL, as in @fig:wei-syringe. Now empty it into the cup in one steady push. Ten strokes are one run. In the first run read the display after each stroke, so that you can find the mass of each. In the other four runs you only need the last number. Set the scale to zero before each run.

:::

## What you see, what the particles do, what the symbols say

**You see:** the line on the jug stays where it is, and the display ends on another number each time.

**The particles:** a layer of water 1 mm high in a jug that is 100 mm wide has about $2.6\times10^{23}$ molecules. No eye sees whether it is there. In a syringe that is 15 mm wide, the same millimetre has 44 times fewer.

**The symbols:** the water has two faults to tell you about. The spread is the standard deviation $s$ of your numbers. The lean is their mean minus the true value:

$$ b = \bar{m} - \qty{99.7}{g}. $$ {#eq:wei-lean-of-a-jug}

Where do the 99.7 g come from? They are what a scale shows for 100 mL of water in a warm room. The density of water and the push of the air together give 99.8 g at 18 °C and 99.6 g at 26 °C.

## The analysis

For the jug we foretell a spread of 1 to 3 g, and for the runs of the syringe a spread of about 0.3 g. What we cannot foretell is the lean, because nobody knows your jug.

1. Draw all numbers as dots over one line of grams, the jug above and the syringe below. Mark 99.7 g.
2. **Mean and spread.** Compute $\bar{m}$ and $s$ for the jug, and again for the five runs of the syringe.
3. **Is the lean real?** A mean of $n$ numbers has a typical error of $s/\sqrt{n}$. Divide the lean by it. With 1 or less you have found nothing. With 3 or more it is the jug, and not chance.
4. **Ten strokes.** From the first run, compute the standard deviation $s_1$ of the single strokes. Ten strokes that know nothing of each other should spread by $\sqrt{10}\,s_1$, which is only three times as much and not ten times. Do your five runs agree? Five numbers give a spread that is uncertain by about a third.
5. **The lean of the syringe.** If you read the plunger a little wrong, you do it in each stroke. Such errors do not cancel. They add up ten times. So divide the lean of a run by ten, and you have the lean of your eye in one stroke.
6. **Repair the jug.** Its line holds $V = \qty{100}{mL}\times\bar{m}/\qty{99.7}{g}$. Write this number on the jug.

@fig:wei-lab-pours-result shows how it can look. The program put the line of the jug 2.4 mL too low, and it gave a stroke of the syringe 9.94 g on the average, where 9.97 g would be right.

::: figure fig:wei-lab-pours-result {fig=f2-04-lab-ten-pours-result width=0.9}
A simulated result, with a fixed start of the random numbers. Upper row: ten pours with the jug. Lower row: five runs of ten strokes. The triangles mark the means, and the dashed line is 99.7 g.
:::

| | Simulated | Yours |
| --- | --- | --- |
| Jug: mean of ten, g | 97.4 | |
| Jug: spread $s$, g | 1.6 | |
| Jug: lean $b$, g | −2.3 | |
| Jug: $s/\sqrt{10}$, g | 0.5 | |
| Syringe: mean of five runs, g | 99.3 | |
| Syringe: spread of the runs, g | 0.34 | |
| Syringe: lean $b$, g | −0.4 | |
| Syringe: spread of one stroke $s_1$, g | 0.08 | |
| $\sqrt{10}\,s_1$, g | 0.25 | |

In the simulation the lean of the jug is almost five times the error of its mean. So the jug has been caught, and the note on it says "100 is 97.7". The syringe is better in both ways, although it needed ten strokes. Its lean is 2.4 times the error of its mean. Is that enough? It is a suspicion and not yet a verdict, and five more runs would be a good idea.

What did the kitchen scale with whole grams see of all this? The jug, nearly as well. The five runs of the syringe would have been 100, 99, 100, 99 and 99.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The display shows an error, or nothing.** Cup and water are too heavy for the scale. Look on its back for the greatest load, and take a lighter cup. An empty battery does the same. Change it where no small child is, close the lid again at once, and take the old battery to a collection point.
- **The scale switches itself off during a run.** Many pocket scales do this after a minute or two. The zero is lost, so begin the run again. For a syringe you can write down two halves of five strokes.
- **The mean is far too high, by 5 g or more.** Did you pour in one more time than you wrote down? Or did you read another line, for flour or sugar?
- **The numbers climb from the first to the last.** The scale is drifting, or your hand is learning. Check the zero with the empty cup after each pour.
- **A run is 1 g too low.** Air stayed in the barrel, or you lost count of the strokes. If it is 10 g, it was the count.

## Change one thing

- Fill the jug standing up, without the card, and pour ten times more. Which of the two changes, the spread or the lean?
- Test the line for 200 mL in two halves, if your scale does not carry so much. Is it wrong by the same number of millilitres, or by the same percent? What would each answer say about the jug?
- Which is better for 100 mL, ten strokes with the syringe of 10 mL, or a hundred strokes with one of 1 mL? This one needs only paper: work it out with the numbers of your own strokes. Think of the lean as well as of the spread.
