---
title: Problems
---

All work here is on paper. Take 96,485 C/mol for the charge of one mole of electrons. Where a price stands, it is invented.

## First steps {#sec:brn-first-steps}

::: exercise exr:brn-five-tonnes {level=1 kind=computation}
**Five tonnes.** A customer orders 5 t of chlorine. How much caustic soda and how much hydrogen come with it, and how much salt and water are used up? Test your numbers with the sum of the masses.
:::

::: exercise exr:brn-read-2-8 {level=1 kind=computation}
**Read a cell.** In @fig:brn-slide find the current for each square metre at which a cell without a gap takes 2.8 V. How many kilowatt-hours does it need for a tonne of chlorine, and how many for a tonne of caustic soda, if the whole current is used? How much of this would the least voltage of 2.19 V need, in percent?
:::

::: exercise exr:brn-plus-wall {level=1 kind=context}
**A wall with the other sign.** Somebody makes a sheet of plastic with fixed *plus* charges in place of the minus ones of @fig:brn-charges. Which ions can pass now? Would you put this sheet into a cell for chlorine and soda? Say what would go wrong, and on which side.
:::

::: exercise exr:brn-leblanc-atoms {level=1 kind=computation}
**The atoms of Leblanc.** Add @eq:brn-leblanc-1 and @eq:brn-leblanc-2. Compute the mass of all products of the sum and the atom economy for soda ash. Then somebody finds a buyer for the hydrogen chloride. How large is the atom economy, if both count as wanted?
:::

## Two ideas at once {#sec:brn-two-ideas}

::: exercise exr:brn-hundred-tonnes {level=2 kind=computation}
**A works for 100 tonnes.** A works makes 100 t of chlorine a day. Its cells take 3.10 V, 97.5 percent of the current is used, and each cell bears 19,000 A. How many cells does it need? They stand in rows, and the same current goes through all cells of a row. If all of them stood in one row, which voltage would it need? How many megawatts is that? Check the power in a second way, with kilowatt-hours for a tonne.
:::

::: exercise exr:brn-hydrogen {level=2 kind=estimation}
**Burn it or sell it?** The works uses the cells of the last problem. With each tonne of chlorine come 28.4 kg of hydrogen. Burnt, one kilogram gives about 120 MJ of heat. Which share of the electricity comes back as heat? Heat from natural gas costs 40 euros for a megawatt-hour. A buyer pays 3 euros for a kilogram of clean hydrogen, but cleaning it and bringing it to him cost 1.50 euros. Which way brings more? At which price of heat does the answer turn round? Name one thing that can matter more than this sum.
:::

::: exercise exr:brn-old-cell {level=2 kind=data}
**A cell gets old.** @fig:brn-old-cell shows seven readings of one cell, taken once a year at the same current. Compute the kilowatt-hours for a tonne of caustic soda for the first and the last one. By how many percent have they grown? Which part of it comes from the volts, and which from the share of the current? How much less does the cell make in a day than when it was new?
:::

::: figure fig:brn-old-cell {fig=t4-07-problem-old-cell width=1}
A cell over six years. Above: its voltage. Below: the share of the current that makes the product. Invented.
:::

::: exercise exr:brn-potassium {level=2 kind=data views=true}
**The ring with potassium.** Somebody wants to make potash, $\ce{K2CO3}$, with the ring: potassium chloride in place of salt. At 20 °C 34.2 g of $\ce{KCl}$ and 33.7 g of $\ce{KHCO3}$ dissolve in 100 g of water [@wikipediasolubilitytable2026]. Take the two ammonium salts from the table in @sec:brn-falls-out. Compute the four limits as there, and draw them as four bars with a line at 16, for 4 mol of each ion in a kilogram of water. Which salt is the furthest over its limit? What would fall out, and what would it mean for the ammonia? The molar masses are 74.55 g/mol for $\ce{KCl}$ and 100.12 g/mol for $\ce{KHCO3}$.
:::

