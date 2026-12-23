---
title: Film the cup yourself
---

**Not yet tested by a person.** We planned this lab with a small program and with the data of a table. Nobody has put this cup on a scale yet, so each reading that we print here is invented.

## The question

How fast does the gas leave the cup, and how sure are you? The film of the opening gave 0.15 g in the first half minute. Would you bet on the second digit?

Write this down before you start: three equal tablets, one after the other. The slope at second 30 will differ between them by about ______ mg/s, because ______.

::: lab lab:rat-cup-on-the-scale (The cup on the scale) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="effervescent-tablet 3 tablets, water, safety-glasses 2 pieces, pocket-scale 1 piece"}

You drop an effervescent vitamin C tablet into an open cup of water on a pocket scale, and a phone films the number for five minutes. You do this three times, and one more time with only water.

::: safety {ghs=none}

- **Wear:** safety glasses for everybody at the table, one pair for each person, the adult and the helper too, from the first tablet to the last rinse. The bubbles throw small drops of an acid liquid into the air.
- **Which tablet:** vitamin C only. Never take a tablet with a pain medicine or another medicine in it. Read the tube together with the adult.
- **One tablet, one open cup.** The cup is at most half full. Never put a wet tablet or water into the tube, a bottle, or a box with a lid. The gas can burst it.
- **Do not put your face over the cup.** The phone looks from the side.
- **Not for drinking.** Nobody drinks what is in the cup, and nobody eats a tablet. Close the tube at once and put it where no child can reach it, because the tablets look like sweets.
- **The scale:** some pocket scales have a button battery in them, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit. Water is near, so the scale runs on its battery and never on a cable.
- **Throw away:** pour the cup down the sink with water. Wipe up drops with a wet cloth. Rinse the cup well.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Under 14 years:** an adult stays at the table. No child under six years is at the table.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** You need a scale that shows 0.01 g, a light and tall plastic cup of a quarter of a litre, and a small light plate. You also need a phone, and water that stood in the room for an hour. The cup, the water, the plate and a tablet must stay below the largest mass that the scale can carry. Ours come to 149 g, and a scale for 150 g can carry this. If yours are heavier, take 90 mL of water in all four runs. @fig:rat-lab-cup-setting shows the place of each thing.

::: figure fig:rat-lab-cup-setting {fig=p4-01-lab-cup-setting width=1}
The place of the cup, the scale and the phone. The camera looks from the side, and so do you. A drawing.
:::

**One run.**

1. Pour 100 mL of water into the cup beside the scale, not over it, so that no water runs into the scale. Put the plate on the scale and the full cup on the plate. Lay the dry tablet on the plate beside the cup. Nothing may touch the table or a wall.
2. Let the phone film the number. Wait until the number stands still for ten seconds, and read it.
3. Lift the tablet with dry fingers, hold it close above the water, and let it go. This is second zero.
4. Do not touch the table for five minutes. Keep doors and fans quiet, because a breath of air moves the number.
5. After five minutes wave a card over the cup for ten seconds, and read the number once more.

**Four runs.** Do three tablets, one after the other, each in fresh water of the same temperature. Then do one run with water and no tablet. It shows how much water goes into the air.

**The table.** From each film, write down the number every 10 seconds up to second 90, and then at 120, 150, 180, 240 and 300. Here are our invented runs. The last column is for yours.

