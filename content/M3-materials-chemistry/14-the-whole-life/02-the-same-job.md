---
title: The same job
---

By the kilogram, aluminium costs almost eight times as much energy as steel. So a friend of the climate takes steel, and the case is closed? Not yet. He forgot to ask how many kilograms he needs.

## The poles again {#sec:las-poles-again}

The job is the one of the bet. The pole lies on two supports that are 50 cm apart, it carries 100 N in the middle, and it bends by 10 mm (@ex:idx-tent-pole).

::: example ex:las-poles (Five poles and their bills)
*What you know.* The masses from Chapter 5, and the energies of one kilogram as the materials are sold: steel 20.1, aluminium 155 and timber 8.5 MJ/kg [@wikipediaembodiedenergy2026]. For new magnesium it is 265 MJ/kg and for titanium 703 [@nuss2014]. How large is the bill of each pole?

*Plan.* Multiply, as in @eq:las-bill, with the mass in kilograms.

*Do.*

| Pole | Mass / g | $H_\mathrm{m}$ / MJ kg⁻¹ | Bill / MJ |
| --- | ---: | ---: | ---: |
| steel, full | 159 | 20.1 | 3.2 |
| titanium alloy, full | 121 | 703 | 85 |
| aluminium alloy, full | 94 | 155 | 14.5 |
| aluminium alloy, tube | 30 | 155 | 4.7 |
| magnesium alloy, full | 76 | 265 | 20 |
| pine | 43 | 8.5 | 0.37 |

*Look back.* Pine wins by a factor of nine. The order steel, aluminium, titanium is the same as in the list by the kilogram. But look at the distances. By the kilogram aluminium costs 7.7 times as much as steel. By the pole it is 4.6 times, and the *tube* costs only 1.5 times as much. And the pole of steel has a problem that you know: it does not come back when the load is taken off (@sec:idx-where). A pole of the same steel that stays straight weighs 198 g and costs 4.0 MJ. The tube of aluminium costs 4.7. Now they are almost equal.
:::

::: figure fig:las-same-job {fig=m3-14-same-job-not-same-mass width=1}
Left, the energy of one kilogram. Right, the energy of one pole that does the job. The order and the distances change, because each material needs another mass. Computed from the table of the example.
:::

Carbon fibre is the best lesson. New fibre has 229 MJ/kg [@eslamifarsani2026]. If two thirds of the mass of a pole are fibre, which is our assumption, the fibre in one kilogram of the pole stands for 153 MJ. By the kilogram that is the same as aluminium. But the pole weighs only 34 g, so its bill is 5.2 MJ and not 14.5, and the resin is not counted yet. By the kilogram they are twins. By the job one is almost three times cheaper than the other.

So a list by the kilogram answers a question that nobody asked. We will meet this wrong list once more at the end (@mis:las-by-the-kilogram).

## Energy as an aim {#sec:las-energy-index}

You know a better way than a table with six rows. In Chapter 5 we took the free size out of two equations, and a number remained that orders *all* materials for one job. There the aim was the mass. Nothing forbids us to take the energy as the aim.

::: derivation der:las-energy-index (The pole with the smallest bill) {lean="none: one line of algebra on a derivation of Chapter 5"}
*The mass.* For a full round pole with a given stiffness $S$ and length $L$ we found $m = \left(\pi S L^5/12\right)^{1/2}\,\rho/E^{1/2}$, see @eq:idx-pole.

*The aim.* Now $Q_\mathrm{make} = m\,H_\mathrm{m}$ shall be small.

*Put the first into the second.*

$$
Q_\mathrm{make} = \left(\frac{\pi S L^5}{12}\right)^{1/2} \cdot \frac{\rho H_\mathrm{m}}{E^{1/2}}
$$

The first bracket is the job. So the best material has the largest

