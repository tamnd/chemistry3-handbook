---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper. Where the numbers are invented, the problem says so.

Guess the power of ten of each answer before you compute it. For the whole air nobody has a feeling, and a guess on paper shows you where yours is wrong.

## First steps

::: exercise exr:atm-your-room {level=1 kind=computation}
A room is 5 m long, 4 m wide and 2.5 m high. One cubic metre of its air has a mass of 1.2 kg.

1. How many kilograms of air are in the room? Is this more like a cat, a suitcase or a grown person?
2. How many moles are it, with 0.029 kg in a mole?
3. The air has 1.94 methane molecules in a million. How many milligrams of methane are in the room?
4. With $1.1\times 10^6$ OH in 1 cm³, how many grams of OH would be in it? (Indoors there is less light, so this is an upper guess.)
:::

::: exercise exr:atm-high-mountain {level=1 kind=computation}
The highest mountain of the earth is 8849 m high. Use $H = 7.5$ km and 1013 hPa at the sea, and look at @fig:atm-pressure-height.

1. Compute the pressure on the top. Then find it in the figure. Do the two agree?
2. How many of the molecules of a breath at the sea are in a breath up there, if both have the same volume and temperature?
3. Which share of the whole air is *below* a person on the top?
4. The standard atmosphere has 314 hPa at this height. By how many percent is our rule wrong?
:::

::: exercise exr:atm-fill-the-ledger {level=1 kind=context}
Here are seven sentences about OH. Say for each if it is *measured*, *calculated* or *still argued about*.

1. At 25 °C the rate constant of OH with methane is $6.4\times 10^{-15}$ cm³ per molecule and second.
2. In the year 2000 there were on average $11\times 10^5$ of them in 1 cm³ of the lower air.
3. The carbon monoxide with ¹⁴C at a station in New Zealand has become less since 1997.
4. OH in the whole air has risen since 2005.
5. If OH were its only end, ammonia would last for 72 days.
6. All the OH of the lower air has less than 200 tonnes.
7. The methane in the air has grown since 2007.

Then take sentence 6. Which numbers had to be multiplied, and which of them is the least sure?
:::

## Two ideas at once

::: exercise exr:atm-one-density {level=2 kind=derivation}
Imagine an air that has the same density $\rho$ from the ground to its top, like water in a glass. At the ground it has the pressure $p$ and the temperature $T$ of the real one.

1. How high is it? Write the height with $p$, $\rho$ and $g$.
2. Put in $\rho = pM/(RT)$. Which quantity of this chapter do you get?
3. Compute it for 288 K. Which mountain would look out of this air?
4. Name one thing that is wrong with such an air. What holds up its top slice, and what would the gas do at the edge?
:::

::: exercise exr:atm-crisps {level=2 kind=context}
A bag of crisps was closed at the sea, at 1013 hPa. It has 300 mL of gas in it. In an aeroplane the air of the cabin is thinner than at the ground. Take 800 hPa, which is a round number of ours.

1. The bag swells. How large would its gas be if the foil gave way freely?
2. At which height outside do you find 800 hPa? Use $H = 7.5$ km.
3. The foil is stretched, and the gas inside cannot take more than 330 mL. What is the pressure inside now?
4. How large is then the force that pushes from inside on a side of 100 cm²? Which mass has this weight?
5. The bag is opened up there, closed again tightly, and brought down. What does it look like, and why?
:::

::: exercise exr:atm-all-the-moles {level=2 kind=computation}
The mass of the air is $5.1\times 10^{18}$ kg, and a mole of it has 0.029 kg.

1. How many moles of air are there?
2. "1 ppm" means one molecule in a million. How many moles of $\ce{CO2}$ are 1 ppm of all the air? How many gigatonnes of *carbon* is this? (1 Gt is $10^{15}$ g.)
3. In Chapter 1 you used 2.13 GtC for 1 ppm. Does it fit?
4. Do the same for methane at 1.94 ppm, in million tonnes of methane. The accounts of Chapter 1 use 2.75 million tonnes for 1 ppb and not your number. In which layer of the air must there be less methane than you assumed?
:::

