---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. The stones here are numbers and drawings. No problem asks you to collect, break, heat or test one.

Useful numbers: the decay constants are $1.395 \times 10^{-11}$ for rubidium-87, $1.551 \times 10^{-10}$ for uranium-238 and $9.846 \times 10^{-10}$ for uranium-235, all in one year. Carbon-14 has a half-life of 5700 years. One year has $3.156 \times 10^{7}$ s. The scatter of the meteorites gives the slope a doubt of 0.0042.

## First steps

::: exercise exr:wcl-from-the-slope {level=1 kind=computation}
Three isochrons have the slopes 0.0042, 0.0283 and 0.0574.

1. Read the three ages from @fig:wcl-slope-to-age.
2. Compute them from @eq:wcl-age.
3. Somebody takes the short cut $t = s/\lambda$. How far off is this for the first slope, and how far for the last?
:::

::: exercise exr:wcl-carbon-left {level=1 kind=computation}
One gram of carbon from a living tree holds about $6 \times 10^{10}$ atoms of carbon-14.

1. How many half-lives are 50,000 years?
2. Which part of the carbon-14 is left then?
3. How many atoms are left in the gram?
:::

::: exercise exr:wcl-which-event {level=1 kind=context}
A block of gneiss has three labels: "zircon, cores: 2500 Ma", "zircon, rims: 1850 Ma" and "biotite, argon: 1700 Ma". The block is invented.

1. Write for each age which event it belongs to.
2. The block lies as a pebble in a layer of old gravel. What do the three ages say about the age of the gravel?
3. A visitor asks: "And how old is the stone now?" Answer in two sentences.
:::

::: exercise exr:wcl-ratio-to-come {level=1 kind=computation}
A mineral started with $y_0 = 0.7050$. One thousand million years later it has $x = 2.00$.

1. What is its $y$ then?
2. What was its $x$ at the start?
3. Another mineral of the same stone has $x = 0.02$. What is its $y$? What is it good for?
:::

## A step further

::: exercise exr:wcl-two-chondrules {level=2 kind=data}
Take the chondrules of the meteorite Peace River from @fig:wcl-fourteen: I (0.787, 0.7478), III (0.478, 0.7267) and IV (0.656, 0.7471).

1. @ex:wcl-two-points used I and III. Compute the age from III and IV, and then from I and IV.
2. Which starts belong to these two lines? Compare with the start of the fourteen.
3. Why do the three pairs of one stone disagree so much?
4. A colleague has only III and IV and publishes the age. What would you say to her?
:::

::: exercise exr:wcl-cost-of-a-guess {level=2 kind=derivation views=true}
@fig:wcl-one-number shows one stone with two guesses for its start.

1. Derive @eq:wcl-cost from the equation for the age. Ask how $t$ changes when $y_0$ changes by a little.
2. Put in the numbers of @ex:wcl-one-point, with 0.0053 for the step in the guess. Compare with the two ages there.
3. A higher guess makes the stone younger. Explain this first with the line in the figure, and then with atoms.
4. How large must $x$ be, so that this step costs only 10 million years in a stone of 4.6 Ga?
:::

::: exercise exr:wcl-five-minerals {level=2 kind=computation views=true}
*Ask the stone.* A gneiss gave five minerals, drawn in @fig:wcl-five-minerals. The numbers are invented.

| Mineral | $x$ | $y$ |
|:--|--:|--:|
| apatite | 0.02 | 0.7029 |
| plagioclase | 0.15 | 0.7076 |
| feldspar with potassium | 1.60 | 0.7638 |
| muscovite | 4.00 | 0.8552 |
| biotite | 8.00 | 0.9073 |

1. Lay a line through all five, with a ruler or with sums. Which age does it give, and how well do the points lie on it?
2. Leave one mineral out, so that the rest lie well on a line. Which one? Which age and which start do you get now?
3. Where would the lonely mineral lie if it had stayed closed? Did it lose strontium-87 or gain it?
4. Compute an age from this mineral and plagioclase only. What can it be the age of?
5. Tell the story of the stone in three sentences.
:::

::: figure fig:wcl-five-minerals {fig=e4-07-problem-five-minerals width=1}
For @exr:wcl-five-minerals. The points are invented.
:::

::: exercise exr:wcl-ten-percent {level=2 kind=derivation}
Keep the doubt of the slope at 0.0042, as for the fourteen samples.

1. Show from @eq:wcl-doubt that the doubt of the age, as a part of the age, is $\dfrac{u(t)}{t} = \dfrac{u(s)}{(1+s)\ln(1+s)}$.
2. At which slope is this ten percent? Which age is it?
3. What would the same scatter do to a granite of 300 Ma?
4. Name two ways to a smaller doubt that need no better instrument.
:::

