---
title: Solids that flow inside
---

Faraday had found more than one such solid. In 1833 he saw that silver sulfide conducts well when it is hot, and loses this again when it cools [@faraday1849]. A metal does the opposite. For eighty years nobody could say what was going on, because nobody could look inside.

## A jump at 147 °C {#sec:hop-jump}

Silver iodide shows it best. Warm it slowly, and its conductivity grows slowly, as in salt. At 147 °C it jumps up about 4000 times [@wikipediafastion2026; @yamamoto2017]. Above this it is more than 100 S/m [@zhang2015agi], twenty times better than sea water. The solid does not melt there. A new crystal has formed.

::: figure fig:hop-jump {fig=m2-11-silver-iodide-jumps width=1}
The conductivity of silver iodide. The height of the jump and the value on the hot side are measured.
:::

In the cold form each silver ion sits between four iodide ions, and each has its own place [@cod1529745]. Such a solid needs faults before anything can move. In the hot form the iodide ions stand at the corners and in the middle of a cube [@cod1509384]. And the silver? It is hard to say where it is. This is the point.

## More places than ions {#sec:hop-more-places}

Count the places. The cube of the hot form holds two iodide ions, so it needs two silver ions. On each face there are four places where a silver ion has four iodide ions around it, all equally good. A face belongs to two cubes, so the cube has $6 \times 4/2 = 12$ of them.

::: figure fig:hop-places {fig=m2-11-more-places-than-ions width=1}
A cube of hot silver iodide. Places that touch each other through a common window are joined by lines. Edge 510.6 pm [@cod1509384].
:::

Two ions for twelve places: 83 percent are empty. Compare this with salt at 1000 K, where one place in 10,000 is empty. No fault is needed here. The emptiness belongs to the crystal. There are still more places, with three or six neighbours, and the silver ions pass through them on their way [@wikipediasilveriodide2026].

So the silver ions have no order. They hop from place to place between iodide ions that stay in their pattern. In one crystal there are a frame that is solid and a part that flows.

::: definition def:hop-fast-ion (Fast ion conductor) {lean="none: a definition, with nothing to prove"}
A **fast ion conductor** is a solid that conducts with ions about as well as a salt solution or a molten salt. It has three marks:

1. There are more equal places than ions that move.
2. The hills between these places are low.
3. The other ions form a frame that stays.
:::

There is no sharp border. A common range is 0.01 to 10 S/m at room temperature, and some solids do better [@wikipediafastion2026].

::: example ex:hop-silver (How fast does the silver move?)
*Hot silver iodide has 100 S/m at 420 K. The cube has an edge of 510.6 pm and holds two silver ions. Find $D$. Then find the hops in a second, for a step of 180.5 pm to the next place.*

*Carriers.* All silver ions count:
$$ n = \frac{2}{(\qty{5.106e-10}{m})^3} = \qty{1.50e28}{m^{-3}} . $$

*Diffusion coefficient.* Turn the law of Nernst and Einstein around:
$$ D = \frac{\kappa k_\mathrm{B}T}{nq^2} = \frac{100 \times \qty{1.381e-23}{} \times 420}{\qty{1.50e28}{} \times (\qty{1.602e-19}{})^2} = \qty{1.5e-9}{m^2/s} . $$

*Hops.* $\Gamma = 6D/s^2 = \qty{2.8e11}{s^{-1}}$, or one hop in 3.6 ps.

*Look back.* A silver ion in water has $\qty{1.69e-9}{m^2/s}$ at 25 °C (@sec:mob-two-jobs). So silver moves through this solid about as fast as through water. And with $10^{13}$ tries in a second about one try in 36 is a hop. In salt it was one in 11,000, and at a much higher temperature.
:::

These ions do not hop one after the other without a care for their neighbours, as the law wants it. So take the 3.6 ps as a first look.

## Are they ions, or electrons? {#sec:hop-weigh}

A meter shows a current. It does not say who carries it. Electrons could do it, as in a metal. How do you find out?

You weigh. When a silver ion carries the current, silver has to come with it. Let a current go through a silver plate, then through the solid, and then through a second silver plate. The first plate loses silver, and the second one gains the same mass. For each 96.5 C that ions carry, 108 mg of silver must move. If electrons did it, neither mass would change. Carl Tubandt wrote about currents in crystals of salts from 1914 on [@tubandt1914], and the method has his name. In 1972 it gave a share of 1.00 for silver ions in a solid out of silver iodide and a phosphate of silver, which conducts at 25 °C [@takahashi1972].

So a good conductor need not be a metal. Look at who walks before you give it a name.

## Low hills {#sec:hop-low-hills}

Many empty places are not enough. In fluorite each second cube of fluoride ions is empty (@sec:hol-all-small), and still next to nothing runs at room temperature. The second mark is a low hill.

::: example ex:hop-low-hill (0.10 or 0.60 eV)
*Two solids have $10^{13}$ tries in a second at 300 K, one with a hill of 0.10 eV and the other with 0.60 eV. How often does an ion hop?*

$$ \begin{aligned} \Gamma_1 &= 10^{13}\,\mathrm{e}^{-\qty{0.10}{}/\qty{0.02585}{}} = \qty{2.1e11}{s^{-1}} , \\ \Gamma_2 &= 10^{13}\,\mathrm{e}^{-\qty{0.60}{}/\qty{0.02585}{}} = \qty{830}{s^{-1}} . \end{aligned} $$

*Look back.* The ratio is 250 million. Five tenths of an electronvolt lie between a solid that conducts like a solution and one that blocks.
:::

Why are the hills in hot silver iodide so low? Compare the narrowest point with the place itself. In salt the distance to the neighbours shrinks from 282 to 230 pm, by 18 percent. In hot silver iodide it shrinks from 285 to 271 pm, by only 5 percent. The ion is hardly squeezed on its way. Besides, a silver ion and an iodide ion are both soft (@sec:hol-soft), and their electrons give way.

Other solids get there in other ways. *Beta-alumina* is an oxide of aluminium and sodium. It is built of dense blocks with loose layers between them, and the sodium ions run in these layers (@fig:hop-frame). There are more places than ions, and even some sodium ions more than the formula needs [@wikipediabetaalumina2026]. The hill is 0.16 eV, and at 25 °C the crystal has about 2 S/m along the layers [@fielder1974]. Across them it is nearly closed. In a block of many small grains the layers point everywhere, and at 300 °C it conducts three to five times less than one good crystal [@zhu2021].

::: figure fig:hop-frame {fig=m2-11-frame-and-flow width=1}
Two kinds of frame. Left, ways in all directions, drawn flat. Right, a layer between two walls.
:::

In a solid of rubidium, silver and iodine the hill is only 0.11 eV [@arzigian1980]. Here one more thing happens. When many ions are close together, one that climbs is pushed by one that rolls down. Several ions move as a group, and the hill for the group is lower than the hill for each [@he2017].

::: figure fig:hop-check-marks {fig=m2-11-check-three-marks width=0.8}
Four invented solids.
:::

::: check chk:hop-three-marks
1. Which solid in @fig:hop-check-marks is a fast ion conductor? What is missing in each of the others?
2. At 147 °C the conductivity of silver iodide jumps up. Which of the three marks does the crystal win there?
3. A current goes through a solid between two silver plates, and neither plate changes its mass. Who carried the current?
4. Copper conducts better when it is colder, and beta-alumina when it is warmer. Why?
:::