::: exercise exr:atm-below-a-town {level=2 kind=data}
Mauna Loa Observatory stands at 3397 m. The balloon of @fig:atm-problem-balloon started at Hilo on the same island. It gave these values.

| Height, m | Pressure, hPa |
| ---: | ---: |
| 12 | 1014.76 |
| 2745 | 737.10 |
| 3767 | 652.21 |

1. Read the pressure at the observatory from the figure. Then compute it from the last two rows. A straight line between $\ln p$ and the height is right here. Why not one between $p$ and the height?
2. Which share of the air is below the observatory?
3. Compute the scale height from the last two rows, and from it a temperature. The balloon had 11.4 °C at the lower height and 8.7 °C at the upper one. Does it fit?
4. The file has one more row, 678.70 hPa at 3437 m. Does your line go through it?
:::

::: figure fig:atm-problem-balloon {fig=e2-03-problem-balloon width=1}
For @exr:atm-below-a-town. The pressure that the balloon of Hilo measured on its way up, on a scale by powers of ten [@igra2026]. The broken line stands at the height of the observatory.
:::

::: exercise exr:atm-own-height {level=2 kind=context views=true}
The formula $H = RT/(Mg)$ has the molar mass in it. So argon ($M = 40$ g/mol) should have a smaller scale height than nitrogen (28), and the argon should lie at the bottom.

1. Compute $H$ for both at 255 K, as if each were the only gas.
2. If each gas had its own height, how much less argon would there be, beside nitrogen, at 10 km than at the ground?
3. The measured share of argon is the same at the ground and at 10 km. Which of the two pictures in @fig:atm-problem-two-gases is right?
4. Draw five molecules of argon and what happens to them in an hour, once in still air and once in air that turns over. Use arrows.
5. Very high up, above about 100 km, nothing stirs the air any more. Which gas do you expect to find furthest out?
:::

::: figure fig:atm-problem-two-gases {fig=e2-03-problem-two-gases width=1}
For @exr:atm-own-height. Two pictures of the same column with a light gas (open circles) and a heavy one (filled). Left each gas has a height of its own. Right both have the same. Invented, and not to scale.
:::

::: exercise exr:atm-forest-sentence {level=2 kind=context}
A poster says: "This forest makes the oxygen that we breathe this year."

1. Green plants make about $1.1\times 10^{16}$ mol of oxygen in a year (@ex:atm-oxygen-stay). The air has $3.7\times 10^{19}$ mol. Which share is new each year?
2. What happens to nearly all of the oxygen that a forest makes, and who takes it?
3. How old is, on average, the oxygen in your next breath?
4. Write a better sentence for the poster. It must be true, and it must still be in favour of the forest.
:::

## Three ideas, and one evening

::: exercise exr:atm-height-from-readings {level=3 kind=data}
A cable car goes up from a valley. Somebody reads the pressure at five stations. The numbers are invented.

| Height, m | Pressure, hPa |
| ---: | ---: |
| 600 | 931 |
| 1100 | 874 |
| 1700 | 812 |
| 2300 | 750 |
| 2900 | 697 |

1. Plot $\ln p$ against the height, and draw the best straight line. What does its slope mean?
2. Find $H$, and from it the mean temperature of this air.
3. Where does your line meet the height zero? What is this number good for?
4. Compute $H$ from the first and the last row only. Then suppose that the last reading is 2 hPa too high. By how much does $H$ change?
5. @fig:atm-lab-stairs also gives a scale height, from 22 m. Why is the cable car better, although its sensor is the same?
:::

::: exercise exr:atm-slices-to-the-law {level=3 kind=derivation}
In @sec:atm-slices each slice carries the ones above it.

