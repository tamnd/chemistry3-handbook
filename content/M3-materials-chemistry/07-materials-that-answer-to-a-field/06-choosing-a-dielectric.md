---
title: Choosing a dielectric
---

A drawer in a workshop has two capacitors with the same print, 100 nF. One is as large as a grain of rice, the other as large as a fingernail. Who would ever buy the large one?

## Much, or always the same {#sec:fie-choose}

The number on the print is true for a cool room and a small voltage. Warm both up to 85 °C. The large one, with a film of plastic, still has its 100 nF, give or take a few percent [@wikipediafilmcapacitor2026]. The small one may have lost half.

Makers sort ceramic capacitors into classes, and the class is a promise [@wikipediaceramiccapacitor2026].

| Class and letters | Solid | Permittivity | Promise |
| :----------- | :-------------------- | :----------- | :------------------------------------- |
| 1, C0G | oxides that only lean | 6 to 200 | ±0.54 % from −55 to 125 °C |
| 2, X7R | mostly barium titanate | thousands | ±15 % from −55 to 125 °C |
| 2, Y5V | barium titanate, near its peak | more thousands | +22 % to −82 % from −30 to 85 °C |

*Table: Three promises of makers. The words on the solids are ours.*

::: figure fig:fie-much-or-steady {fig=m3-07-much-or-steady width=1}
The room that each promise leaves, against temperature. The lines are limits from the letters of the class and not measured curves.
:::

Read the last line twice. Down to minus 82 percent is allowed. A part that is sold as 100 nF may have 18 nF on a hot day and still be good. Why does somebody buy it? Because it is small, and because there are jobs that do not mind.

Where do both sides come from? @sec:fie-too-warm has told you. In barium titanate the ion lies loosely, near a change, and so a small field moves it far. That gives the thousands. But "near a change" means that a few degrees matter. *The same looseness makes it strong and makes it unsteady.* You cannot buy one without the other.

There is a second price. The large permittivity is a promise for small fields. An ion in a valley can go to the side of the valley and not much further. Let us see how far one could trust the number 3000. At 35 MV/m it would mean a polarization of 0.93 C/m². A crystal in which *all* cells point one way has only about 0.26 (@ex:fie-polarization). So at this field the number must have become much smaller. Class 2 capacitors do lose capacitance when the voltage goes up, and a careful maker of circuits looks at the curve before the print.

So ask for the job first.

- *Keep the voltage of a chip steady.* It should hold much and sit close to the chip. Whether it holds 60 or 100 percent matters little. Class 2.
- *Set the tone of a radio or the beat of a clock.* It should always be the same. Class 1, or a plastic film.
- *Listen to a small sound.* Barium titanate also gets longer and shorter in a field, and in the other direction it turns shaking into a voltage. A class 2 capacitor in an amplifier can hear a knock on the case [@wikipediaceramiccapacitor2026]. Class 1.

## How much energy fits {#sec:fie-energy}

You had a formula for the energy in a capacitor in Volume P7, $\tfrac12 CU^2$. Put in $C = \varepsilon_0\varepsilon_\mathrm{r}A/d$ and $U = \mathcal{E}d$:

$$ W = \tfrac12\,\varepsilon_0\varepsilon_\mathrm{r}\frac{A}{d}\,\mathcal{E}^2d^2 = \tfrac12\,\varepsilon_0\varepsilon_\mathrm{r}\mathcal{E}^2 \times Ad . $$ {#eq:fie-energy}

$Ad$ is the volume of the solid. So each cubic metre holds $\tfrac12\varepsilon_0\varepsilon_\mathrm{r}\mathcal{E}^2$. The permittivity counts once and the field counts *twice*. A solid that leans little but bears a large field can win.

That leads to the last question of this chapter. How large may the field be?

## The field that breaks {#sec:fie-breaks}

::: definition def:fie-breakdown (Dielectric breakdown) {lean="none: a definition"}
**Dielectric breakdown** is what happens when the field in an insulator gets so large that it begins to conduct, all at once and along a narrow path. The field at which it happens is the *dielectric strength*, in megavolts per metre.
:::

::: figure fig:fie-field-breaks {fig=m3-07-field-that-breaks width=1}
A thin layer with a small fault. The first electrons come free there, each frees others, and a path burns through. Drawn from a description.
:::

In every solid there are a few loose electrons. In a small field they bump along and do no harm. In a large one, an electron gains so much energy between two bumps that it knocks out the next one. Now there are two, then four. A path opens, and it begins at a fault: a crack, a bubble, a foreign grain [@wikipediaelectricalbreakdown2026]. In a plastic the path chars and leaves a thread of carbon, which conducts from then on. The part is gone.

A chain breaks at its weakest link (you met this in Chapter 4 with cracks). A layer breaks at its worst spot. So a thin film has a much larger strength than a thick block of the same solid, for it has less room for bad spots. A film of silica of about a thousandth of a millimetre stands about 500 MV/m, and air only 3 MV/m [@wikipediadielectric2026].

| Solid | $\varepsilon_\mathrm{r}$ | Largest field, MV/m | Energy, J in 1 dm³ |
| :-------------------- | --: | --: | --: |
| air | 1 | 3 | 0.04 |
| polyethylene, thick piece | 2.25 | 19 | 3.6 |
| polyethylene, best film | 2.25 | 160 | 255 |
| PTFE, best film | 2.1 | 173 | 280 |
| mica | 5 | 118 | 310 |
| silica, film of 1 µm | 3.9 | 500 | 4300 |

*Table: Energy at the field that breaks, computed with @eq:fie-energy. Permittivities from [@wikipediapermittivity2026], fields from [@wikipediadielectric2026]; for mica we took 5 from a range of 3 to 6. No maker goes near these fields. A real part gets a fraction of them, and wires and case take room too.*

The first and the last line differ by a factor of a hundred thousand. Nearly all of this comes from the field.

*And barium titanate?* The page on ceramic capacitors has layers of about half a thousandth of a millimetre at 35 MV/m [@wikipediaceramiccapacitor2026]. With a permittivity that stayed at 3000, one would compute 16,000 J in 1 dm³. But you saw above that it cannot stay. When all cells point one way, no more than about $\tfrac12 \times 0.26 \times 35 \times 10^{6} = 4.6 \times 10^6$ J can have gone into one cubic metre by leaning, or 4600 J in 1 dm³. The true number lies below that. A formula was right, a number in it was right, and the product is nonsense, because the number was measured in another place.

So where are the capacitors that replace a battery? Look at the unit. The best line of the table is 4.3 kJ for one litre of solid, at its last moment. A lithium cell in a shop gives 540 kJ for each *kilogram* (@sec:pwr-energy-and-power). A litre of silica weighs 2.2 kg, so by mass the cell holds more than two hundred times as much. And a part for sale works far below the field that breaks it, for years, and has to carry its metal and its case. What a capacitor does better than a battery is something else: it gives all that it has in a moment. That is useful, and it is a danger. The capacitors in a device can still be full after the plug is out. Nobody opens a device to look at them.

## Back to the phone: tantalum {#sec:fie-tantalum}

In @sec:phn-five-jobs one of the five parts was the capacitor, and tantalum was named for it. Now you can ask the question that stood behind it. Tantalum is a *metal*. A current goes through it, so it cannot stand between two plates. What does it do in a capacitor?

It wears a skin. Tantalum covers itself with its oxide, $\ce{Ta2O5}$, as aluminium does with alumina. The metal is one plate, and its own oxide is the dielectric. The page on these parts gives the oxide a permittivity of 27 and a largest field of 625 MV/m [@wikipediatantalumcapacitor2026]. A permittivity of 27 looks poor beside the thousands of barium titanate. But look at @eq:fie-capacitor again. It has three handles, and the other two are free: a large area and a small distance. The metal is a sponge full of pores, so a large face fits into a small grain. And the skin is thin.

*How thin?* The page tells of a part with 220 µF for 6 V whose inner face has about 346 cm². That is more than half a sheet of office paper. The equation gives

$$ d = \frac{\qty{8.854e-12}{} \times 27 \times \qty{0.0346}{}}{220 \times 10^{-6}} = \qty{3.8e-8}{m} , $$

or 38 nm. At 6 V the field in this skin is 160 MV/m, a quarter of the largest one. Even so, it is 160 times the 1 MV/m with which we compared solids in this chapter.

So two solids answer the same aim, "small". Barium titanate leans much. Tantalum has a skin that leans less, but there is a lot of it, and it is thin. This skin has no peak at some temperature, for its ions only lean. Tantalum capacitors are used where the capacitance has to stay the same [@wikipediatantalumcapacitor2026]. All this is learned on paper. The part in a phone stays where it is.

## Four questions {#sec:fie-four-questions}

You can now ask a dielectric for its papers. The job decides which answer matters most.

1. How much does it lean? ($\varepsilon_\mathrm{r}$)
2. Does it stay the same when it gets warm, when the voltage goes up, and after ten years?
3. How large a field does it bear, in the thickness that you need?
4. How much does it lose as heat when the field goes back and forth?

A phone needs a part for each answer: small ceramic blocks of class 2 for the first question, some of class 1 for the second, a grain of tantalum where much charge must sit in little room, a thin layer of oxide in each switch of its chip for the third (Volume M11). And on top of all lies a sheet of glass that you touch all day.

::: check chk:fie-choosing-a-dielectric
1. A layer gets half as thick and the voltage stays. What happens to the capacitance, to the field and to the energy in one cubic centimetre?
2. In a circuit for a heart monitor one capacitor sets the time between two samples. The buyer finds one that is ten times smaller, with the letters Y5V. What do you say?
3. A plastic film of 1 µm stands 160 V. May one say that a block of 1 cm stands 1.6 million volts?
:::
