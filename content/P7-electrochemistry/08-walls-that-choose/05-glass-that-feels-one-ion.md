---
title: Glass that feels one ion
---

A pH meter has a probe with a small bulb of thin glass at its end. You put the bulb into a liquid and read a number. How does a piece of glass know how many $\ce{H+}$ there are? Glass keeps water out. It is one of the best walls that people know.

## A bulb between two acids {#sec:wal-bulb}

The bulb is filled with a solution that never changes, and a quiet electrode stands in it (@sec:sit-stores). A second quiet electrode touches the liquid outside. The voltmeter between the two electrodes sees one thing that can change: the voltage from the inner to the outer face of the glass.

::: figure fig:wal-glass-between-two-acids {fig=p7-08-glass-between-two-acids width=1}
A glass electrode. Inside the bulb the liquid is always the same. Outside is the sample. Two quiet electrodes carry the voltage over the glass to the meter. The glass is drawn far too thick.
:::

::: figure fig:wal-sodium-in-the-seat {fig=p7-08-sodium-in-the-seat-of-hydrogen width=1}
The skin of the glass, a sketch. The net of silicon and oxygen has places with a minus charge. In most liquids $\ce{H+}$ sits on them. In a strong base with much sodium, $\ce{Na+}$ takes some of the seats.
:::

Where the glass touches water, its skin takes up water and becomes a gel. This gel is only about 10 nm thick, and there is one on each face, with dry glass between them [@wikipediaglasselectrode2026]. It has fixed minus charges, oxygen atoms with one bond to silicon. An $\ce{H+}$ from the water can sit down on such a place, and it can leave again. So $\ce{H+}$ crosses the border between water and skin, and at this border it comes to rest. You know what follows: a voltage, for each of the two faces.