| Second | Tablet 1, g | Tablet 2, g | Tablet 3, g | Only water, g | Yours, g |
| --- | --- | --- | --- | --- | --- |
| 0 | 148.90 | 149.35 | 148.61 | 144.40 | |
| 10 | 148.84 | 149.32 | 148.55 | | |
| 20 | 148.80 | 149.27 | 148.51 | | |
| 30 | 148.75 | 149.25 | 148.47 | | |
| 40 | 148.70 | 149.20 | 148.40 | | |
| 50 | 148.66 | 149.15 | 148.36 | | |
| 60 | 148.63 | 149.12 | 148.36 | | |
| 70 | 148.62 | 149.10 | 148.33 | | |
| 80 | 148.61 | 149.09 | 148.30 | | |
| 90 | 148.61 | 149.07 | 148.32 | | |
| 120 | 148.59 | 149.07 | 148.30 | | |
| 150 | 148.58 | 149.04 | 148.31 | | |
| 180 | 148.58 | 149.05 | 148.28 | | |
| 240 | 148.56 | 149.04 | 148.25 | | |
| 300 | 148.54 | 149.00 | 148.25 | 144.39 | |

:::

## The analysis

1. **The curve.** Draw the *loss* against the time for the three tablets, as in @fig:rat-lab-example-curve. So all curves begin at zero, and you can lay them over each other.
2. **Five slopes.** Take the slope at 10, 20, 30, 50 and 80 seconds, each time from the points 10 s before and 10 s after.
3. **The uncertainty from the readings.** Look at the run with only water. How much do its numbers jump from second to second? This is your $u$. With @eq:rat-noise-of-slope you get the uncertainty of each slope.
4. **The uncertainty from the tablets.** At second 30 you have three slopes. Take their mean, and the standard uncertainty of the mean (F3, Chapter 4). Is it larger or smaller than what step 3 promised?
5. **The better slope.** Lay a line through the five points from second 10 to second 50. How much did you win?
6. **In moles.** Change your slope at second 30 to moles of $\ce{CO2}$ in a second, and then to a rate with @rxn:rat-tablet.

::: figure fig:rat-lab-example-curve {fig=p4-01-lab-example-curve width=1}
Three invented tablets and one cup of water: the loss against the time. The program gave the three tablets a little more or less gas and speed, as real tablets would have.
:::

**What the invented set gives.** At second 30 the three slopes are 5.0, 3.5 and 5.5 mg/s. The mean is 4.7 with an uncertainty of 0.6 mg/s. Each single slope has 0.6 from its readings, so the tablets need not differ at all to give this spread. The lines through five points give 4.6, 4.1 and 4.9 mg/s, and their mean is 4.5 with 0.2. The same films, the same work, and an uncertainty that is less than a half.

So was the 0.15 g of the first half minute good to the second digit? Yes for this tablet, to about 0.01 g. For *tablets*, no.

**What the data cannot tell.** The final loss is 0.36 g. It would be wrong to say that the tablet made 0.36 g. Up to 0.15 g can stay in the water (@ex:rat-gas-that-stays), and some lies in the cup until you wave it out (@sec:eqp-wave in P2). In our program, waving takes away another 0.05 g. The program had put in 0.50 g for the first tablet. And the slope at second 30 is the speed at which the cup loses gas, 4.8 mg/s. The tablet made 7.4 mg/s at this moment. The scale does not show it, and you know it only because you can think about the water.

**What your data rule out.** Compare the slope at second 30 with the slope at second 80. If they differ by more than three times their uncertainty, the loss does not go at a constant speed.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The scale goes to sleep.** Many small scales switch off after a minute or two. Look in its paper for a way to keep it awake. If there is none, film the first minute only and read the end after you switch it on again. You then need the mass of the plate and the empty cup too.
- **The number falls even with only water.** A few hundredths of a gram in five minutes are normal. Take them off.
- **The number jumps up at second zero.** The tablet pushed the scale as it fell. Do not use the first two seconds.
- **The tablet swims.** Then its upper side is dry, and it reacts more slowly. Write it down. A tablet that behaves differently is a result too.

## Change one thing

You have used your three tablets. With the same films you can still ask new questions.

- Take the slope at second 30 from points 1, 2, 5, 10 and 20 seconds away, as in @sec:rat-near-and-far. At which distance does your number get quiet?
- Take the five points and leave out the middle one. How much does the slope move? Then leave out the last one.
- Give the film to another person and let this person read the numbers. How large is the difference between two readers?