::: exercise exr:brn-two-markets {level=2 kind=computation}
**A full tank.** @fig:brn-two-markets shows a works for one week. All chlorine is sold, and the soda is not. After how many days is the tank full? Then the works has two ways: (a) make only as much as the soda is asked for, (b) go on and sell the rest of the soda to a far country for 150 euros a tonne. One tonne of chlorine sells for 250 euros. For each tonne of chlorine more with its soda, the works must pay 300 euros for current and salt. Does (b) pay? What is the lowest price at which it still does?
:::

::: figure fig:brn-two-markets {fig=t4-07-problem-two-markets width=1}
One cell hall and two markets. All numbers are invented, in tonnes for one day.
:::

::: exercise exr:brn-ban-chlorine {level=2 kind=context}
**Check a sentence.** "Chlorine is dangerous. We should ban it and keep only the caustic soda, for paper and soap." What is right in this sentence? What is wrong with it, and with which equation do you show it? Then help the speaker: write a rule that cares about the same danger and could work.
:::

## Longer ones {#sec:brn-longer}

::: exercise exr:brn-one-area {level=3 kind=derivation views=true}
**One area for three products.** Start from Faraday's law and derive the electricity for a tonne of hydrogen, of chlorine and of caustic soda. Show that the mass times this number is the same for all three, if they come from the same cell. Then draw it: the charge to the right, the volts upwards. Which area is the electricity? Mark in it the least that nature asks for, the heat, and the part of the charge that is lost.
:::

::: exercise exr:brn-least-voltage {level=3 kind=derivation}
**The least voltage, and a lower one.** Derive the 2.19 V from the Gibbs energy of @eq:brn-gibbs. Then change the cathode. In some new cells it is fed with oxygen, and no hydrogen forms:
$$ \ce{O2 + 2H2O + 4e- -> 4OH-}. $$
Find the least voltage for this cell from two numbers: 422 kJ for @eq:brn-gibbs and $\Delta G^\circ = \qty{-237}{kJ}$ for one mole of water from hydrogen and oxygen. How many kilowatt-hours does it save for a tonne of chlorine at most? What does the works give up for it?
:::

::: exercise exr:brn-wall-or-hours {level=3 kind=data}
**A better wall or cheaper hours?** A works has the cell of @fig:brn-slide without a gap and runs it at 5 kA/m² day and night. It has money for one of two things. *Wall:* new membranes that lower the voltage by 0.10 V at each current. *Hours:* bigger cables and tanks, so that it can follow the grid as in @fig:brn-grid. Compute the electricity bill for a tonne of caustic soda for both, and for both together. Then let the prices of the three parts of the day be $77 - s$, 77 and $77 + s$ euros. For which $s$ are the two equally good? Take 670 kWh for each volt and a perfect use of the current.
:::

::: exercise exr:brn-two-countries {level=3 kind=context}
**Two countries.** Country A has a bed of trona, a desert, and little electricity. Country B has salt, limestone, a coast and much cheap electricity from rivers, and it has a large paper industry and builds few houses. Both need soda ash for glass, and caustic soda. Plan for each country where its two kinds of soda come from. What is left over in each, and who could take it? Write down for each plan one thing that people beside the plant would ask about.
:::

::: exercise exr:brn-lost-mercury {level=3 kind=computation}
**Where is the mercury?** A works had mercury cells. Here is its book for one year, invented. In the cells at the beginning: 100.0 t. Bought: 6.0 t. In the cells at the end: 101.0 t. Measured on the way out: 0.4 t in the products, 0.6 t in the air, 0.9 t in the water, 1.5 t in solid waste that went to a safe store. How much is missing? The mercury in the cells is known only within 1 t, at the beginning and at the end. Can you say that something is missing? The works made 150,000 t of chlorine. Compare the grams for a tonne with those of @sec:brn-mercury. What must the works do, and what should it tell its neighbours?
:::

::: exercise exr:brn-plant-as-battery {level=3 kind=estimation}
**A plant as a battery.** A works makes 200,000 t of chlorine in a year, at 2400 kWh for each tonne. Which power does it take in the mean? On a still evening it goes down to 60 percent for two hours. How much electricity stays in the grid? How many batteries of electric cars, with 60 kWh each, would do the same? How much chlorine is not made in this time, and how can the works catch up? In which way is the plant *not* a battery?
:::
