---
title: A Bomb in a Bucket
---

On 27 January 1913 H. C. Dickinson sat at the National Bureau of Standards in the United States and wrote down a row of numbers. He read one instrument again and again for half an hour. The whole page is printed in his paper, so you can sit down beside him [@dickinson1915, page 228].

## Steel, water and one instrument {#sec:tab-bucket}

A small dish with a few grams of a solid cannot burn cleanly in air. A part of it turns to soot, and hot gas carries heat away. So chemists put the sample into a closed vessel of steel and fill it with oxygen, at about 30 times the pressure of the air. Then it burns in a flash, and completely. The vessel must stand the pressure, so its wall is thick, and only trained people work with it. It has been called a *bomb* for more than a hundred years, although its whole purpose is not to go off.

::: figure fig:tab-bomb {fig=p3-03-bomb-3d width=1 interactive=p3-bomb}
The steel vessel in its bucket, cut open. A thin wire lights the sample. The oxygen goes in through the valve in the lid. In the moving figure you put the parts together and turn them. A drawing for the idea and not a plan: such a vessel is for trained people only.
:::

::: figure fig:tab-parts {fig=p3-03-parts-of-1915 width=0.8}
The real parts, in the paper of 1915. B at the right is the steel vessel, and C is the bucket that holds it and the water. The tall coil T at the left keeps the temperature of the jacket [@dickinson1915, page 213].
:::

Where is the border? We draw it round everything that gets warm together: the sample, the steel, the water, the stirrer and the thermometer. If nothing crosses this border, the energy inside stays the same. What the burning molecules lose, the water and the steel gain. So the thermometer must rise.

