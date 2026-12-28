---
title: Whose steam?
---

The refinery of the last section had water of 90 °C and nobody to take it. The power station had steam and three takers in one year. Both streams were "waste heat". One was worth a pipe, and one was not. What is the difference, if a joule is a joule?

## A ladder, and only down {#sec:twn-ladder}

Heat goes by itself from hot to cold. So a stream can warm everything that is colder than itself, and nothing that is hotter. That is the first rule of the whole trade, and @fig:twn-ladder is this rule as a picture.

::: figure fig:twn-ladder {fig=t4-13-ladder-of-temperatures width=1}
A ladder of temperatures. On the left are streams that give heat, on the right are jobs that need it. An arrow may go level or down, never up. All temperatures are round numbers.
:::

Take the gas that leaves the furnace of a reformer at about 850 °C. It can make steam for a turbine. The steam that leaves the turbine can boil juice in a sugar works, the water from there can warm houses, and the last warm rest can go to a fish farm. One heat has done four jobs. Now start at the bottom, with cooling water of 40 °C. It can warm fish, and there the list ends.

So the *height* on the ladder is worth something, and not only the amount. Volume P3 found how much. Of heat at the temperature $T_\mathrm{h}$ at most the share
$$ \eta_\mathrm{max} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} $$ {#eq:twn-share}
can become work, when a river of temperature $T_\mathrm{c}$ takes the rest, by @eq:one-carnot. Temperatures are in kelvin. Beside a river of 25 °C this gives:

| Heat at | Share that can become work, at most | An example |
| --- | --- | --- |
| 850 °C | 73 percent | gas from a furnace |
| 400 °C | 56 percent | gas behind the catalyst of sulfur dioxide |
| 200 °C | 37 percent | steam for a neighbour |
| 90 °C | 18 percent | water for radiators |
| 40 °C | 5 percent | cooling water |

A megajoule at 400 °C and a megajoule at 40 °C are the same megajoule. The first can lift eleven times as much as the second. So a clever cluster never uses hot heat for a warm job as long as somebody needs it hot. It hands the heat down, step by step, and each member takes one rung.

::: figure fig:twn-check-heat {fig=t4-13-check-can-it-heat width=1}
Four pairs for the questions at the end of the section. The stream on the left is the giver.
:::

## Two plants of the same size {#sec:twn-share}

How much heat is there to share? Let us put two plants from this book side by side.

::: example ex:twn-heat-to-share (An acid plant beside an ammonia plant)
*The question.* A sulfuric acid plant and an ammonia plant each make 2000 tonnes a day. How many megawatts does the first give, and how many does the second need?

*The acid plant.* One tonne of acid sets 5.4 GJ free on its way from sulfur (@sec:cnt-heat-as-product). For 2000 tonnes in 86,400 seconds this is
$$ \frac{2000 \times \qty{5.38e9}{}\ \mathrm{J}}{\qty{86400}{}\ \mathrm{s}} = 125\ \mathrm{MW} . $$

*The ammonia plant.* A good plant takes 28 GJ for each tonne [@appl1997]. That is 648 MW, five times as much, and it comes in as natural gas.

*What it gives back.* The step from hydrogen and nitrogen to ammonia gives 46.11 kJ for each mole, or 2.71 GJ for a tonne. That is 63 MW.

*What it means.* Even if the acid plant sent all its heat across the street, it would cover a fifth of what the ammonia plant takes. And it cannot: 80 of its 125 MW are hot enough for steam, but the reformer needs heat above 800 °C, and no steam is that hot.

*Look back.* The sum of the two plants looks good on paper, 125 against 648. The ladder says no. A balance of energy is needed for each sharing of heat, and it is never enough.
:::

::: figure fig:twn-megawatts {fig=t4-13-heat-in-megawatts width=1}
The acid plant, the ammonia plant and their neighbours, in megawatts. The width of each band goes with the power. The takers at the right are invented.
:::

So what do the 80 MW of the acid plant do in a town? As steam they are 128 tonnes in each hour. @fig:twn-megawatts gives them to a paper mill, which must boil water off its paper, and to a turbine. The rest, 45 MW, is warm water. That is much heat on a low rung. It can warm houses in winter, and in summer it goes to the river.

## A net has to be fed {#sec:twn-net}

A link between two plants is a string. If one end lets go, the other end falls. A large cluster ties the strings into a net: some steam pipes at two or three pressures run past all plants. Who has heat feeds steam in, and who needs it takes steam out.

This changes the kind of trust that is needed. A paper mill need not know which plant makes its steam. But the net itself must be fed at each moment. Steam cannot wait in a pipe for tomorrow. So each net has a boiler that can jump in, and somebody pays for this boiler all year, also when it is cold. The same holds for a district with heat from a works: behind it stands a boiler for the day on which the works has a holiday.

Now you can see why "waste heat is free" is a wrong sum. The heat is free, but the pipe, the pump, the exchanger and the boiler behind it are not. And if it is too low on the ladder, somebody must lift it.

> **Lifting heat.** A heat pump carries heat up the ladder, and it pays with work. By @eq:twn-share, to lift heat from 24 °C to 75 °C takes at least $1 - 297/348 = 15$ percent of the delivered heat as electricity. Real machines take more. In Kalundborg this was done with waste water of 24 °C [@wikipediakalundborg2026].

## Two customers in a row {#sec:twn-two-customers}

There is one more trick, and you can test it with a cup. A hot stream has two customers, and both want it warm, not hot. Should it visit them one after the other, or meet both at once?

::: example ex:twn-two-cups (A warm cup and two bowls of cold water)
*The question.* 200 mL of water at 50 °C stands in a thin cup in cold water of 20 °C until both have the same temperature. The cold water is 400 mL in all. Which way gives more heat to it: all 400 mL at once, or two bowls of 200 mL, one after the other?

*Both at once.* Water needs 4.19 J for each gram and degree. The end is the mean, weighted with the masses:
$$ \frac{200 \times 50 + 400 \times 20}{600} = 30\ ^\circ\mathrm{C} . $$
The cup has cooled by 20 degrees. It gave $200 \times 4.19 \times 20 = 16.8$ kJ.

*One after the other.* In the first bowl both end at 35 °C, and the cup gives 12.6 kJ. In the second bowl it starts at 35 °C and ends at 27.5 °C. It gives another 6.3 kJ. Together these are 18.9 kJ.

*What it means.* The same warm cup and the same cold water, and the row gives an eighth more heat. In the row the cup always has somebody before it who is still cold.

*Look back.* A long row of small bowls would do better still. And if the cold water walks toward the warm water, you have the counter current of @sec:enf-exchanger.
:::

The numbers hold for a cup that loses nothing to the air. The home lab @lab:twn-two-customers shows how far this is true.

::: check chk:whose-steam
1. Look at @fig:twn-check-heat. In which of the four pairs can the stream on the left do the job on the right by itself?
2. A works sells steam of 200 °C to a laundry, which needs water of 60 °C. Which rungs are wasted? Who could stand between the two?
3. A firm says: "Our cooling water carries 100 MW into the river, so we could heat a city with it." What must you know before you agree?
4. In @ex:twn-two-cups the cup visits a third bowl with 200 mL at 20 °C. Where does it end?
:::

Heat that is shared is fuel that is not burned. So each link saves some carbon dioxide. But some carbon dioxide does not come from a fuel at all, and no neighbour can help with it.
