---
title: A tablet on the scale
---

**Not yet tested by a person.** We planned this lab with a rate law, an invented rule for the temperature and a small program. Nobody has put this cup on a scale yet, so each reading that we print here is simulated.

## The question

A fizzy tablet falls into cold water, and another one into warm water. Everybody can see that the warm one fizzes more wildly. *How many times* as fast is it? Your eyes cannot tell you. A scale and a phone can, because the gas leaves the cup and takes its mass along.

Before you start, write down what you expect. At 34 °C the first slope is ______ times as steep as at 10 °C. In the end the warm tablet has lost (more, less, the same) ______, because ______.

::: lab lab:slo-tablet (How fast does a tablet fizz?) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="effervescent-tablet 3 tablets, water, warm-water 200 mL, ice 200 g, safety-glasses 2 pieces, pocket-scale 1 piece"}

You drop three effervescent vitamin C tablets (the fizzy kind), one after the other, into 100 mL of cold, room-warm and hand-warm water. A phone films the number on the scale. Later you read the film every 5 seconds and have a curve for each cup. Plan one hour.

::: safety {ghs=GHS07}

- **Wear:** safety glasses, you and everyone who looks into the cup, from the first tablet to the last rinse. The bubbles throw small drops up, and the tablet holds citric acid, which stings in the eye. The exclamation mark (GHS07) stands for this.
- **Keep the cup open,** because one tablet makes about a third of a litre of gas and a closed vessel can burst. Never do this in a bottle, a tube or a jar with a lid.
- **Not for drinking.** The cup looks like a drink and is none. Nobody drinks from it, and nobody swallows a tablet that was part of the lab. Write NOT A DRINK on the cup.
- **Warm water, not hot water.** An adult takes it from the tap and measures it. It stays below 40 °C.
- **Small children:** they take tablets for sweets, so close the tube and put it away before you start to weigh.
- **The battery of the scale:** a pocket scale or a thermometer with a display can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab both go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Throw away:** pour the cup down the sink with water. Wipe the table with a wet cloth. The cup does not go back to the kitchen, and the spoon goes back washed.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Under 14 years:** an adult stays at the table.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:slo-tablet-setup has everything. The scale is a pocket scale that shows 0.01 g and carries 150 g or more. A kitchen scale that shows only 1 g sees nothing here, since one tablet loses about half a gram. The cup is light and wide, from plastic, and its rim stands about 4 cm above the water. You also need a light plate, a thermometer, a clean dry spoon, a card to wave with, and a jug for the water with the ice.

::: figure fig:slo-tablet-setup {fig=f1-04-tablet-setup width=1}
Everything for the three runs. The tablet waits on the plate beside the cup, so the scale weighs it before and after. Drops that land on the plate are weighed too.
:::

**First, a cup with no tablet.** Pour 100 mL of the hand-warm water into the cup and put it on the plate, on the scale. Read the mass each minute for 5 minutes. What goes away now is water that evaporates. Write down the loss per minute. Do the same with 100 mL of the room-warm water. Each number belongs to its own run: later you take it off the results of this run, once for each minute. From the cold run you take nothing off, because cold water loses hardly any.

**One run.**

1. Bring the water to its temperature: 10 °C from the jug with ice, about 22 °C from the room, 34 °C from the tap. Measure 100 mL into the empty cup, with no ice in it. Write down the temperature.
2. Put the cup and one dry tablet on the plate, and the plate on the scale. Nothing may touch the table. Write down the mass at the start.
3. Start the film. The number must be sharp, and the phone must stand by itself.
4. Lift the tablet with the spoon and let it slide into the water. Do not press on the plate. The moment when it touches the water is the time zero.
5. Hands off. Do not blow, do not walk about, close the window. Film until the number has not moved for a whole minute. In cold water this can take 7 minutes or more.
6. Wave the card over the cup for 10 seconds, wait, and read once more. Then measure the temperature again.
7. Empty the cup into the sink, rinse it and dry it for the next run.

| Time, s | Loss at 10 °C, g | Loss at 22 °C, g | Loss at 34 °C, g | Yours, g |
| --- | --- | --- | --- | --- |
| 0 | 0.00 | 0.00 | 0.00 | |
| 10 | 0.07 | 0.11 | 0.20 | |
| 20 | 0.11 | 0.19 | 0.32 | |
| 30 | 0.16 | 0.27 | 0.38 | |
| 40 | 0.19 | 0.32 | 0.44 | |
| 50 | 0.23 | 0.35 | 0.46 | |
| 60 | 0.26 | 0.38 | 0.48 | |
| 80 | 0.32 | 0.43 | 0.49 | |
| 100 | 0.36 | 0.46 | 0.50 | |
| 120 | 0.39 | 0.48 | 0.51 | |
| 140 | 0.41 | 0.48 | | |
| 180 | 0.45 | 0.48 | | |
| 240 | 0.47 | 0.50 | | |
| 300 | 0.48 | | | |
| 420 | 0.49 | | | |

