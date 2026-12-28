---
title: A front that walks
---

A bed is filled from one end with a mixture of two gases. For two hours and more only one of them comes out. Then, within minutes, the other one is there as well. What did the bed do in all this time?

## Full, empty and a zone between {#sec:mbr-front}

Think of a long bench where each seat takes the first person who comes by. The first seats are taken at once. Whoever comes later must walk past them to the first free one. So at each moment there are three parts: a full part, an empty part, and between them a short zone where seats are being taken (@fig:mbr-front-in-a-bed).

::: figure fig:mbr-front-in-a-bed {fig=t2-12-front-in-a-bed width=1 interactive=mbr-front-in-a-bed}
Above, the gas along the bed at one moment. Below, the gas at the exit against the time. Computed with a front that keeps its shape. In the web edition you move the time and the width of the front.
:::

The zone walks through the bed. It is called the *front*. As long as it is inside, the gas at the exit is clean, and nothing there tells you how far the front has come. Then it reaches the end.

::: definition def:mbr-breakthrough (Breakthrough curve)
A **breakthrough curve** shows the concentration at the exit of a bed against the time. The *breakthrough* is the moment when the held substance first reaches the limit that is allowed there.
:::

## How fast does it walk? {#sec:mbr-front-speed}

The front walks far more slowly than the gas. The gas needs a minute or two through the bed, and the front needs hours. You get its speed from counting.

::: theorem thm:mbr-front-speed (The speed of a front) {lean="none: a balance of amounts for a front that keeps its shape"}
A gas brings the flux $N$ of a substance into a bed, in mol for each square metre of the bed and second. A cubic metre of the bed weighs $\rho_\mathrm b$, and a kilogram of it holds $q$ when it is full. If the front keeps its shape, it walks with the speed
$$ w = \frac{N}{\rho_\mathrm b\, q} . $$ {#eq:mbr-front-speed}
The little gas that stands between the grains is left out.
:::

::: derivation der:mbr-front-speed
In the time $t$ the amount $Nt$ enters through each square metre. In this time the front walks the way $wt$. Behind it the bed is full and in front of it the bed is empty. So the bed has gained $\rho_\mathrm b q\,wt$. Nothing has left at the exit. The two amounts are equal, and $t$ goes out.
:::

The formula has no word about how fast the molecules go into the grains. That changes the *width* of the front, and not its speed.

::: example ex:mbr-front (A real bed)
In an open study a bed of zeolite 13X was 273 mm long and 30 mm wide, and it held 0.121 kg. A mixture with equal parts of carbon dioxide and nitrogen came in at close to 1 bar [@buchner2026]. The carbon dioxide entered with 3.4 × 10⁻⁵ mol/s. In the mixture the bed held 3.67 mol/kg of it. When does the carbon dioxide come out?

*Room in the bed.* 0.121 × 3.67 = 0.444 mol.

*Time to fill it.* 0.444/(3.4 × 10⁻⁵) = 13,000 s, or 3.6 h. So the front walks 273 mm in 3.6 h, or 7.6 cm in an hour.

*What did they see?* The paper does not count in hours. Its unit of time is the empty volume of the bed divided by the flow of the gas. The nitrogen reached the end after 7.7 units and the carbon dioxide after 94.1. The paper says that one unit is 135.6 s. That makes 17 minutes and 3.5 h. But if we compute the unit from the size of the bed and the flow of 100 mL in a minute, we get 116 s, and then the times are 15 minutes and 3.0 h. We do not know why the two differ, so we give both.

*Is this a fault of the formula?* No. The 3.6 h hold for the middle of the front. Its foot comes earlier, by a few minutes or by half an hour.
:::

In the same study thermometers sat inside the bed. It had 21 °C at the start, and when the front went by, they showed 51 to 55 °C. A molecule that sits down on a wall gives off heat. A warm bed holds less, so the front of a real bed is broader than a front without this heat.

## Why some fronts stay sharp {#sec:mbr-sharp-fronts}

You would think that a front gets broader and broader on a long way, as a drop of ink does. In many beds it does not. The reason is the shape of the loading curve.

::: figure fig:mbr-front-stays-or-spreads {fig=t2-12-front-stays-or-spreads width=1}
Two loading curves and what they do to a front. On the left the curve climbs steeply and then goes flat, and the front stays short. On the right the curve bends up, and the front gets longer. The curves are invented.
:::

Look at the foot of the front, where the gas is thin. If the curve starts steeply, the solid holds a lot of this thin gas, so the foot walks slowly. The dense part behind it finds most seats taken and walks fast. It runs into the foot, and the front is pushed together. The zeolite with carbon dioxide has such a curve.

If the curve bends the other way, the thin foot runs ahead, and the front spreads. And when you *empty* a bed that had a sharp front, the roles change. The tail is thin gas over a solid with a strong grip. It leaves slowly, and it goes on for a long time. That is the reason why emptying takes longer than filling.

## When do you change over? {#sec:mbr-change-over}

You cannot wait until the bed is full. At the first trace at the exit you must change to the other bed. What lies in the front at this moment is lost: half of the seats in the zone are still free.

::: figure fig:mbr-unused-bed {fig=t2-12-unused-bed width=1}
The bed at the moment of the first trace. The pale part of the seats has not been used. Computed for a bed of 2 m and a front of 0.4 m.
:::

Take a bed of 2 m and a front that is 0.4 m long and walks 0.18 m in a day. These are our round numbers. The foot comes out when the middle has gone 1.8 m, after 10 days. Of the bed, half a front is lost, 0.2 m. So 90 percent is used. The bed would be full after 11 days, and nobody waits for this last day.

| Length of the front in m | 0.2 | 0.4 | 0.8 | 1.2 |
| --- | ---: | ---: | ---: | ---: |
| first trace after days | 10.6 | 10.0 | 8.9 | 7.8 |
| share of the bed that is used | 95 % | 90 % | 80 % | 70 % |

The loss belongs to the *front*, not to the bed. In a bed twice as long the same 0.2 m are lost, and they are only 5 percent. So long beds use the solid well. But the pump pays for the length, as Chapter 6 shows.

And the exit gives no warning before the foot is there. The gas is as clean on the last good day as on the first one. This is why nobody trusts a bed only because it worked yesterday.

::: check chk:a-front-that-walks
@fig:mbr-check-change-over shows the exit curves of two beds with the same length and the same solid.

1. After how many hours do you change bed A if 5 percent of the entry is allowed? And bed B?
2. The middle of both curves is at the same time. What does this tell you about the two beds?
3. Which bed wastes more of its solid?
4. The gas now brings twice as much of the substance, and the loading stays the same. What happens to the middle of the curves?
:::

::: figure fig:mbr-check-change-over {fig=t2-12-check-change-over width=1}
For @chk:a-front-that-walks. The concentration at the exit, as a share of the one at the entry, against the time. The curves are invented.
:::