::: law law:wal-selectivity (A wall that prefers one ion) {lean="none: the exchange balance of two ions on the places of a skin"}
A glass has a skin with places for $\ce{H+}$. $\ce{Na+}$ can take them as well, but less easily. The voltage of the glass, sample minus a constant, is
$$ \Delta\varphi = \text{const} + \frac{RT}{F}\ln\bigl(a_{\ce{H}} + k\,a_{\ce{Na}}\bigr), $$ {#eq:wal-selectivity}
where $a$ is an activity in the sample and $\Delta\varphi$ is the potential inside the glass minus that of the sample. The number $k$ is the *selectivity* of the glass for sodium against $\ce{H+}$. In our examples it is $10^{-11}$ or $10^{-12}$.
:::

::: derivation der:wal-selectivity (Why the two activities add) {lean="none: one exchange balance and one electrochemical balance"}
*The seats.* At the skin the two ions change places: $\ce{H+(\text{glass}) + Na+(\text{water}) <=> Na+(\text{glass}) + H+(\text{water})}$. Call $\theta$ the part of the seats that $\ce{H+}$ holds. The balance of this exchange has the constant
$$ k = \frac{(1-\theta)\,a_{\ce{H}}}{\theta\,a_{\ce{Na}}}, \qquad\text{so}\qquad \theta = \frac{a_{\ce{H}}}{a_{\ce{H}} + k\,a_{\ce{Na}}}. $$

*The voltage.* $\ce{H+}$ is at rest between water and skin, so its $\tilde\mu$ is equal in both. In the skin it goes with $RT\ln\theta$, as for a solution with many equal places:
$$ \mu^\circ_\text{water} + RT\ln a_{\ce{H}} + F\varphi_\text{water} = \mu^\circ_\text{glass} + RT\ln\theta + F\varphi_\text{glass}. $$

*Together.* $\varphi_\text{glass} - \varphi_\text{water} = \text{const} + \frac{RT}{F}\ln\frac{a_{\ce{H}}}{\theta}$, and $a_{\ce{H}}/\theta$ is $a_{\ce{H}} + k\,a_{\ce{Na}}$.

*What we assumed.* The seats are all alike and do not disturb each other, and both ions move equally well in the skin. Real glasses follow the result only roughly. People call it the equation of Nikolsky and treat it as a rule from experience [@wikipediaglasselectrode2026].
:::

Compare @eq:wal-selectivity with the equation of Goldman. The form is the same: a good ion, plus a small number times a bad ion. The reason is another one. There the small number was a *speed*, and here it is a *balance*.

As long as $k\,a_{\ce{Na}}$ is small, only $\ce{H+}$ counts. The inner face never changes, so the voltage of the bulb falls by 59.16 mV when the pH outside rises by 1 at 25 °C. The meter divides by this number. At 5 °C it is 55.19 mV and at 60 °C 66.10. A meter that does not know the temperature divides by the wrong number.

You may ask whether $\ce{H+}$ walks through the whole glass. It does not. It only sits down on the skin and gets up again. A tiny current goes through the bulb while you read, and the $\ce{Na+}$ of the glass carries it, step by step from one place to the next [@wikipediaglasselectrode2026]. So one ion makes the voltage, and another one carries the current.

## Where it is wrong {#sec:wal-glass-errors}

::: example ex:wal-glass-in-base (A strong base)
A solution has pH 13 and 0.1 mol/L of $\ce{Na+}$. What does the meter show for a glass with $k = 10^{-12}$, and what for one with $10^{-11}$? Take activities equal to concentrations.

*First glass.* $a_{\ce{H}} + k\,a_{\ce{Na}} = 10^{-13} + 10^{-13} = 2\times10^{-13}$. The meter takes this for $\ce{H+}$ and shows $-\lg(2\times10^{-13}) = 12.70$.

*Second glass.* $10^{-13} + 10^{-12} = 1.1\times10^{-12}$, and the meter shows 11.96. It misses by a whole unit.

*The same glasses at pH 7.* The sodium adds one part in a million, or one in a hundred thousand. Nobody can see it.
:::

::: figure fig:wal-error-in-strong-base {fig=p7-08-error-in-strong-base width=1}
What the meter shows against the true pH, for two glasses in 0.1 mol/L of sodium. Both are right up to pH 10. In a strong base the second one stands still. Computed at 25 °C.
:::

Far to the right of @fig:wal-error-in-strong-base the electrode has changed its job. It no longer feels $\ce{H+}$. It feels sodium, and its reading stands still because the sodium does. Such a glass can be made on purpose. Then the "error" is the measurement, and one has an electrode for sodium. Volume A7 collects such electrodes.

The error grows with sodium or lithium, and it is usually seen above pH 12 and with 0.1 mol/L or more of these ions. Potassium disturbs less. In strong acid, below about pH 1, there is another error, which this equation does not have [@wikipediaglasselectrode2026].

## A question for the meter {#sec:wal-high-resistance}

Glass is a bad conductor, also when it is thin. A bulb has 50 to 150 megaohm [@wikipediaglasselectrode2026]. Take 100, and join a cheap voltmeter with 10 megaohm. Both stand in one circuit, and the voltage divides between them (@sec:sit-voltmeter). The meter gets $10/110 = 9$ percent of it. Of 100 mV it shows 9.

So a pH meter is an ordinary scale behind a special input. It must let so little current pass that the glass loses nothing.

::: figure fig:wal-check-which-error {fig=p7-08-check-which-error width=1}
For question 1. Four measurements with a glass that has $k = 10^{-12}$.
:::

::: check chk:glass-that-feels-one-ion
1. In which rows of @fig:wal-check-which-error is the reading wrong by more than 0.1? Which way?
2. The pH rises from 4 to 9 at 25 °C. By how many millivolts does the voltage of the glass change, and in which direction?
3. Somebody stores the bulb dry for a year, and it reads badly. Which part of the electrode has suffered? Use the picture of the skin.
4. In what is a glass electrode like the gel of @sec:wal-two-rules, and in what is it like the nerve?
:::
