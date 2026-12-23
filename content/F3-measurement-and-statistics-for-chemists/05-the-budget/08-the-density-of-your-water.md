---
title: The density of your water
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the displays that we print here are simulated.

## The question

A kitchen jug has a line at 500 mL. How well do you know the density of the water that you measure with it? The water is not the question, because its density stands in a table. The question is your ±. You write it down *before* the first reading, and then the water tells you if your list was complete.

Write down your guess before you start: my density will differ from the table by less than ______ percent, because ______.

::: lab lab:bud-density (The density of your water) {kind=home kit=kitchen,pharmacy,measuring materials="water, salt 50 g, measuring-jug 1 piece, safety-glasses 2 pieces"}

You fill a jug ten times with water and five times with salt water. It takes about an hour. A child of six years or more can take part with an adult.

::: safety

Read this first. The lab uses water and table salt, and the trouble comes from wet floors, from the scale and from its battery.

- **Wear:** old clothes, and shoes that do not slip. In part three each person wears safety glasses, because salt water that splashes stings in the eye. The glasses stay on until the salt water is in the sink. A towel lies in front of the sink. Wipe up water on the floor at once, before the next filling.
- **The jug:** use one of plastic. The water has the temperature of the room, never hot.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. The jug is filled at the sink, never on the scale, and it is dried on the outside before it goes on the pan. In part three a bowl stands on the scale and water goes in: pour slowly from the jug, and wipe the pan at once if a drop falls on it. Do not put more on the scale than the largest load that is printed on it.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **The salt water:** nobody drinks it or tastes it. It is saltier than the sea, and too much salt can poison a person, above all a small one [@poisoncontrolsalt2026]. Label its bowl "salt water, do not drink", and keep it away from children and pets.
- **Throw away:** the plain water goes on the plants or into the sink. The salt water goes into the sink with plenty of water, and not on plants. Wash the jug, the bowls and the spoon with soap before they are used for food again.
- **In an eye:** rinse at once with a lot of running water, call the emergency number or the poison centre while you rinse, and do not stop until they tell you to.
- **If something goes wrong:** when somebody may have swallowed a battery, or cannot breathe, call the emergency number of your country at once. When a child has swallowed salt water, call the poison centre at once. Do not make the person vomit, and never give salt water to anybody. Write both numbers here before you start. Emergency: ______ Poison centre: ______

:::

**On the table.** A kitchen scale with a step of 1 g that can carry at least 1 kg. A plastic jug with a mark at 500 mL. A ruler, a teaspoon, a towel, a thermometer for the room. Two large bowls. Two litres of tap water that have stood in the room for an hour. For part three: 50 g of table salt and safety glasses.

**Part one, the budget.** You need a pencil, the ruler and the empty jug.

1. Measure how wide the jug is inside, at the height of the mark. For a width $w$ in centimetres, one millimetre of height holds $\pi w^2/4 \times 0.1$ cubic centimetres of water. With $w = 10$ cm this is 7.9 mL (@fig:bud-lab-parallax-jug).
2. Copy the table below without our numbers, and fill in what you know about each line. Turn each limit into $u_i$ with @eq:bud-flat, and give it in percent of 500 mL or 500 g.
3. Compute the total. Mark the lines that change from one filling to the next.

::: figure fig:bud-lab-parallax-jug {fig=f3-05-lab-parallax-jug width=0.9}
The same millimetre in two vessels. In a jug that is 10 cm wide it holds 7.9 mL, and that is 1.6 percent of 500 mL. In the narrow barrel of Chapter 4, 1.5 cm wide, it holds 0.18 mL.
:::

| Line | What we know | How do we know? | $u_i$, percent | Changes each time? |
| ------------------- | --------- | ------------------ | ------- | -------- |
| mark of the jug | ±10 mL | our guess | 1.15 | no |
| height of the water | ±1 mm, 7.9 mL | the eye, our guess | 0.91 | yes |
| factor of the scale | ±2 percent | our guess | 1.15 | no |
| steps of the display | 1 g, two times | read from the display | 0.08 | yes |
| temperature | 17 to 23 °C | our guess | 0.04 | no |
| **together, one filling** | | | **1.87** | |

These are our numbers for a jug that is 10 cm wide. Yours will be different, and yours count.

