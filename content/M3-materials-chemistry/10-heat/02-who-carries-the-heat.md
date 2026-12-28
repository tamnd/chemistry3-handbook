---
title: Who carries the heat
---

Heat goes through a slab because one side is warmer. T2 has the law for it (@law:cdc-fourier). It says how much goes through when you know one number of the solid, the thermal conductivity. T2 writes it $\lambda$. In this volume $\lambda$ is the wavelength of light, so the conductivity gets an index and is written $\lambda_\mathrm{th}$.

The law does not say *why* this number is 401 for copper and 0.2 for acrylic glass. Who carries the heat?

## Two carriers {#sec:xpn-two-carriers}

*Electrons.* In a metal some electrons belong to no single atom. They run through the whole crystal. An electron from the warm side has a little more energy, and it takes this energy along.

*Vibrations.* The atoms hang together by bonds. When one shakes, its neighbour begins to shake, and a wave runs through the crystal. This works in every solid, with free electrons or without.

::: figure fig:xpn-carriers {fig=m3-10-two-carriers width=1}
Left, electrons take the energy through a metal. Right, a wave of shaking atoms takes it through a crystal with no free electron.
:::

For both the same three things count. How much energy does a carrier take along? How fast does it go? And how far does it come before something throws it off its way?

Take out your prediction. A pure diamond conducts heat with 2320 W/(m K) at 25 °C. Copper has 401 [@ho1972]. So diamond is almost six times *better*, and it does this without one free electron. Its atoms are light, and its bonds are stiff. The wave runs fast. In a clean and regular crystal it also runs far.

If you wrote "hardly at all", you thought of the current. You are in good company, and @mis:xpn-only-current comes back to it.

## In a metal the two conductivities go together {#sec:xpn-wiedemann-franz}

In a metal the electrons carry the current, and they also carry most of the heat. So both conductivities should go together. They do, and there is one number behind it.