$$
\frac{E^{1/2}}{\rho H_\mathrm{m}}.
$$ {#eq:las-energy-index}
:::

Look at what stands below the line: $\rho H_\mathrm{m}$. A mass for each litre, times an energy for each kilogram, is *an energy for each litre*. For steel it is $7.86 \times 20.1 = 158$ MJ/L, for aluminium 420, for titanium 3110, for pine 3.9. This is a new number of the material, and we can draw a map with it, as in @fig:idx-guide.

::: figure fig:las-second-index {fig=m3-14-second-index-on-a-map width=1}
Stiffness against the energy behind one litre, both on scales with powers of ten. The line has the slope 2 and belongs to a bent pole. A material on the line through steel gives a pole with the same bill as steel. Above and to the left of it, the bill is smaller. Computed from the values of Chapter 5 and the energies of this one.
:::

In @fig:las-second-index the line through steel leaves aluminium, magnesium, titanium and the carbon fibre on its wrong side. Only pine stays on the good side, and it is far away from the line. Pine needs 0.37 MJ where steel needs 3.2.

Is the tube on the map? No. The map knows materials and no shapes. A tube of aluminium divides the bill by three, and this is as much as a new material would give (@ex:idx-tube). The map also knows nothing of rot, price, or the sleeve through which the stick did not fit. It gives you a first word and not the last one.

## The part that must pay first {#sec:las-pay-back}

A tent pole lies in the grass. It costs energy only once. A part of a car is another case, because it is carried around. Each kilogram has to be sped up at each traffic light. A lighter part saves a little petrol on each kilometre, but it has cost more energy at the start. *After how many kilometres is it paid?*

Give both parts a line. It starts at the energy of making, and it climbs with the use:

$$ Q(N) = Q_\mathrm{make} + q\,N $$

Here $N$ is the number of kilometres and $q$ the energy that one kilometre costs. The light part 2 starts higher and climbs more slowly than the heavy part 1. The two lines meet when

$$
N_\ast = \frac{Q_\mathrm{make,2} - Q_\mathrm{make,1}}{q_1 - q_2}.
$$ {#eq:las-break-even}

In words: *what it costs more, divided by what it saves each time*. You need no formula for this. You have done it with a yearly ticket for the bus.

::: example ex:las-half-recycled (Half new, half old)
*What you know.* A new block of aluminium has 134.6 MJ/kg and one from scrap 5.5 [@epawarmpackaging2023]. What does the metal cost if half of it is scrap?

*Do.* $0.5 \times 134.6 + 0.5 \times 5.5 = 70$ MJ/kg.

*Look back.* Half the scrap gives half the bill. The part from scrap costs almost nothing, so only the new metal counts. Each percent of new metal costs 1.3 MJ/kg.
:::

::: example ex:las-pay-back (A lighter part for a car)
*What you know.* A part of structural steel in a car has 10 kg. It is bent, and it is replaced by one of aluminium alloy with the same stiffness. A car with an engine that burns petrol saves 0.25 to 0.48 L for each 100 km if it gets lighter by 100 kg and the engine is made smaller too [@candela2024]. We choose 0.35 L. When is the part paid?

*Plan.* First the mass of the new part with the index of Chapter 5. Then both bills, then the saving, then @eq:las-break-even.

*Do.* For a bent pole the masses go with $\rho/E^{1/2}$. Steel has $E^{1/2}/\rho = 1.80$ and the aluminium alloy 3.05, so the new part has $10 \times 1.80/3.05 = 5.9$ kg.

The bills are $10 \times 29.2 = 292$ MJ for the steel and $5.9 \times 134.6 = 794$ MJ for new aluminium. This is 502 MJ more.

The car gets lighter by 4.1 kg. For each 100 km this saves $0.35 \times 0.041 = 0.0144$ L, and with 34.2 MJ/L it is 0.49 MJ.

$$ N_\ast = \frac{502}{0.49} \times 100~\text{km} \approx 102{,}000~\text{km} $$

With half recycled metal the new part has 413 MJ. Now only 121 MJ must be paid, and this takes 25,000 km.

*Look back.* Our guess is that many cars drive so far in their life, and some never do. So the answer to "is aluminium better for the car?" is neither yes nor no. It is a distance. And the scrap in the metal changes this distance more than any trick with the shape.
:::

::: figure fig:las-pay-back {fig=m3-14-light-part-pays-back width=1 interactive=light-part-pays-back}
Energy against distance for the two parts of the example, computed. The light part starts higher and climbs more slowly. The lines cross where it is paid. On the web page you change the share of scrap and the petrol that is saved.
:::

What was chosen in this example? The 0.35 L. If the engine stays as it was, the car saves only 0.16 to 0.24 L [@candela2024]. With 0.20 L the crossing moves out to 179,000 km. The result is as uncertain as this choice, and an honest text prints both.

For an electric car the same source has 0.47 to 1.17 kWh for each 100 kg and 100 km. With 0.8 kWh the part saves 0.12 MJ on 100 km. That is less than with petrol, since a motor turns more of its energy into motion and gets some of it back when it brakes. The crossing would be near 425,000 km. But careful: a megajoule from the plug and a megajoule of petrol are not the same good. Behind one there may be two or three of coal, or a windmill.

And a shelf? It carries its books and does not move. Its use costs nothing, whether it is light or heavy. Then $q_1 - q_2 = 0$, and the lines never meet (@fig:las-slope-of-the-use). *A lighter part pays only where something carries it.*

::: figure fig:las-slope-of-the-use {fig=m3-14-slope-of-the-use width=1}
The same part of aluminium in place of steel, new metal, in three lives. What is still to be paid falls quickly in a car with a smaller engine, slowly in an electric one, and not at all in a shelf. A model with the numbers of the text.
:::

::: check chk:las-same-job
1. In @fig:las-check-cross three parts do the same job in a vehicle. Which one is best for a van that drives 20,000 km a year for ten years, and which one for a carriage in a museum?
2. A part of plastic costs 40 MJ more than one of steel, and it saves 0.2 MJ on 100 km. After how many kilometres is it paid?
3. Derive with one line what stands in the place of @eq:las-energy-index for a *plate* that is bent.
4. Titanium has the best strength for its mass of all the metals here. Say in one sentence why nobody makes tent poles of new titanium for the sake of the climate.
:::

::: figure fig:las-check-cross {fig=m3-14-check-where-they-cross width=1}
Three invented parts A, B and C with the same job. A model with chosen numbers.
:::
