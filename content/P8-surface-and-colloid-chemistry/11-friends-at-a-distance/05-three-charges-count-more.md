---
title: Three Charges Count More
---

So far the salt was table salt. The works for drinking water of E2 did not take table salt. It took aluminium, an ion with three charges, and a pinch was enough (@sec:tap-why-not). How much better is such an ion?

## Two plastics, eight salts {#sec:dlv-two-latexes}

Here are the corners of two kinds of plastic balls, from the table of [@galli2020]. The first kind has a minus charge, the second one a plus charge.

| Balls with | The ion that counts | Its charge | $c_\mathrm{c}$ in mmol/L | Less salt by |
| --- | --- | ---: | ---: | ---: |
| minus charge | $\ce{Na+}$ | 1 | 61 | 1 |
| minus charge | $\ce{Mg^2+}$ | 2 | 20 | 3.0 |
| minus charge | $\ce{Ca^2+}$ | 2 | 14 | 4.4 |
| minus charge | $\ce{La^3+}$ | 3 | 0.88 | 69 |
| plus charge | $\ce{Cl-}$ | 1 | 250 | 1 |
| plus charge | $\ce{SO4^2-}$ | 2 | 29 | 8.6 |
| plus charge | $\ce{Fe(CN)6^3-}$ | 3 | 0.25 | 1000 |
| plus charge | $\ce{Fe(CN)6^4-}$ | 4 | 0.030 | 8300 |

Did you guess a third in the prediction? Or a ninth, because charges count squared? For the plastic with the plus charge it was a *thousandth*. A spoonful in a bathtub does what a small bucket of table salt did before.

And look which ion counts. Minus grains care for the plus ion of the salt, and plus grains for the minus ion. It is always the ion with the other sign, the one that fills the cloud. Lanthanum does it for the first kind of balls and would be nothing special for the second.

::: law law:dlv-schulze-hardy (The rule of Schulze and Hardy) {lean="none: a rule from measurements"}
The critical coagulation concentration falls steeply with the charge number $z$ of the ion that has the opposite sign to the grain. Written as a power,
$$ c_\mathrm{c} \propto \frac{1}{z^{\,n}} , $$ {#eq:dlv-rule}
$n$ lies between about 2 and 6, and it depends on the grain and on the ion. This is the **Schulze-Hardy rule**.
:::

Hans Schulze found it in 1882 with salts that bring metal sulfides down, and William Hardy extended it to grains with a plus charge [@overbeek1980].

## A sixth power or a second? {#sec:dlv-sixth-or-second}

What does the theory say? Look at @eq:dlv-corner. The stuff of the grains sets the Debye length of the corner, and the salt sets how many ions are needed for this length. For a salt whose two ions both have the charge number $z$ the ionic strength is $z^2c$. So $c_\mathrm{c}$ goes with $\varphi_*^4/z^2$. And with charge number $z$ the potential that one sees from outside, @eq:dlv-seen, has $ze$ in place of $e$.

*Weakly charged grains.* Then $\varphi_* = \varphi_0$, whatever the ions are. Only the second power is left, $c_\mathrm{c}\propto 1/z^2$.

*Strongly charged grains.* Then $\varphi_*$ sits at its ceiling, $4k_\mathrm{B}T/(ze)$. The ceiling is lower for higher charges. Its fourth power brings $1/z^4$, and together this is $1/z^6$.

::: example ex:dlv-rule (Two limits for one ion)
Table salt clears a liquid at 200 mmol/L. What does the theory say for a salt with two charges on each ion, and for one with three?

*Weakly charged:* $1/2^2 = 1/4$ and $1/3^2 = 1/9$. That is 50 and 22 mmol/L.

*Strongly charged:* $1/2^6 = 1/64$ and $1/3^6 = 1/729$. That is 3.1 and 0.27 mmol/L.

*Our model grain* with 30 mV is close to the weak end: 1/5.5 and 1/19.
:::

::: figure fig:dlv-sixth-or-second {fig=p8-11-sixth-or-second width=1}
How much less salt is needed, against the charge number. The two straight lines are the limits of the theory, computed. The points are the measured corners of the table above. For the points only the ion with the opposite sign has the higher charge.
:::

The sixth power agreed well with old measurements, and for a long time it was the pride of the theory. Theo Overbeek, one of its fathers, was the one who spoiled it. In 1980 he wrote that the sixth power cannot be the full explanation, because it needs a strong potential in the cloud, and most real grains do not have it when they clump [@overbeek1980].

Then why do the measured points lie so low? Because the ions do more than fill the cloud.

## Ions that stick {#sec:dlv-ions-that-stick}

An ion with three or four charges near a surface with many opposite charges feels a strong pull, and it may sit down *on* the skin. Then the charge of the grain itself gets smaller. The hill sinks for two reasons at once.

::: figure fig:dlv-ions-that-stick {fig=p8-11-ions-that-stick width=1}
A plus grain and an ion that sticks to it. With a little of it, some charge is left. With more, the charge is gone, and grains clump. With still more, the grain has turned to the other sign, and grains push each other off again. Below: the zeta potential of plastic balls against the amount of an ion that sticks. Measured, data from [@cao2018data].
:::

One can see it in the walk of the plastic balls. In a salt with $\ce{Fe(CN)6^3-}$ they go to the minus side at first, as plus grains do. Near 0.0004 mol/L they hardly move. In 0.003 mol/L they walk the other way [@galli2020data]. And where they do not move, there they clump, for they have no charge left to push with.

It does not even take three charges. Tianchi Cao and his colleagues gave plastic balls with a plus charge an ion with a single minus charge that is large and greasy, tetraphenylborate. It likes the skin of the plastic better than the water. With 0.001 mmol/L of it the balls had about +80 mV. Near 0.025 mmol/L they had none, and there they clumped at each meeting. With 10 mmol/L they had −77 mV and stayed apart, and only at several hundred mmol/L they clumped again [@cao2018data].

So there can be *too much* of a good thing. A salt that sticks clears the water at one dose and leaves it cloudy at a higher one, and only a great deal more salt clears it again. A works that doses its water must find the narrow place between too little and too much. This is one more reason for the row of jars.

The power $n$ then has no fixed value. A group around Tianbo Liu measured it with large round ions of about 2.5 nm, in which the charge can be chosen. The power grew from 2.6 for the weakest charge to 6.1 for the strongest one [@chu2018].

::: check chk:dlv-charges (Check yourself)
1. Grains of clay have a minus charge. Which salt clears the water with less: $\ce{Na2SO4}$ or $\ce{CaCl2}$? Give the reason in one sentence.
2. In the table the corner falls from 61 to 14 mmol/L between $\ce{Na+}$ and $\ce{Ca^2+}$. Which power of 2 is it closest to?
3. A works gives twice the usual dose of aluminium, and the water stays cloudy. What could have happened?
:::