::: exercise exr:wcl-clicks-in-a-stone {level=2 kind=estimation}
In average crust 90 grams of a tonne are rubidium [@parker1967]. Of these atoms 27.8 percent are rubidium-87. Its molar mass is near 85.5 g/mol for the natural mixture.

1. How many atoms of rubidium-87 are in one kilogram of crust?
2. How many of them decay in one second?
3. How many new atoms of strontium-87 does the kilogram get in a year?
4. That sounds like much. Which part of the rubidium-87 is it?
:::

::: exercise exr:wcl-any-age {level=2 kind=context}
*Check a sentence.* "Scientists assume how much daughter was there at the start. So any age can come out." We invented the sentence, but one can hear such things.

1. For which kind of date would the first half be fair?
2. What does an isochron do in place of an assumption?
3. Three assumptions stay. Which are they, and how does one notice when one of them fails?
4. Write a better sentence that is not longer than two lines.
:::

## With a hint

::: exercise exr:wcl-a-fifth-is-gone {level=3 kind=derivation views=true}
A grain of zircon is 2.00 Ga old. A short time ago it lost a fifth of its lead. @fig:wcl-lead-that-left shows two other losses.

1. Which two ratios does it have today, and which two ages do they give?
2. Let the part that is left be $f$. Write both ratios with $f$, and show that $f$ falls out when you divide one by the other.
3. The quotient of the two ratios is 16.95. Find the age that belongs to it, by trying 1.9, 2.0 and 2.1 Ga.
4. Then the true age comes out even though lead is gone. Under which condition is that right?
:::

::: exercise exr:wcl-mixing {level=3 kind=data views=true}
Two melts met and mixed in six shares. None of the six stones has aged since. @fig:wcl-two-melts-mix shows them in two ways. The numbers are invented.

| Share of melt A in percent | Strontium in g/t | $x$ | $y$ |
|--:|--:|--:|--:|
| 100 | 600 | 0.200 | 0.7040 |
| 80 | 500 | 0.352 | 0.7054 |
| 60 | 400 | 0.580 | 0.7076 |
| 40 | 300 | 0.960 | 0.7112 |
| 20 | 200 | 1.720 | 0.7184 |
| 0 | 100 | 4.000 | 0.7400 |

1. Compute the slope of the line in the left picture, and the "age" that belongs to it.
2. Compute $x$ and $y$ for equal shares of both melts. Does the point lie on the line?
3. Show that every mixture must lie on the straight line between the two melts.
4. In the right picture $y$ stands against one divided by the amount of strontium. Why is this a straight line for a mixture? Must it be one for minerals of one granite?
5. You have six stones, a good line, and no other knowledge. What would you do before you publish the age?
:::

::: figure fig:wcl-two-melts-mix {fig=e4-07-problem-two-melts-mix width=1}
For @exr:wcl-mixing. Left: the six stones as in an isochron. Right: the same six against one divided by the strontium. Computed from two invented melts.
:::

::: exercise exr:wcl-new-half-life {level=3 kind=derivation}
A laboratory measures the half-life of rubidium-87 again, and it is one percent longer than in our table.

1. How do the ages change that were computed from slopes? Show that all of them change by the same part.
2. What becomes of the 4.57 Ga? Is the change larger or smaller than the doubt from the scatter?
3. What does *not* change?
4. You have a stone that can be dated with rubidium and with uranium. How could you test a half-life with many such stones?
5. For argon clocks one correction was 0.65 percent. It moved the end of the dinosaurs from about 65.5 to about 66.0 million years ago [@wikipediaargonargon2026]. Check the size of the step.
:::

::: exercise exr:wcl-grains-without-a-rock {level=3 kind=context}
The oldest rock that has been dated is 4031 Ma old, and the oldest grain 4404 Ma [@wikipediaoldestrocks2026; @wikipediajackhills2026]. For the time before 4031 Ma we have grains and no rocks.

1. Which of these four sentences does one such grain support by itself? (a) There was a melt with zirconium in it. (b) There was a continent. (c) There was solid rock at that place. (d) The Earth was older than 4404 million years.
2. Name two reasons why a grain can outlive its rock.
3. What more could one read from a grain than its age? Name two things, and say what each of them would tell.
4. Somebody writes: "There were no rocks before 4031 Ma." Repair the sentence.
:::

::: exercise exr:wcl-youngest-grain {level=3 kind=estimation}
Sixty grains of zircon from a sandstone were dated. The ages are invented: 31 near 2650 Ma, 22 near 1200 Ma, four near 540 Ma, two near 430 Ma, and one of 210 Ma with two clocks that disagree.

1. Which sentence about the age of the sandstone is safe?
2. A sheet of lava cuts through the sandstone. Its zircons say 180 Ma. What do you know now?
3. A family of grains makes up 5 percent of the sand. How many grains must be dated, so that at least one of this family is among them with a chance of 95 percent?
4. What does "we found none younger than 430 Ma in twenty grains" say, and what does it not say?
:::
