---
title: Molecules That Meet
---

## The crowd as a finger {#sec:wid-crowd-as-finger}

Back to the glass. A finger did not change its tone. It made the ringing short, and that made the tone broad.

In a gas the finger is another molecule. While a molecule takes light, its charge swings in step with the wave. Then somebody flies by, close enough to push. After the push the molecule still shakes. But the push has thrown its swing out of *step*, so that it goes on from some other place in its round, or it has changed the turning of the molecule (@fig:wid-meeting). Either way the old wave has ended. For the light this is as bad as a stop. The wave before the push and the wave after it do not fit together, so each piece counts as a short wave of its own. And a short wave is wide.

::: figure fig:wid-meeting {fig=p5-10-meeting-cuts-the-wave width=1}
A molecule in a gas, and below it the swing of its charge. Each meeting throws the swing out of step. The pieces between the meetings are short waves. Drawn, with invented times.
:::

How short are the pieces? That depends on how often molecules meet, and this goes with their number. With twice the gas a molecule meets twice as many others in the same time, the pieces are half as long, and the line is twice as wide.

::: law law:wid-pressure (Width and pressure) {evidence=xp:wid-fourteen-lines lean="none: a rule from measurement; the reason is a count of meetings"}
At one temperature the width that comes from meetings grows in step with the pressure:
$$ \Gamma_\text{meet} = \gamma_1 p_1 + \gamma_2 p_2 + \dots $$ {#eq:wid-pressure}
Each kind of gas in the tube has its own pressure $p_i$ and its own number $\gamma_i$, the width for each unit of pressure. This is **pressure broadening**.
:::

The rule holds as long as a meeting is short against the time between two meetings. In a gas that is so. In a liquid a molecule always has neighbours, and there the picture of single meetings breaks down.

## Fourteen measured lines {#sec:wid-fourteen-lines}

This is what the measurement of 2002 was for.

::: experiment xp:wid-fourteen-lines (Fourteen lines and a narrow laser)
Two people at the national laboratory of the United States sent the light of a laser through carbon monoxide. The laser was far narrower than the lines. They followed each of fourteen lines from about a tenth of the normal pressure to a bit more than the normal one, and the widths went up along a straight line [@swann2002].
:::

For the line of the opening they found 0.315 pm for each kilopascal. In our units this is 0.00128 cm⁻¹, and at normal pressure it makes 0.130 cm⁻¹.

::: figure fig:wid-against-pressure {fig=p5-10-width-against-pressure width=1}
The width of the line at 6377.4 cm⁻¹ against the pressure, on logarithmic scales. The rising line is the measured growth, 0.00128 cm⁻¹ for each kilopascal. The level line is the width by motion, calculated from the mass. The curve is both together.
:::

@fig:wid-against-pressure shows two worlds. On the left the gas is thin, and the width does not care about the pressure at all, because motion wins. On the right the meetings win, and the width climbs. In between lies a corner.

::: example ex:wid-where-they-cross (The corner)
At which pressure are the two widths equal, for the line at 6377.4 cm⁻¹? And for a line at 2143 cm⁻¹?

**Solution.** The width by motion is 0.0148 cm⁻¹. Divide it by the growth:
$$ p = \frac{\qty{0.0148}{}\ \mathrm{cm^{-1}}}{\qty{0.00128}{}\ \mathrm{cm^{-1}/kPa}} = \qty{11.6}{}\ \mathrm{kPa}, $$
a bit more than a tenth of the normal pressure. For the line at 2143 cm⁻¹ the motion makes 0.0050 cm⁻¹. *If* a meeting disturbs this line as much as the other one, the corner is at 3.9 kPa. This "if" is our assumption, and we have no measurement for it here. But look at what does not change: the lower a line stands on the scale, the earlier the meetings win. For the turning lines in the radio waves they win nearly always.
:::

::: example ex:wid-one-atmosphere (How long does a molecule keep its step?)
The line has 0.130 cm⁻¹ at normal pressure. How long is one piece of the wave?

**Solution.** The meetings end the *swing*, and most of them leave the energy of the shaking where it is. So we take the life of the swing from @eq:wid-life:
$$ \tau_\mathrm{s} = \frac{1}{\pi c\,\Gamma} = \frac{1}{\pi\times\qty{2.998e10}{}\ \mathrm{cm/s}\times\qty{0.130}{}\ \mathrm{cm^{-1}}} = 82\ \mathrm{ps}. $$
In 82 ps the molecule turns about seventy times and shakes more than five thousand times. Then it loses its step.

*Compare it with a count.* If molecules were hard balls that disturb each other only when they touch, you could count the meetings as P4 Chapter 7 does. With the size of nitrogen, which is nearly that of carbon monoxide, one meeting comes about every 140 ps. The line says 82 ps. So the molecules disturb each other already when they pass at some distance, before they touch.
:::

The fourteen lines tell one thing more, and it is a small surprise. They do not all grow at the same rate (@fig:wid-by-line).

::: figure fig:wid-by-line {fig=p5-10-measured-width-by-line width=1}
How much width each line gets at normal pressure, against the number $J$ of turning from which it starts. Measured, from Table 1 of [@swann2002]. The bars show two standard deviations.
:::

A molecule that turns slowly has its next level close by, and a passer-by can easily push it there. A fast one has to take a large step, and that seldom happens. So the lines near the middle of the band are the widest. When you read "the pressure width of carbon monoxide" somewhere, ask: *of which line?*

## The middle stays {#sec:wid-middle-stays}

Now your prediction. Five times as much of the same gas: is more light missing in the middle?

Think of two numbers. The *area* of the line, measured as absorbance, counts the molecules. Each molecule in the beam adds its share, and it makes no difference if the share is piled up in a narrow heap or spread over a flat one. So the area becomes five times as large. The *width* becomes five times as large too. And the height is the area divided by the width, up to a fixed factor. Five divided by five is one.

*The middle of the line stays where it is.* All the new molecules go into the sides (@fig:wid-more-same).

::: figure fig:wid-more-same {fig=p5-10-more-of-the-same-gas width=1 interactive=more-of-the-same-gas}
More of the same gas on the same way: the line at 6377.4 cm⁻¹. First it gets deeper, and then only wider. Calculated from the measured growth of the width and the area for one molecule.
:::

This is true once the meetings have won. In the thin gas on the left side of the corner the width is fixed by motion, and there more gas makes a deeper line, as everybody expects. In our prediction the pressure went from 27 to 133 kPa, and the missing light goes from 16.4 to 18.0 percent. If you wrote "the same", you were right within the thickness of the line in the drawing. If you wrote "five times as much", you are in good company, and @sec:wid-misconceptions has a page for you.

::: example ex:wid-eighteen-percent (Is it true?)
We have a number that nobody told us to believe. For the pure gas at 133 kPa and a way of 80 cm our calculation says that 18.0 percent of the light is missing in the middle. What did the laboratory see?

**Solution.** The publication gives a depth of "a few percent to 18 %" for the lines of this gas, measured with light much narrower than the lines [@gilbert2002, page 1]. Ours is one of the strongest lines, so it should be near the upper end, and it is.

*What went into our number?* The area for one molecule from a list of lines [@exomolco], the measured width, and the number of molecules from @eq:gas-ideal-count. The depth went into nothing. This is why the agreement is worth something.
:::

And with another gas? If nitrogen comes in and the carbon monoxide stays as it is, the area stays, because the same molecules are in the beam. The width grows. So the line sinks (@fig:wid-more-other). It is one more reason not to trust a height.

::: figure fig:wid-more-other {fig=p5-10-more-of-another-gas width=1}
The same amount of carbon monoxide three times, pure and with nitrogen. The three areas are equal. Calculated for 5 kPa of carbon monoxide; we assume that a meeting with nitrogen disturbs as much as one with carbon monoxide.
:::

## Two shapes {#sec:wid-two-shapes}

Motion and meetings can make the same width. Can you still see which of them was at work? You can, if you look at the feet of the line.

::: definition def:wid-lorentz-and-gauss (The two shapes)
With $u$ as the distance from the middle, counted in units of the full width $\Gamma$, a line of height 1 has
$$ \text{by motion (Gauss):}\quad 2^{-(2u)^2}, \qquad \text{by a cut wave (Lorentz):}\quad \frac{1}{1+(2u)^2}. $$ {#eq:wid-shapes}
:::

Both are $\tfrac12$ at $u = \tfrac12$, as they must be. Further out they part. At two and a half widths from the middle the shape of Gauss has fallen to 3 parts in 100 million. The shape of Lorentz still has 4 percent there (@fig:wid-two-shapes). People call these long feet the *wings*.

::: figure fig:wid-two-shapes {fig=p5-10-two-shapes width=1}
The shape of motion and the shape of a cut wave, with the same height and the same width. On the right the same two curves on a logarithmic scale. Calculated.
:::

The wings look like nothing, and yet they carry much. Within the full width around the middle lies 76 percent of the area of a line of Gauss, and only 50 percent of a line of Lorentz. The other half is outside. In Chapter 13 the wings of carbon dioxide will take light that no middle can take any more.

A real line has both shapes in it. Motion spreads the molecules over colours, and then each of them has its own cut wave. The mixed shape has the name of Voigt. How to fit it to points is a craft of its own, and A9 has it. A good guess for the width of the mixture is enough here:

$$ \Gamma \approx \qty{0.53}{}\,\Gamma_\text{meet} + \sqrt{\qty{0.22}{}\,\Gamma_\text{meet}^2 + \Gamma_\mathrm{D}^2}. $$ {#eq:wid-both}

Put zero for one of the two, and the other one comes out, nearly to the last digit. We tested the rule against our own calculation, and it is right to about one percent.

::: check chk:wid-area-or-height
Two tubes hold the same kind of gas, and one of them has another gas in it too. In which tube are more molecules of the kind that takes the light (@fig:wid-check-area)?
:::

::: figure fig:wid-check-area {fig=p5-10-check-area-or-height width=0.85}
Two lines at the same place. The boxes have the same size, so you can count them. The numbers are invented.
:::