**Part two, the water.** @fig:bud-lab-setup shows the table.

1. Put the empty jug on the scale and write down its mass $J$.
2. Take the jug to the sink. Fill it to just below the mark, set it on a level place, and bring your eye to the height of the water. Add the last water with the teaspoon until the surface stands at the mark. Read at the lowest part of the surface.
3. Dry the outside of the jug and weigh it. Write down the display $D$. The water has the mass $D - J$.
4. Pour the water into the first bowl, so that you can use it again. You do not need to dry the inside. The drops that stay on the wall belong to the next filling, and $J$ is the mass of the dry jug.
5. Do this ten times. Before each filling, look if the empty scale shows zero. Do not compute a mean while you work.

::: figure fig:bud-lab-setup {fig=f3-05-lab-setup width=1}
The way of the jug: it is filled at the sink, dried on the outside, and only then weighed. The displays are simulated.
:::

**Part three, salt water.** Put on the safety glasses. Weigh 50 g of salt and 950 g of water into the second bowl, in two portions if your scale ends at 1 kg. Stir until you see no more salt. Rinse the jug with a little of this salt water, and pour the rinse into the sink. Then do steps 2 to 4 five times with the salt water.

:::

## What you see, what the particles do, what the symbols say

**You see:** ten numbers that differ by a few grams, although the line on the jug is the same each time. The salt water looks like water, and it is heavier.

**The particles:** one gram of water has $3.3\times10^{22}$ molecules. When you miss the line by one millimetre, you have added or lost about $2.6\times10^{23}$ of them. In the salt water a part of the water has made room for ions of sodium and chlorine. They have more mass for the room that they take.

