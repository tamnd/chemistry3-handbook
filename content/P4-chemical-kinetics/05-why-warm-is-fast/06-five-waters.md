---
title: Five waters
---

**Not yet tested by a person.** We planned this lab with a small program. Nobody has done it yet, so each time that we print here is invented.

## The question

How steep is a tablet? You have a tablet that hisses in water, and you can choose the water. How much faster is it gone in warm water than in cold, and which slope does this give? Is it closer to the 53 kJ/mol of "ten degrees doubles", or to something else?

Write this down before you start: from 5 to 45 °C the time will get shorter by a factor of ______, because ______. (A slope of 15 kJ/mol gives a factor of 2.3, one of 30 gives 5.1, and one of 50 gives 15.)

::: lab lab:war-five-waters (Five waters) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="effervescent-tablet 5 tablets, water, warm-water 400 mL, ice 200 g, thermometer 1 piece, measuring-jug 1 piece, safety-glasses 2 pieces"}

You drop half an effervescent vitamin C tablet into an open cup with 100 mL of water, and you stop the time when the last piece is gone. You do this at five temperatures from 5 to 45 °C, two times each.

::: safety {ghs=none}

- **Wear:** safety glasses for everybody at the table, one pair for each person, the adult and the helper too, from the first tablet to the last rinse. The bubbles throw small drops of an acid liquid into the air.
- **Which tablet:** vitamin C only. Never take a tablet with a pain medicine or another medicine in it. Read the tube together with the adult.
- **One half tablet, one open cup.** The cup is at most half full. Never put a wet tablet or water into the tube, a bottle, or a box with a lid. The gas can burst it.
- **Do not put your face over the cup.** Look from the side.
- **Warm water, not hot:** 45 °C is the top. No kettle and no cooker. Water from a tap can be hotter than this and burn the skin. So the adult pours cold water into the jug first and adds warm water after it. The thermometer tells the temperature before a hand goes in. Wipe up water on the floor at once.
- **Not for drinking.** Nobody drinks what is in a cup, and nobody eats a tablet. Close the tube at once and put it where no child can reach it, because the tablets look like sweets.
- **The thermometer** has a display or a red liquid. An old one with a silver thread inside does not belong in this lab. Some have a button battery, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the thermometer goes where no small child can reach it. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Throw away:** pour each cup down the sink with water. Wipe up drops with a wet cloth. Rinse the cups well.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Under 14 years:** an adult stays at the table. No child under six years and no animal is near it.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** You need two light plastic cups of a quarter of a litre, a plastic measuring jug, a thermometer with a display or a red liquid, a spoon, a phone that films or a clock with seconds, and five dry tablets. @fig:war-lab-five-cups shows the plan.

::: figure fig:war-lab-five-cups {fig=p4-05-lab-five-cups width=1}
Ten runs, two in each water. The two halves of one tablet go into the same temperature. The order is mixed, and the numbers on the cups show it. A drawing.
:::

**The halves.** Break each tablet by hand, dry, over a dry plate. The halves are never equal. So use both halves of *one* tablet at the *same* temperature. If one is too large, the other one is too small, and the mean forgives you.

**One run.**

1. Make the water in the jug. For 5 °C take cold water with ice, stir with the spoon, and lift the ice out before you pour. For 35 and 45 °C the adult mixes, cold water first.
2. Pour 100 mL into a cup. Read the temperature and write it down. It need not be 35.0. It must be *known*.
3. Lay the half tablet on a dry spoon, hold it close above the water, and let it slide in. This is second zero.
4. Do not stir and do not touch the cup. Stop the time when the last solid piece is gone. Bubbles after this do not count.
5. Read the temperature again. The mean of the two readings belongs to this run.

**Ten runs.** Do not go from cold to warm. Mix the order, for example 25, 5, 45, 15, 35 °C, and then the same once more. If your eye gets better or your tablets get damp during the hour, a mixed order spreads this over all temperatures. Work on one cup at a time.

**The table.** Here are our invented runs. The last column is for yours.

| Water, °C | First half, s | Second half, s | Yours, s |
| --- | --- | --- | --- |
| 5 | 155 | 144 | |
| 15 | 90 | 74 | |
| 25 | 72 | 67 | |
| 35 | 38 | 43 | |
| 45 | 27 | 25 | |

:::

## The analysis

1. **A rate from a time.** You do not know a rate constant, but a cup that is ready in half the time went twice as fast. So take $1/\text{time}$ as your measure of the speed, and compute $\ln(1/\text{time})$ for each run.
2. **The line.** Draw it against $1/T$, with $T$ in kelvin, as in @fig:war-lab-lines. Fit a line to all ten points. The slope times $-R$ is your $E_\mathrm{a}$, by @def:war-measured-slope.
3. **The band.** Take the uncertainty of the slope from the scatter (@der:fit-slope-error in F3).
4. **The middle.** Compute $T_\mathrm{m}$ and the time there. Which one of your numbers is the best known?
5. **Does it bend?** Fit the three cold temperatures and the three warm ones, each group for itself, with 25 °C in both. Do the two slopes differ by more than their uncertainties?

::: figure fig:war-lab-lines {fig=p4-05-lab-lines-example width=0.85}
Ten invented runs with their line and its band. The dashed line has the slope of "ten degrees doubles", 53 kJ/mol, through the same middle.
:::

**What the invented set gives.** The slope is $31 \pm 2$ kJ/mol, and the scatter of one run is 12 percent. The program had put in 32. In the middle, at 24 °C, the time is 62 s, known to 4 percent. The three cold temperatures give $27 \pm 5$ and the three warm ones $39 \pm 2$ kJ/mol. That looks like a bend, but the two are only about two uncertainties apart, and the program had put in none.

**What your data rule out.** With $31 \pm 2$ the slope of 53 is out, by more than ten uncertainties. Ten degrees do *not* double the speed of this invented tablet. They make it 1.5 times as fast.

**What the data cannot tell.** What the 31 *is*. A tablet that dissolves is three things at once: a surface that gets wet and falls to powder, an acid and a carbonate that react in water, and a stream of bubbles that stirs. In warm water less gas stays dissolved, so there are more bubbles and more stirring. By the table of @sec:war-read-a-bend a slope of 15 would make you think of slow travel in water, and one of 50 or more of a reaction. A slope between them can be a mixture. So do not write "the activation energy of the reaction is 31 kJ/mol". Write "the time until the last piece is gone has a slope of 31 kJ/mol between 5 and 45 °C". That is true, and it is all.

## It did not work?

These are the causes that we expect. No reader has sent a result yet.

- **The end is hard to see.** A last crumb swims under the foam for a long time. Film the cup from the side against a dark paper, and decide *before* the first run what counts as the end. Then keep to it.
- **The halves differ too much.** One half came out as a third. Take the mean of the two times of this tablet, and use five points in place of ten.
- **The warm cup gets cold.** A small cup of 45 °C loses heat while you look for the tablet. Break the tablet first and pour the water last.
- **All cold runs are too slow, and the line is bent.** Look if ice was still in the cup. A tablet on a piece of ice does not get wet.

## Change one thing

You have used your five tablets. With the same ten times you can still ask new questions.

- Leave out the two runs at 5 °C, and then the two at 45 °C. How much does the slope move, and how much does its uncertainty grow?
- Pretend that your thermometer shows two degrees too much at 45 °C and is right at 5. How much does the slope change?
- Compare two plans on paper: ten runs at five temperatures, or five runs at 5 °C and five at 45 °C. Which one gives the better slope? What would the second plan never show you?
