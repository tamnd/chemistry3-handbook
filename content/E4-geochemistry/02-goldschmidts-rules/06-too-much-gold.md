---
title: Too Much Gold
---

Gold is so rare that wars were fought for it. And here comes a chapter which says that there is *too much* of it in the rocks. Both are true. It depends on what you expected.

## A shell around the world {#sec:gds-a-golden-shell}

First let us see how much gold the Earth has at all.

::: example ex:gds-golden-shell (All the gold of the Earth)
*Suppose that the whole Earth has as much gold as a CI chondrite, 0.150 ppm [@lodders2025]. How thick would the layer be if you spread it over the surface?*

The mass of the Earth is $5.97 \times 10^{24}$ kg [@nasaearth2024], and so the gold is

$$ \qty{0.150e-6}{} \times \qty{5.97e24}{kg} = \qty{9.0e17}{kg} . $$

Gold has 19,280 kg/m³ [@robie1995], and this makes $4.6 \times 10^{13}$ m³. The surface of the Earth is $5.1 \times 10^{14}$ m². Divide the two:

$$ \frac{\qty{4.6e13}{m^3}}{\qty{5.1e14}{m^2}} = \qty{0.09}{m} . $$

The layer is 9 cm thick, over land and sea.

*Test it.* The Earth has lost its gases, and so the rest must have a larger share. With aluminium as the friend the gold rises by a factor of 1.88, and the layer would be 17 cm. Between a hand's width and two: the size is right, and the second digit is not known.
:::

::: figure fig:gds-shell {fig=e4-02-a-golden-shell width=1}
A street under a golden layer of 9 cm, with a shoe beside it. The thin line at the bottom, which you can hardly see, is the part of this gold that is in the rocks of the Earth. It would be 0.7 mm thick.
:::

Nearly all of it lies in the core, 2900 km under your shoes. Nobody will ever get it. The rocks of mantle and crust have about 1.7 ± 0.5 gram in a million kilograms, 1.7 ppb [@blanchard2026]. All together that is $7 \times 10^{15}$ kg, less than one percent of the gold.

## The surplus {#sec:gds-surplus}

Is less than one percent little or much? We have to know what the metal should have left.

The experiments say how gold divides itself between metal and stone. At low pressure and not too hot, there is more than ten thousand times as much gold in the metal as in the stone, by shares [@blanchard2026]. This number is a partition coefficient, as in @def:mvl-partition-coefficient. We take $D = 10^4$, and a core of 32.5 percent of the mass.

::: example ex:gds-too-much (What the metal should have left)
*How much gold should be in the rocks?*

Let $c$ be the share in the rocks. The core has $10^4 c$. With 0.325 of the mass in the core and 0.675 in the rocks the balance of @eq:wtc-balance is, in ppm,

$$ \qty{0.150}{} = \qty{0.325}{} \times 10^4\,c + \qty{0.675}{}\,c = \qty{3251}{}\,c . $$

So $c = 4.6 \times 10^{-5}$ ppm, or 0.046 ppb.

*What does it mean?* We find 1.7 ppb and expect 0.046. That is 37 times too much.

*Test it.* With $D = 10^3$ we expect 0.46 ppb and find still nearly four times too much. With $D = 10^5$ it is 370 times. The answer hangs on $D$, and so everybody wants to measure this number better.
:::

And gold does not stand by itself. Platinum, palladium, iridium, osmium and others of the violet island are richer in the mantle than the simple sum allows, all of them. Their ratios to each other are roughly those of the chondrites [@suer2021]. *This* is strange. If each metal has its own $D$, then the metal should have left a different share of each. It looks as if somebody had taken a spoon of chondrite and stirred it in afterwards.

## Two stories for one surplus {#sec:gds-two-stories}

*The late stones.* The core was finished, and the door was shut. Then more stones fell on the Earth, for a long time. Their gold and platinum stayed above, in the ratios of the chondrites. How much would it take? For our 1.7 ppb you need stones with three quarters of one percent of the mass of the Earth. In the literature you find 0.3 to 1 percent [@suer2021]. On the web you can move the share yourself in @fig:gds-surplus.

::: figure fig:gds-surplus {fig=e4-02-too-much-gold width=1 interactive=too-much-gold}
Gold in the rock of the Earth: what a cold choice would have left, what late stones would bring, and what is found. On the web you choose how much came late.
:::

The story is good, because it explains the amount and the ratios with *one* number. For a long time most researchers have preferred it [@blanchard2026].

*The hot door.* But remember the nickel. There, too, we found eighty times more than expected. The reason was not a late rain. It was our wrong temperature (@sec:gds-nickel-changes-sides). Could it be the same with gold? To know it, you must measure $D$ at the pressures and temperatures of a deep, melted Earth. People squeeze a grain of metal and stone between two diamonds, heat it with a laser for a moment, and count the atoms afterwards.

Two groups have done this, and they have read their results in different ways. In 2021 one of them measured platinum at 43 to 111 gigapascal. When it is so hot, platinum goes much less into the metal. Now the core leaves not too little but too *much* of it in the rocks, and a further step must take some out again, with sulfide or with metal [@suer2021]. In 2026 another group measured five metals, gold among them, at 40 to 81 gigapascal. They find that $D$ falls so strongly with the heat that the growth of the Earth gives the amounts *without any late stones* [@blanchard2026].

Is the question decided? Look at the numbers of the second paper. For gold its model leaves 11 ppb in the rocks, and found are 1.7 ± 0.5. That is more than six times too much, on the other side. For the other four metals it is wrong by a factor of two at most. So the new story has a weak spot, and it is our gold.

## Surplus and story {#sec:gds-surplus-and-story}

Keep two things apart. *That* the rocks have more gold than a cold choice allows is measured. *Why* is a story, and at present there are two good ones, perhaps with some truth in both. In twenty years one of them may be gone. The surplus will still be there.

You will meet this often in geochemistry, for nobody can do the experiment again. So train yourself in the question: *which part of this sentence did somebody measure?*

::: check chk:gds-surplus-or-story
@fig:gds-check-surplus has six sentences on gold.

1. Which of them are measured, which are computed, and which are a story?
2. Which sentence would have to be changed if someone found a $D$ of 200 for a hot, deep Earth?
3. What would you want to measure to decide between the two stories?

::: figure fig:gds-check-surplus {fig=e4-02-check-surplus-or-story width=1}
Six sentences to sort.
:::
:::

You can now follow the gold of the Earth from the stones to the core, and you know what is certain about it and what is not. Now it is your turn, first with a pencil, and then with cards.
