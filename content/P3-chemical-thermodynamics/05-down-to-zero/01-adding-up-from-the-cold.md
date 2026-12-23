---
title: Adding Up from the Cold
---

The powder hangs in a vacuum, and it is at 88.5 K. You switch the heater on for a short time. Then you wait until the thermometer is quiet again. What have you learned?

## One small push {#sec:low-one-push}

@fig:low-pulse has the readings. The heater gave 117.1 J, and the sample went from 88.50 K to 91.50 K. The sample is 79.24 g, or 0.6489 mol. So one mole takes
$$ \frac{\qty{117.1}{J}}{\qty{0.6489}{mol}} = \qty{180.5}{J/mol} $$
for 3.00 K, and its heat capacity is $180.5/3.00 = 60.2$ J/(mol K).

::: figure fig:low-pulse {fig=p3-05-one-heat-pulse width=0.9}
One push of heat. The thermometer is quiet before and after it. The points are simulated for the sample of 1951, without the metal vessel around it.
:::

The real vessel is of copper and takes heat too. The three scientists measured the empty vessel too and took its share away. It is the trick of Chapter 3: first learn what the apparatus costs, and then ask about the substance.

Now the entropy. The heat went in at about 90 K, the middle of the step. You know the rule from P2, heat over temperature:
$$ \Delta S = \frac{q}{T} = \frac{\qty{180.5}{J/mol}}{\qty{90.0}{K}} = \qty{2.01}{J/(mol K)}. $$

That is all. One push of heat gives one small piece of entropy. The rest of the work is patience. The next push starts at 91.5 K, and so on up to 25 °C and beyond.

But why do we divide by the middle of the step? The temperature moves while the heat goes in. So we should cut the push into smaller and smaller pushes, each at its own temperature. For a tiny step $\mathrm{d}T$ the heat is $C_p\,\mathrm{d}T$, and

$$ \mathrm{d}S = \frac{C_p}{T}\,\mathrm{d}T, \qquad S(T_2) - S(T_1) = \int_{T_1}^{T_2} \frac{C_p}{T}\,\mathrm{d}T. $$ {#eq:low-area}

With steps as small as 3 K at 90 K, the middle does it well. The exact sum differs in the fifth digit. Close to zero this is no longer true, and we shall be careful there.

## Two curves of one crystal {#sec:low-two-curves}

@fig:low-cp has the heat capacity of benzoic acid from zero to 410 K. It grows all the way. At 395.52 K the crystal melts, and we come back to that.

::: figure fig:low-cp {fig=p3-05-cp-of-benzoic-acid width=0.95}
The heat capacity of benzoic acid. Below 13 K nobody measured, and the curve is dashed there. Values from [@furukawa1951].
:::

What does the *area* under this curve tell you? It is $C_p$ times a temperature step, so it is heat. For the entropy you need another curve. Divide each value by its own temperature, and draw that. This is @fig:low-cp-over-t, and it looks different.

::: figure fig:low-cp-over-t {fig=p3-05-cp-over-t width=0.95}
The same data, each value divided by its temperature. The curve is highest at 44 K. One strip of 30 K is marked, and its area is an entropy.
:::

The peak is at 44 K. How can a cold crystal be ahead of a warm one? At 44 K one kelvin costs 35 J, and at 298 K it costs 147 J, which is four times as much. But at 44 K the crystal is nearly seven times colder. So each joule counts nearly seven times as much, and the cold wins. When it is quiet in a room, you hear every whisper.

Look at the end of the curve too. It comes down to zero at the left. If it did not, the area near zero would be a problem, for there you divide by almost nothing. We need a whole section for this corner.

## Count the area {#sec:low-count-area}

In @fig:low-area you can start at zero and pull the right edge. The number beside it is the area so far.

::: figure fig:low-area {fig=p3-05-area-from-cold width=1 interactive=p3-area-from-cold}
The entropy grows as you warm the crystal. The dark area goes from 0 K to 100 K and has 62.42 J/(mol K). In the moving figure you pull its right edge.
:::

You can do it with a pencil too. Ten strips are enough for a surprise.

::: example ex:low-ten-strips (Ten strips against the table)
Cut the way from 0 K to 300 K into ten strips of 30 K. Take the height in the middle of each. For the second strip the middle is 45 K, and there $C_p$ is 35.77 J/(mol K):
$$ \frac{\qty{35.77}{J/(mol K)}}{\qty{45}{K}} \times \qty{30}{K} = \qty{23.85}{J/(mol K)}. $$
The other nine go the same way. @fig:low-strips has them all. The sum of the ten is 169.50 J/(mol K).

The table has 168.49 at 300 K [@furukawa1951]. *We are 0.6 percent too high, with ten strips and a pocket calculator.*
:::

::: figure fig:low-strips {fig=p3-05-strips-and-table width=1}
Ten strips and the true curve. Under each strip stands its area, and in the lowest row the sum so far. The third row has the values of the table at the right edge of each strip.
:::

Where does the error come from? Look at the first two strips in @fig:low-strips. They are too high, by 0.75 and by 0.43, because the curve bends strongly there. After that the errors are small, and some have the other sign. So a good measurement needs many points in the cold and may take larger steps in the warm. The three scientists knew it. Below 50 K their table has a line every 2 K, and above it every 5 K.

So the table is not a miracle. It is a long sum of small pushes, each with a heat and a temperature. One number is missing from it. @eq:low-area gives the difference between two entropies. What do we have to put in for the start, for $S$ at 0 K? And who measured below 13 K? Both questions have the same address.

::: check chk:low-which-area
1. @fig:low-check-area has three curves of one crystal, and each has a dark area from 100 K to 200 K. Which area is a heat, which one is an entropy, and which one is neither?
2. A crystal has $C_p = 24$ J/(mol K) between 290 K and 310 K. Estimate how much its entropy grows on this way.
3. The same crystal takes 24 J/(mol K) between 90 K and 110 K too. Is the growth of the entropy there the same, three times as large, or nine times as large?
4. You double the sample. What happens to $C_p$ for one mole, to the heat of one push for the same step, and to the entropy of one mole?
:::

::: figure fig:low-check-area {fig=p3-05-check-which-area width=1}
For @chk:low-which-area. Three curves of one crystal, with $C_p$, $C_p/T$ and $C_p/T^2$ upwards.
:::