:::

All readings in the table are simulated. Where a place is empty, the film of that run had ended. The program lets the slope be proportional to what is left, as with the sugar of 1850. All three tablets lose 0.50 g in the end. The rate doubles for each 12 degrees, a rule that we invented for this example. A random error of about 0.006 g sits on each reading, and the scale rounds to 0.01 g.

## What you see, what the particles do, what the symbols say {#sec:slo-tablet-views}

**You see:** a tablet that throws bubbles and gets smaller. The number on the scale falls, fast at first and then more and more slowly.

**The particles:** water goes into the solid and sets the ions free. A hydrogen ion meets a hydrogen carbonate ion, and carbon dioxide forms, as in @rxn:slo-tablet. The molecules gather in bubbles, the bubbles rise and break, and the gas flows over the rim. Some of it stays behind, dissolved in the water.

**The symbols:** let $m$ be the mass that has left the cup after the time $t$, and $m_\mathrm{end}$ the loss at the end. The slope $\mathrm{d}m/\mathrm{d}t$ is the speed of the fizz, in grams per second. What can still leave is $m_\mathrm{end} - m$.

How much can leave at most? The label of the tablets tells you. Suppose that it says 0.30 g of sodium in one tablet. If all of it came with hydrogen carbonate, there is one $\ce{HCO3^-}$ for each $\ce{Na^+}$, and each gives one $\ce{CO2}$:
$$ \frac{\qty{0.30}{g}}{\qty{22.99}{g/mol}} \times \qty{44.01}{g/mol} = \qty{0.57}{g}. $$
This is an upper limit. A tablet can hold sodium in other salts, and sodium carbonate gives only one $\ce{CO2}$ for two $\ce{Na^+}$. Use the number on your own label, and leave the sum out if the label does not give one.

## The analysis {#sec:slo-tablet-analysis}

1. **From the film to the curve.** Read the number every 5 seconds; the table above shows only some of the readings. The loss is the mass at the start less the reading. Plot the three runs on one sheet, as in @fig:slo-tablet-data.
2. **Two slopes for each run.** Take one near the start and one where half of the loss is over. Choose the two readings as in @sec:slo-too-close: 10 seconds apart in warm water, 20 at room temperature, 40 in cold water.
3. **Divide.** For each slope compute the loss that is still to come at the middle time, and divide the slope by it.
4. **Compare the temperatures.** By which factor does the first quotient grow from 10 °C to 34 °C? Compare it with @sec:slo-ten-degrees.

::: figure fig:slo-tablet-data {fig=f1-04-tablet-data width=1 interactive=tablet-slope}
A computed example, not a measurement. The points are the simulated readings, the curves are the law that the program used, and the short lines are the slopes at the moment when half of the gas has gone.
:::

Here is the division for the simulated runs, in milligrams, with 1000 mg for 1 g. Take the first line for 22 °C. The readings at 0 and at 20 seconds are 0.00 and 0.19 g, so the slope at 10 seconds is 190 mg / 20 s = 9.5 mg/s. At 10 seconds 0.11 g of 0.50 g had gone, and 390 mg were still to come.

| Water | Middle, s | Slope, mg/s | Still to come, mg | Slope divided by what is still to come, 1/s |
| --- | --- | --- | --- | --- |
| 10 °C | 20 | 4.75 | 380 | 0.013 |
| 10 °C | 60 | 3.25 | 230 | 0.014 |
| 10 °C | 120 | 1.25 | 100 | 0.013 |
| 22 °C | 10 | 9.5 | 390 | 0.024 |
| 22 °C | 30 | 6.5 | 230 | 0.028 |
| 22 °C | 50 | 3.0 | 150 | 0.020 |
| 34 °C | 5 | 20 | 400 | 0.050 |
| 34 °C | 15 | 12 | 240 | 0.050 |
| 34 °C | 30 | 6.0 | 130 | 0.046 |

Look at the third column first. Within each run the slope falls to a third or less. Then look at the last column. Within a run it scatters, but it does not follow the slope down. From one temperature to the next it about doubles. Its unit is "per second": at 22 °C about 2.4 percent of the gas that is still to come leaves in each second. The cold run and the warm run differ by a factor of 3.7. The program had put in 4.