1. Cut the height $H$ into $n$ equal slices. In each slice the pressure falls by the share $1/n$. Show that at the height $H$ the pressure is $p_0(1 - 1/n)^n$.
2. Compute $(1 - 1/n)^n$ for $n = 1, 2, 4, 8, 100$. To which number does it go?
3. Now let the air get colder with height, $T = T_0 - \Gamma z$, with $\Gamma = 6.5$ K for each kilometre. Show from @eq:atm-slice that
$$ p = p_0\left(1 - \frac{\Gamma z}{T_0}\right)^{Mg/(R\Gamma)}. $$
4. Compute the exponent, and then the pressure at 11 km with $T_0 = 288$ K. Compare it with the 226 hPa of the standard atmosphere, and with the simple law with $H = 8.4$ km.
5. Which of the two is higher, and why must it be so?
:::

::: exercise exr:atm-old-breath {level=3 kind=estimation}
Somebody drew one breath two thousand years ago. How many of its molecules are in your next one?

1. Half a litre of air at 37 °C and 1013 hPa: how many molecules is it?
2. How many molecules has the whole air?
3. Suppose that the old breath is spread evenly through all of the air. How many of its molecules do you draw in?
4. Is the supposition good? Say it for argon, for nitrogen and for oxygen. Use the times of this chapter.
5. The old person lived for sixty years and took 15 breaths a minute. How many molecules of argon that were once in these lungs do you draw in with each breath? Which part of your sum is now wrong?
:::

::: exercise exr:atm-burn-it-all {level=3 kind=computation}
Suppose that all the methane of the air reacted with oxygen today, on paper.

1. How many moles of methane are in the air (1.94 ppm of $1.77\times 10^{20}$ mol)? How many moles of oxygen would they take?
2. Which share of the oxygen would be gone? Compare it with one breath of the year in @lab:atm-oxygen-breath.
3. The coal, oil and gas that people could still bring up hold 905 GtC [@friedlingstein2026]. Take 1.4 molecules of oxygen for each atom of carbon. Which share of the oxygen would burning all of it take?
4. "If we burn everything, we will suffocate." Is this the reason to be careful? What is the $\ce{CO2}$ in ppm that the same fire would make, if all of it stayed in the air?
:::

::: exercise exr:atm-two-lifetimes {level=3 kind=derivation}
You want the lifetime of a gas X against OH. You know its rate constant, but you do not trust anybody's number for OH.

1. Show from @eq:atm-lifetime that
$$ \tau_\mathrm{X} = \tau_{\ce{CH4}}\,\frac{k_{\ce{CH4}}}{k_\mathrm{X}}. $$
What has dropped out?
2. Take 9.7 years for methane, and the rate constants at 25 °C: $6.4\times 10^{-15}$ for methane and $1.6\times 10^{-13}$ for ammonia. How many days do you find?
3. In @ex:atm-ammonia it was 72 days. The two differ by a factor of two. Where does it come from? Look at the open ring in @fig:atm-lifetimes.
4. For which kind of gas is the way over methane the better one: for one whose rate constant depends on the temperature like that of methane, or for one whose rate constant hardly depends on it?
5. Rain takes a gas with a residence time of ten days. OH would need 72 days. How long does the gas last with both?
:::

::: exercise exr:atm-strange-planet {level=3 kind=context views=true}
A telescope looks at a planet of another star. In the light that came through its air there are signs of oxygen and of methane together. The planet is invented.

1. What do the two gases do to each other in the light of a star, and what follows from finding both?
2. Draw the air of this planet as two tubs. Write a name at each tap and each drain that you are sure of, and a question mark at the others.
3. Mars has oxygen and carbon monoxide together, and nobody lives there that we know of. What makes them, and what does this warn you of?
4. Which other measurement would you ask for? Name two, and say what each one would rule out.
5. Write the first three sentences for a newspaper. Say what is measured, what is calculated and what nobody knows.
:::