By how much? That depends on the *heat capacity* $C$ of all that stuff, the heat that warms it by one kelvin:
$$ \text{heat} = C \times \text{rise}. $$ {#eq:tab-rise}
You could add up $C$ from the parts. Water is easy to add. Who knows the heat capacity of a steel vessel with a platinum lining, a stirrer and wires? There are two better ways, and @fig:tab-calibrate has both. In the first a heater gives a known amount of electric energy, and you look at the rise. In the second a substance burns whose heat somebody else has measured well.

::: figure fig:tab-calibrate {fig=p3-03-electric-or-standard width=1}
Two ways to learn the heat capacity. Left: a heater, with a voltage, a current and a time. Right: a weighed sample with a known heat. Either way you divide what went in by the rise.
:::

The second way is the easy one, and laboratories use it today. But somebody has to begin with the first way, or nobody would know the heat of the known substance. That was the work of Dickinson.

## Half an hour of readings {#sec:tab-trace}

His thermometer was a platinum wire. Its electric resistance grows when it gets warmer, and he could read it to 0.00001 ohm, which is 0.0001 K. In @fig:tab-trace we have turned his resistances into degrees above the first reading.

::: figure fig:tab-trace {fig=p3-03-bomb-trace width=1 interactive=p3-bomb-trace}
The readings of 27 January 1913. The heater was on for 300 seconds. Lower row: the parts before and after, with the scale made larger. In the moving figure you slide the moment of the step until the two grey areas are equal. Data: [@dickinson1915, page 228].
:::

Look at the lower row first. Before the heater is switched on, the thermometer is already moving. It climbs by 0.0105 K in each minute. Why? The jacket around the bucket is kept a few degrees warmer than the water, so heat leaks in, and the stirrer adds a little work. After the heating the water is nearly as warm as the jacket, so hardly any heat comes from there. Now the thermometer even falls, by 0.001 K in a minute. The paper gives the numbers, but on this page it does not say where the small loss goes.

So there is never a moment with "the temperature before" and "the temperature after". The last reading before the heater is 0.089 K above the first one. Which one do you take?

## Two lines and one moment {#sec:tab-room}

Suppose that the heat came in one instant, at the time $t_\mathrm{m}$. Before this moment the water follows its first slope, and after it the second slope. Then the answer is easy: carry the first line forward to $t_\mathrm{m}$, carry the last line back to $t_\mathrm{m}$, and read the step between them. @fig:tab-room shows the step.

::: figure fig:tab-room {fig=p3-03-room-correction width=1}
The two slopes, ten times steeper than they are, so that you can see them. Each line goes to the time $t_\mathrm{m}$. The grey areas on the two sides of $t_\mathrm{m}$ are equal. The corrected rise is the step at $t_\mathrm{m}$, and not the difference of two readings.
:::

The heat of a real run comes over some minutes. Where do you put $t_\mathrm{m}$ then? Dickinson used a rule with areas: the two grey areas in @fig:tab-room must be equal. When a heater gives the same heat in every second, $t_\mathrm{m}$ is about the middle of the heating. After a burning the rise is fast at first and slow at the end, and then $t_\mathrm{m}$ is the time when about 0.6 of the rise is done. @exr:tab-newton finds out why.

::: example ex:tab-electric-1913 (How much heat for one kelvin?)
*Inside the border:* the water, the steel and all that stands in the water. *Across it:* electric work, and a little heat from the jacket.

The heater had 49.357 V and 4.9289 A for 300.01 s. The electric work is
$$ w = \qty{49.357}{V} \times \qty{4.9289}{A} \times \qty{300.01}{s} = \qty{72985}{J}. $$
The last reading before the heater came at 2:52:33 and the reading after it that we use at 3:02:00. Between them the thermometer rose by 5.1271 K. The time $t_\mathrm{m}$ was 2:55:31.

- *Start.* The first line has 178 s to go, with $\qty{1.751e-4}{K/s}$. That is 0.0312 K.
- *End.* The last line goes back by 389 s, with $\qty{1.62e-5}{K/s}$. That is 0.0063 K, and it goes *up*, for the water was cooling.

The corrected rise is $5.1271 - 0.0312 + 0.0063 = \qty{5.1022}{K}$. So
$$ C = \frac{\qty{72985}{J}}{\qty{5.1022}{K}} = \qty{14305}{J/K}. $$
The page of 1913 has 5.1023 K and 14,306 J/K. Without the two lines you get 14,235 J/K, which is wrong by half a percent. All later heats would carry this error.
:::

Is half a percent much? For a school experiment it would be a triumph. But you will see in @sec:tab-net that a table needs heats which are right to one part in ten thousand.

And who takes all this heat? The bucket held 3094.0 g of water, and one gram needs 4.181 J for a kelvin. That is 12,936 J/K, or 90 percent. @fig:tab-who has the rest.

::: figure fig:tab-who {fig=p3-03-what-gets-warm width=0.9}
Who takes the heat. The water gets nine tenths, and the thick steel vessel only one twelfth. Computed from the numbers in [@dickinson1915].
:::

## From the rise to the table {#sec:tab-five-steps}

Now the heater goes out and a sample goes in. On page 247 of the paper, 1.4711 g of benzoic acid burn in the steel. The corrected rise was 2.7296 K. You find his readings in @lab:tab-dickinson, and the numbers are yours to work out.

Say that you have the rise. Are you done? You have only begun. Between a thermometer and a line in a table stand five steps, and @fig:tab-steps has them as a stair.

::: figure fig:tab-steps {fig=p3-03-five-steps-to-a-table width=1}
Five steps from the thermometer to the table, for benzoic acid. Beside each step is what it changes in the final number. The first is the largest here, and it differs from run to run.
:::

1. **The room.** Two lines and one moment, as above.
2. **The vessel.** Multiply by $C$. Now you have joules.
3. **The fuse.** The wire that lit the sample has burned too. And a little nitrogen has turned into nitric acid. Both gave heat that does not belong to the sample. Dickinson took off 10.8 of 9313.6 calories.
4. **The standard state.** In the steel the gases stood under 30 atmospheres and some carbon dioxide was dissolved in water. A table is for each substance at 1 bar and by itself.
5. **The open vessel.** The steel has a fixed volume. A table is for constant pressure. This step is the subject of the next section.

None of the steps is difficult. Forget one, and the number is wrong, and nothing in the number tells you so.

::: check chk:tab-trace
@fig:tab-check-trace has a run that we invented.

1. Three students read the rise. Which of the marks A, B and C is right, and what did the two others do?
2. The slope before is $+0.010$ K/min, and the line has to go on for 3 min. The slope after is $-0.020$ K/min, and that line goes back for 5 min. The two readings are 0.42 K and 3.15 K. What is the corrected rise?
3. The electric calibration gave 14,306 J/K. A student pours 100 g more water into the bucket. What is $C$ now?
4. Would the correction for the room get smaller or larger if the experiment took twice as long?
:::

::: figure fig:tab-check-trace {fig=p3-03-check-read-the-trace width=0.9}
For @chk:tab-trace. An invented trace with three marks for the rise.
:::

You have a heat, measured in a steel vessel that cannot grow. But most of chemistry runs in open pots and beakers. Is the heat there the same?