::: law law:xpn-wiedemann-franz (Wiedemann and Franz) {lean="none: a law about metals; its constant comes from the theory of free electrons, which we do not derive here"}
In a metal the thermal conductivity and the electrical conductivity $\kappa$ are tied by the temperature:
$$ \lambda_\mathrm{th} = L_0\,\kappa\,T , \qquad L_0 = \frac{\pi^2}{3}\left(\frac{k_\mathrm{B}}{e}\right)^2 = \qty{2.44e-8}{W.ohm/K^2} . $$ {#eq:xpn-wiedemann-franz}
:::

::: example ex:xpn-electrons (Heat from a measured current)
*Question.* Copper has $\kappa = \qty{5.84e7}{S/m}$ at 25 °C [@wikipediaresistivity2026]. What is its thermal conductivity?

*Compute.* $2.44 \times 10^{-8} \times 5.84 \times 10^{7} \times 298 = \qty{425}{W/(m.K)}$.

*Compare.* The measured value is 401. The law is 6 percent too high.

*Look back.* Nobody measured heat for this number. A meter for resistance and a thermometer were enough.
:::

| Metal | $\lambda_\mathrm{th}$ from the law | measured |
| --- | ---: | ---: |
| silver | 451 | 429 |
| copper | 425 | 401 |
| aluminium | 269 | 237 |
| iron | 74 | 80 |
| lead | 35 | 35 |

The values are in W/(m K) at 25 °C, computed from the resistivities of [@wikipediaresistivity2026] and measured in [@ho1972]. The metals differ by a factor of twelve, and the law follows them. For iron the measured value is larger than the law allows for electrons, and there the vibrations help.

## What stops a wave {#sec:xpn-what-stops}

In a solid with no free electrons all depends on how far a wave runs. Many things stop it.

::: figure fig:xpn-what-stops {fig=m3-10-what-stops-a-vibration width=1}
A wave in a perfect crystal, and three things that throw it off its way. A glass has no order at all, and each step is a fault.
:::

- *Foreign atoms.* An atom that is heavier or lighter than its neighbours does not swing with them. The wave is scattered.
- *Borders of grains* (@def:spo-boundary). The pattern ends there and goes on in another direction.
- *Other waves.* When it is hot, there are many waves, and they disturb each other. So alumina falls from 33 W/(m K) at 20 °C to 7.2 at 1000 °C [@munro1997].
- *No pattern.* In a glass the wave comes hardly further than from one atom to the next. This is why glass has only about 1 W/(m K).

Faults also slow down the electrons in a metal. That is why an alloy is a worse conductor than the metal that it is made from. Iron has 80 W/(m K), and stainless steel has 14.3 at 27 °C [@hust1984]. With 18 percent of chromium and 8 of nickel by mass, more than a quarter of its atoms are not iron.

::: figure fig:xpn-ladder {fig=m3-10-ladder-of-conductors width=1}
Twelve solids on a line of powers of ten. Metals, ceramics and polymers do not lie in three separate groups.
:::

| Solid | State | $\lambda_\mathrm{th}$ in W/(m K) | $\alpha_\mathrm{L}$ in 10⁻⁶/K |
| --- | --- | ---: | ---: |
| diamond | pure crystal, type IIa | 2320 | 1.0 |
| silver | pure | 429 | 19.2 |
| copper | pure | 401 | 16.7 |
| aluminium nitride | dense and pure ceramic | 272 | |
| aluminium | pure | 237 | 23.0 |
| silicon | pure crystal | 149 | 2.3 |
| carbon steel | 0.8 to 1 % carbon | 46 (at 100 °C) | 13.2 |
| alumina | dense ceramic | 33 | 4.6 |
| stainless steel | with chromium and nickel | 14.3 (16.3 at 100 °C) | 15.9 |
| fused silica | glass | 1.38 | 0.52 |
| borosilicate glass | type 3.3 | 1.2 (at 90 °C) | 3.3 |
| soda-lime glass | drinking glass | 0.7 to 1.3 | 9.0 |
| acrylic glass | PMMA | 0.17 to 0.20 | 75 |
| wood | mahogany, across the grain | 0.16 | |

This is Table G. Its last column belongs to the next section. If nothing else is said, the values hold near 20 to 27 °C. They come from [@ho1972] for the elements, [@munro1997] for alumina, [@duarte2021] for aluminium nitride, [@shelton1934] and [@hust1984] for the steels, [@corning2015] and [@schott2026] for two glasses, and [@wikipediathermalconductivities2026] for the last three rows. The expansion is from [@corruccini1961], and for the glasses from [@corning2015], [@schott2026] and [@wikipediasodalimeglass2026].

A word on the first row. Diamonds are not all alike. A common one, with nitrogen in it, has 900 W/(m K) [@ho1972]. A small share of foreign atoms costs more than half of the conductivity.

## How far does heat get in a handle? {#sec:xpn-handle}

Now the handle. Heat comes in at the pan and runs along the rod. On its way it leaves through the sides into the air. So the rod gets colder with each centimetre. How quickly?

Two things fight. The rod leads heat on, and this goes with $\lambda_\mathrm{th}$ and with its cross-section $A$. The air takes heat away, and this goes with the perimeter $u$ of the cross-section and with a number $h$. This $h$ tells how many watts the air takes from each square metre for each kelvin. A balance on a slice gives one length out of the four numbers. You do this balance in @exr:xpn-derive-decay.

$$ \ell = \sqrt{\frac{\lambda_\mathrm{th}A}{hu}} $$ {#eq:xpn-decay}

In a long rod the extra temperature falls to $1/\mathrm{e}$, or 37 percent, over each length $\ell$. In a rod of the length $L$ that ends in air it is
$$ T(x) = T_\mathrm{air} + (T_\mathrm{pan} - T_\mathrm{air})\,\frac{\cosh\big((L-x)/\ell\big)}{\cosh(L/\ell)} . $$ {#eq:xpn-handle}

The word *cosh* only says that little heat leaves through the small end.

::: example ex:xpn-handle (Four handles of one shape)
*Given.* A bar of 20 mm by 4 mm, 150 mm long, on a pan of 180 °C. The air has 20 °C, and we choose $h = \qty{10}{W/(m^2 K)}$ for still air in a kitchen. So $A = \qty{80}{mm^2}$ and $u = \qty{48}{mm}$.

*Stainless steel.* With 16.3 W/(m K) we get $\ell = \sqrt{16.3 \times 8.0 \times 10^{-5}/(10 \times 0.048)} = \qty{0.052}{m}$.

*Its end.* $L/\ell = 2.88$, and $\cosh 2.88 = 8.9$. So the end has $20 + 160/8.9 = \qty{38}{°C}$.

*The others.*

| Solid | $\ell$ | End |
| --- | ---: | ---: |
| copper | 259 mm | 156 °C |
| aluminium | 199 mm | 143 °C |
| carbon steel | 87 mm | 76 °C |
| stainless steel | 52 mm | 38 °C |
| wood | 5 mm | 20 °C |

*Look back.* Copper conducts 25 times better than stainless steel, but its length $\ell$ is only 5 times larger. The square root does this. So a handle that is twice as good needs a solid that is four times worse as a conductor.
:::

::: figure fig:xpn-handle {fig=m3-10-handle-along-its-length width=1 interactive=handle-along-its-length}
The temperature along the handle for the five solids of the example, computed. On the web page you move the conductivity and the length.
:::

Nerve ends in the skin begin to report pain near 43 °C [@caterina1997]. Take this as the limit for a hand. The steel handle falls below it 11 cm from the pan. The first ten centimetres are still too hot, and this is why a good handle is longer than the hand that holds it.

The model asks for one thing only. A handle must also carry the pan, stand water, and stand 180 °C at its root. So real handles often have a neck of steel and a grip of something else.

## Under a chip it is the other way round {#sec:xpn-chip}

A chip makes heat in a small place, and the heat has to leave. Here the *best* conductor is wanted.

::: example ex:xpn-chip (A plate under ten watts)
*Given.* A chip of 1 cm² makes 10 W. It sits on a plate of 1 mm. How much warmer is the upper face of the plate than the lower one?

*The flux.* 10 W through 1 cm² are $10^5$ W/m².

*The drop.* From @eq:cdc-slab the drop is $J_q d/\lambda_\mathrm{th} = 10^5 \times 10^{-3}/\lambda_\mathrm{th} = \qty{100}{W/(m.K)}/\lambda_\mathrm{th}$, in kelvins. Copper costs 0.25 K, aluminium nitride 0.37 K, alumina 3.0 K, and acrylic glass 500 K.

*Look back.* The acrylic glass would be gone long before that, so the number says "impossible". Alumina costs twelve times more than copper, but 3 K are no trouble for a chip.
:::

::: figure fig:xpn-chip {fig=m3-10-chip-and-base width=1}
The drop in a plate of 1 mm under 10 W on 1 cm². The open bars conduct a current too, and they need a layer that stops it.
:::

Which plate is the best? The question has no answer without the rest of the job. Copper wins with heat, and it would connect all wires of the chip with each other. Alumina conducts no current, and it is a common ceramic. Aluminium nitride conducts no current and leads heat eight times better. So it is used where 3 K are too much, or where the chip makes 100 W and not 10.

::: figure fig:xpn-check-handle {fig=m3-10-check-which-handle width=1}
Three handles of one shape on the same pan. The names are gone.
:::

::: check chk:xpn-handle
1. One curve in @fig:xpn-check-handle belongs to stainless steel, one to aluminium and one to glass. Which is which?
2. Read $\ell$ for curve B. It is the place where 59 °C of the 160 °C are left, if the rod is long.
3. A handle is made half as thick, 2 mm in place of 4. Does its end get warmer or colder?
4. Zinc has the electrical conductivity $\qty{1.66e7}{S/m}$ at 25 °C. Estimate its thermal conductivity.
:::
