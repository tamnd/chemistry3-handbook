---
title: Water climbs a strip
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has run the strip yet, and each result that we call simulated comes from a computer.

## The question

A strip of coffee filter hangs in a cup, and its end is in water. The water climbs. Suppose that it needs ten seconds for the first two centimetres. How long will it need for four?

Write down your guess before you start: ______ seconds, because ______.

You will measure a way and a time, and nothing else. Out of them comes a number with a unit that you know from this chapter.

::: lab lab:uni-strip (Water climbs a strip) {kind=home kit=kitchen materials="water, coffee-filter 2 pieces"}

Take half an hour. Two people are better than one: one looks at the water and the other at the clock.

::: safety

- **Water:** use cold water from the tap, not more than a cup of it. Nobody drinks it after the lab. Wipe up each spill at once, because a wet floor is slippery. Keep the water away from sockets and from the phone.
- **Eyes:** you need no safety glasses here, because there is only cold water in the cup. They are for every lab in which something else can splash or break.
- **The cup:** take one of clear plastic and not of glass, because wet hands drop things. Take one that held no cleaning product before.
- **Scissors:** sit down while you cut, and cut away from your hand. A younger child cuts with an adult beside it. Put the scissors away when the strips are ready.
- **Only water.** No alcohol, no nail polish remover and no cleaning product comes into the cup. The people who measured with alcohol worked in a laboratory.
- **Throw away:** the water goes into the sink and the strips into the waste bin.
- **If something goes wrong:** press a clean cloth on a cut. If it does not stop bleeding, call an adult, or the emergency number of your country. Write the number here before you start: ______.

:::

**On the table.** Two white coffee filters. A clear plastic cup, 9 cm high or more. Two pencils, a ruler, scissors and sticky tape. A clock that shows seconds, or a phone that films the strip together with a clock. Something dark to stand behind the cup, so that you see the wet part better.

**Your work.**

1. *The strip.* Cut a strip 2 cm wide and as long as the filter allows, at least 11 cm. Leave out the seam. Draw a pencil line across it, 1 cm above the lower end. This is the line 0. Draw six more lines above it, each 1 cm from the last, and number them (@fig:uni-strip-setup).
2. *A dry try.* Fold the upper end over a pencil that lies on the empty cup, so that the strip hangs free and touches no wall. Its end is a little above the floor of the cup. Tape it to the pencil. Mark the height of the line 0 on the outside of the cup.
3. *The water.* Take the strip out. Pour water into the cup up to your mark, and wait until it is still.
4. *The start.* Hang the strip in. At the moment when the line 0 meets the water, the time is zero.
5. *The run.* Write down the time when the wet edge comes to each line. If the edge is not level, take its middle. Stop after ten minutes, also when it has not come to line 6.
6. *The table.* Write three columns: the height $x$ in mm, the time $t$ in s, and $x^2/t$. Put the unit into each head.
7. *Two plots.* Plot $x$ against $t$, and then $x^2$ against $t$. Which one is a straight line? Read its slope, with the unit.

:::

::: figure fig:uni-strip-setup {fig=f1-01-strip-setup width=1}
(a) The strip with its lines. (b) It hangs from a pencil, and the line 0 is at the surface of the water. (c) The same strip at three later times, simulated.
:::

## Compare

**A simulated run.** Your paper is another one, so your times will differ from these by a large factor. Look at the third row and not at the size of the numbers.

| $x/\mathrm{mm}$ | 10 | 20 | 30 | 40 | 50 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $t/\mathrm{s}$ | 6 | 29 | 67 | 120 | 196 | 293 |
| $(x^2/t)/(\mathrm{mm^2/s})$ | 16.7 | 13.8 | 13.4 | 13.3 | 12.8 | 12.3 |

**Your guess.** The time grows by a factor of 49 here and $x^2$ by a factor of 36, but $x$ by 6 only. So 20 seconds for four centimetres is far too short. With the square it is 40 seconds, and a little more in truth. In @fig:uni-strip-two-plots you see the same run in both ways. The left curve bends, and the right one is nearly a straight line with a slope of 12.6 mm²/s.

::: figure fig:uni-strip-two-plots {fig=f1-01-strip-two-plots width=1}
The simulated run, plotted in two ways. (a) The height bends. (b) The square of the height lies near a line through zero, and the slope of the line has the unit mm²/s.
:::

**Why the first number is off.** One second of doubt is one part in six at the first line, and one in three hundred at the last. So the first value of $x^2/t$ may be wrong by 17 percent, and nobody has made a mistake.

**Why the last numbers fall.** The simulated water has a weight, and the higher it stands, the more the weight holds it back. In a real cup it also dries on the way. When ethanol climbed filter paper in open air, the drying stopped it at 12 to 26 mm for good [@murthy2025]. Water dries much more slowly.

## The same unit, another thing

You found some mm²/s, and this is the unit of $D$ in the opening of the chapter. For the molecules of water $D$ is 2.296 × 10⁻⁹ m²/s, or 0.0023 mm²/s. The strip has a number that is thousands of times larger. It cannot be the same quantity.

It is not. In @sec:the-units-check-the-equation each molecule went its own way, and no direction was better than another. In the paper the whole water is pulled up, by its surface between the fibres. The more paper it has to pass, the slower it gets, and that is why the square comes in again. One author who let drops of ink go into Japanese paper calls such a number a *capillary diffusivity*, and found 1.6 mm²/s [@ishimoto2026]. The unit says "area for each second" in both cases, and it does not say what spreads.

## A length again {#sec:uni-strip-length}

What decides the number? The pull comes from the surface tension $\gamma$ (@def:sti-surface-tension), and the brake is the viscosity $\eta$. Divide them, and look at the units:
$$ \frac{\gamma}{\eta} = \frac{\qty{0.0720}{}\,\mathrm{N/m}}{\qty{0.890e-3}{}\,\mathrm{Pa\,s}} = 81\,\frac{\mathrm{m}}{\mathrm{s}}. $$ {#eq:uni-pull-over-brake}

It is a speed, and all water at 25 °C has the same one. The slope of the strip is a length times a speed. So the slope divided by $\gamma/\eta$ is a length, and it belongs to the paper: 12.6 × 10⁻⁶ m²/s divided by 81 m/s is 0.16 µm. Compute it for your filter.

Can we trust this? Three sorts of filter paper were tested with ethanol, and there $x^2/t$ was 1.70, 3.81 and 6.83 mm²/s [@murthy2025]. For ethanol the tables of the same paper give 20 m/s for $\gamma/\eta$. The three lengths are 0.08, 0.19 and 0.34 µm. For water the speed is four times as large, so in the same three papers it should climb with about 7, 15 and 28 mm²/s. This is a prediction from units, and it holds only if water wets the fibres as well as ethanol does. Your number may lie in this range or outside it, because a coffee filter is not a laboratory paper.

What is the length? Not the width of a hole. In one of the three papers the holes are 2.5 µm wide on average, and its length is 0.08 µm, thirty times less. The way between the fibres winds, it has narrow places, and the number in front is hidden too. The units found a length that belongs to the paper. They did not say which.

## Change one thing

The safety rules of the lab hold here too.

- **Water from the fridge.** At 5 °C the viscosity is 1.52 mPa s [@iapws2011]. If you take the surface tension as unchanged, by which factor should the slope fall? Run the second strip and see. The paper and the air warm the thin water, so expect a smaller change than you computed.
- **Turn the paper.** Cut one strip along the filter and one across it. Is the length of the paper the same in both directions? The ink on the Japanese paper made ellipses and not circles.