::: pitfall pit:slo-first-slope (The slope at the start is never measured)
A slope from the readings at 0 and 20 seconds belongs to the middle, to 10 seconds. At that time some gas has already gone, so the true slope at the start is steeper: 12.5 mg/s in our program, while the readings give 9.5 mg/s. This is why you divide by what is left *at the middle*, and not by the whole loss.
:::

## Two ideas, one column {#sec:slo-tablet-ideas}

Must the last column be constant? Not at all. A tablet is a solid, and perhaps only its surface fizzes. Then something else comes out.

::: derivation der:slo-tablet-ball (A ball that dissolves at its surface) {lean="none: one division of two powers"}
Think of a ball with the radius $r$. Its mass goes with $r^3$, and its surface with $r^2$. If the slope goes with the surface, and the part $x$ of the mass is left, then $r$ has shrunk by the factor $x^{1/3}$ and the surface by the factor $x^{2/3}$. The slope divided by what is left goes with
$$ \frac{x^{2/3}}{x} = x^{-1/3}. $$ {#eq:slo-tablet-ball}
:::

For $x = 1/2$ this is 1.26, and for $x = 1/4$ it is 1.59. So for a ball the last column *grows* while the ball disappears. For a loss that is proportional to what is left, it stays. @fig:slo-tablet-two-ideas draws both, with the room-warm run on top.

::: figure fig:slo-tablet-two-ideas {fig=f1-04-tablet-two-ideas width=0.85}
The slope divided by what is left, for the two ideas and for the simulated run at 22 °C. The bars show the error for $\sigma$ = 0.007 g, for the slope and for the end together. The run goes from the left to the right.
:::

Can one run decide? Take $\sigma = \qty{0.007}{g}$, which includes the rounding of the display. By @eq:slo-noise a slope from readings 20 seconds apart has an error of 0.5 mg/s. At the start that is 5 percent of the slope. When only a tenth of the gas is left, it is 40 percent. So the bars grow in the place where the two ideas move apart.

In @fig:slo-tablet-two-ideas the points after the half still lie nearer to the level line, as they must, since the program knows no ball. But all of them use the same end. Suppose that you stop the film too early, and the end is too small by 0.02 g. The last point has 0.05 g to go. With 0.03 g in its place the quotient rises from 0.03 to 0.05 per second, and the point sits on the curve of the ball. Water that evaporates makes the end too large and pushes the point the other way. So one run gives a hint, and its weak spot is the end. Three runs at the same temperature tell you more, and you can make them on another day with new tablets.

And your tablet is no ball. It is a flat disc with rough sides that breaks up. We do not know what your last column does, and we would like to.

## What bends the result {#sec:slo-tablet-errors}

- **Gas that stays in the water.** A litre of water at 25 °C holds 0.034 mol of $\ce{CO2}$ when the gas above it is pure and has 1 bar [@wagman1968]. For 100 mL that is 0.15 g, a quarter of the 0.57 g from the label. Colder water holds more. So the cold run can end with a smaller loss, although as much gas has formed.
- **Gas that stays in the cup.** Carbon dioxide is heavier than air. While it fills the 0.1 L above the water, the scale sees only the air that it pushes out. That makes the loss 0.06 g too small, and it hides a part of the first slope. After you wave the card, the number falls by about as much. A cup with a lower rim makes this error smaller, but more drops get out.
- **Drops that jump out.** They carry water away, and the loss looks too large. Look for wet spots beside the plate.
- **Water that warms or cools.** The cup drifts toward the temperature of the room while the tablet fizzes. That is why you read the thermometer twice.
- **A name for the slope.** The scale sees gas that leaves the cup, and not hydrogen ions that meet hydrogen carbonate ions. The slow step may be the water that creeps into the tablet, or the bubbles that have to form. The slope tells you how fast the whole chain runs. It does not tell you which link is the slow one.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The number jumps up and down.** The bubbles shake the cup. Take the middle of what you see in each second, or slopes over a longer time.
- **The scale switches itself off.** Some do so to save the battery when nothing changes for a while. Look in the manual for a way to stop it.
- **The number falls before the tablet is in.** Something touches the plate, or air moves. Close the window and wait until the display stands still.
- **The tablet floats and one side stays dry.** Do not touch it, and note it. Pushing it down presses on the scale.

## Change one thing

Each of these needs new tablets, so it is for another day, with again no more than three.

- Break a tablet into four pieces and use room-warm water. Which slope changes, the first or the one at half? Draw your guess before you do it.
- Take 50 mL of water in place of 100 mL. Does more gas come out at the end? What does the gas that stays in the water let you expect?
- Run the same temperature three times and plot the last column as in @fig:slo-tablet-two-ideas. Which of the two lines do your points choose?