**The symbols:** with the factor for the air of @eq:tru-air,
<!-- chb:allow U003 the factor 1.00105 has no unit -->
$$ \rho = \frac{D - J}{V} \times \qty{1.00105}{}. $$ {#eq:bud-jug}
Each letter has its line in the budget: $D$ and $J$ the steps and the factor of the scale, $V$ the mark and the eye. The temperature has a line and no letter. @fig:bud-lab-three-views has the three together.

::: figure fig:bud-lab-three-views {fig=f3-05-lab-three-views width=1}
Three views of the last spoon of water. The surface stands one millimetre too high, and this is almost 8 g more on the scale. No single molecule can tell you that it is one too many. The formula keeps $V$ at 500 mL, so the density comes out too large by 1.6 percent. Particles not to scale.
:::

## The analysis

We foretell what will come out, before anybody has done it. The height of the water and the steps change from filling to filling. Together they give 0.91 percent, or 4.6 g. So the ten masses should scatter by about 4.6 g. The mean of ten makes this smaller by $\sqrt{10}$, and all other lines stay. The total for the mean is then
$$ \sqrt{\qty{1.155}{}^2 + \qty{0.29}{}^2 + \qty{1.155}{}^2 + \qty{0.03}{}^2 + \qty{0.04}{}^2} = \qty{1.66}{} \text{ percent}. $$

Ten times the work took the total from 1.87 to 1.66 percent.

1. **The scatter.** Compute $s$ of your ten masses, and compare it with the foretold scatter. An $s$ from ten readings is uncertain by about a quarter of itself. If yours is twice as large as foretold, a line is missing. If it is half as large, you read better than one millimetre.
2. **The density.** Compute the mean and the density with @eq:bud-jug. Write the total of your budget behind it.
3. **The known value.** Look up your temperature in the table below. Does the value lie inside your range? Say it in one sentence.
4. **The salt water.** Compute its density twice: first with @eq:bud-jug, then as a ratio with @eq:bud-ratio. In the ratio only the eye and the steps are left, with ten fillings on one side and five on the other: $0.91 \times \sqrt{1/10 + 1/5} = 0.50$ percent. Which of the two results would you print?
5. **The next step.** Which line is the largest now? Say in one sentence what you would do with one more hour, and in a second one what you would do with 20 dollars.

| Temperature, °C | 10 | 15 | 20 | 25 | 30 |
| --------------------- | ------- | ------- | ------- | ------- | ------- |
| Density of water, g/mL | 0.9997 | 0.9991 | 0.9982 | 0.9970 | 0.9956 |

The values are from [@nistfluid2026]. From 10 to 30 °C they change by 0.4 percent. A jug cannot see that (@fig:bud-lab-temperature).

::: figure fig:bud-lab-temperature {fig=f3-05-lab-temperature width=0.85}
The density of water between 10 and 30 °C, and the total of the budget for ten fillings, 1.66 percent on each side. The bend of the curve is lost in the band. Data: [@nistfluid2026].
:::

@fig:bud-lab-ten-fills has our simulated run. The program was given a jug whose mark is 4 mL too low, a scale that shows 1.5 percent too much, and an eye that scatters by 4.2 mL.

::: figure fig:bud-lab-ten-fills {fig=f3-05-lab-ten-fills width=0.95}
A simulated run: ten fillings with water and five with salt water. The bars at the side show the scatter that the budget foretells for one filling. The dashed lines are what a perfect jug and a perfect scale would show.
:::

| | Simulated | Yours |
| ------------------------------------ | --------------------- | ------- |
| Mass of the water, ten fillings, g | 507, 508, 502, 499, 497, 502, 498, 496, 503, 503 | |
| Mean, g | 501.5 | |
| $s$, g (foretold: 4.6) | 4.0 | |
| Density of the water, g/mL | 1.004 ± 0.017 | |
| Value of the table at 20 °C, g/mL | 0.998 | |
| Mass of the salt water, five fillings, g | 522, 516, 520, 520, 513 | |
| Mean, g | 518.2 | |
| Density of the salt water by itself, g/mL | 1.037 ± 0.017 | |
| Density of the salt water by the ratio, g/mL | 1.031 ± 0.005 | |

In this run the value of the table lies well inside, and the scatter fits the budget. For the salt water a long table has 1.034 g/mL at 20 °C (@ex:bud-salt), and both results have it inside. But the second range is a third of the first one, and @fig:bud-lab-result shows what that is worth. Taken each by itself, the two liquids can hardly be told apart. In the ratio the salt stands out by more than six times its uncertainty.

::: figure fig:bud-lab-result {fig=f3-05-lab-result width=0.9}
What the simulated run says about two liquids. (a) Each density by itself. The ranges touch. (b) The ratio. The mark of the jug and the factor of the scale are gone, and salt water is far from plain water.
:::

If you kept your result from the syringe of Chapter 4, put it beside the jug. Which of the two vessels has the better budget, and by which line?

@fig:bud-lab-decision helps when your value and the table do not agree.

::: figure fig:bud-lab-decision {fig=f3-05-lab-decision width=1}
What to do with the gap between your result and the table. The limits of 1 and 3 are habits and not laws. Chapter 8 has more about them.
:::

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet. Most of them give a gap of more than 3 percent.

- **The density is far too large, by 15 percent or more.** Perhaps you used a line for sugar or flour. These lines count grams of powder and not millilitres. A loose powder has much air in it and takes more room than the same mass of water, so its line stands higher (@fig:bud-lab-wrong-line).
- **It is far too large, and you used the right line.** You forgot to subtract the jug, or the scale was set to zero before the last filling was poured out.
- **All numbers are strange.** Look at the unit in the display. Many scales can show ounces or "mL", and one touch changes it. A weak battery can also make a scale walk.
- **The masses fall from the first filling to the tenth.** Look at the empty scale. Water on the pan, or a zero that walks, does this.
- **The salt water is not heavier.** The salt lies at the bottom of the bowl. Stir again, and look from the side with a torch that runs on a battery.

::: figure fig:bud-lab-wrong-line {fig=f3-05-lab-wrong-line width=0.8}
Three lines with the number 500 on one jug. Only the line for millilitres fits the formula. The heights for sugar and flour are drawn by us as examples.
:::

## Change one thing

- Draw a new line on the jug with a pencil and paper tape, where 500.0 g of water stand on your scale. What have you now taken out of the budget, and what have you put in?
- Weigh ten coins or a full package of known mass first, and use the factor as in @sec:bud-ten-coins. Foretell the new total. A small child can choke on a coin, so no child under six years is in the room, and no coin goes into the mouth. Count the coins before and after.
- Fill to the mark with your eye 10 cm too high, five times. Is this a change in the scatter or in the mean?
