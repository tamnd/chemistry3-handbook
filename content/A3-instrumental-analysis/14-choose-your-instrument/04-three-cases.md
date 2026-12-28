---
title: Three Cases
---

## The tea {#sec:pik-tea}

The first person wants to know how much caffeine is in *this* cup. You ask what she will do with the number. She wants to compare it with another cup at home, and ± 10 percent is good enough.

Cross out the rows. Caffeine is a molecule, so the scale, the three rows for atoms, the electrode and the two pans are out. Infrared light does not come through a watery liquid. Ultraviolet light sees many substances of the tea at the same time, caffeine has no glow that anybody uses here, and Raman light is too weak for so little in a brown liquid. Four rows are left: the thin layer, the gas column, the liquid column and the mass spectrometer.

Now the last question. A spot on a layer can be read to 10 percent only with much care, so it leaves no room for other errors. For the gas column the caffeine must first be taken out of the water. The mass spectrometer costs ten times more and adds nothing, because nobody asks for a trace. The *liquid column* with a lamp behind it takes the tea nearly as it is.

::: figure fig:pik-case-tea {fig=a3-14-case-tea width=1}
The way of the tea: measure the volume of the cup, take a small part, filter it, send it through the column, read the area, compare it with a line of standards. The chain goes backwards at the end, from the small part to the cup.
:::

::: example ex:pik-tea (Is the limit of the column a problem?)
Green teas in a study of 2025 had 11 to 28 mg of caffeine in 200 mL. The detection limit of its column was 0.13 mg/L [@ayakdas2025]. The wish is ± 10 percent. Which part of the work decides?

*The limit.* A litre is five times 200 mL, so the teas have 55 to 140 mg/L. Even the weakest is $55/0.13 = 420$ times above the limit. The limit does not matter. A column with a limit ten times lower would give the same answer.

*The chain.* Our budget is a model: 1 percent for the volume of the cup, 1 percent for the small part, 2 percent for the line of standards, 1 percent for the area. Squares add (@sec:pre-squares):
$$ u = \sqrt{1^2 + 1^2 + 2^2 + 1^2} = \qty{2.6}{}\ \text{percent} . $$

*The answer.* That is far below 10 percent, so one run of the cup and a line of standards are enough. A second run is still wise. It does not make the number much better, but it catches a blunder.

*What if she asks for "a cup of this tea"?* Then the scatter from cup to cup comes in, 12.7 percent. One cup would give 13 percent. Two cups give $\sqrt{12.7^2/2 + 2.6^2} = 9.4$ percent, and that is enough by a hair.
:::

::: figure fig:pik-case-tea-budget {fig=a3-14-case-tea-budget width=1}
The parts of the error for two questions about one tea. The four small bars are a model. The long bar is the scatter of two infusions in the study.
:::

The report has one line: "This cup holds 27 mg of caffeine, ± 1 mg (one standard uncertainty). It says nothing about the next cup."

## The coin {#sec:pik-coin}

The second person puts his coin on the counter. It is a five-cent coin from Canada. He asks if it is nickel, and he wants to have it back as it was.

Begin with what costs nothing: *read the coin*. It has a year on it. From 1955 to 1981 these coins were made of 99.9 percent nickel, and from 1982 to 1989 of an alloy with 75 percent copper [@wikipedianickelcanada2026]. If the year is 1960, the list of the maker answers the question. No instrument is needed, and the person can go home.

But the coin on the counter says 1951. In that year the mint changed over from nickel to steel. *Both* kinds carry the year 1951. The page gives both 4.54 g and 21.3 mm [@wikipedianickelcanada2026]. And the steel is covered: with 0.0127 mm of nickel, and on it 0.0003 mm of chromium [@colonialacrescoin2026].

So the scale does not help, because both weigh the same. The ruler does not help either. And the magnet? It pulls nickel, and it pulls steel as well [@delamattercoins2026]. This is the answer to the question before the chapter: *for some coins yes, and for others no*.

Is there not the density? Nickel has 8.90 g/cm³ and iron 7.87 [@hubbell2004]. That is a difference of 13 percent. But the coin has a raised rim and a picture, and you do not know its volume from a ruler (@fig:pik-case-coin-by-weight). For a five-cent coin of the United States, the mass, the width and the height of the rim give 7.3 g/cm³, and its metal has 8.9. The error of the shape is 19 percent. It is larger than the difference that we want to see.

::: figure fig:pik-case-coin-by-weight {fig=a3-14-case-coin-by-weight width=1}
Densities of four metals, and what a kitchen finds for a coin with known metal. The bar is the error of a ruler and a kitchen scale. The arrow is the error of the shape, and more digits do not remove it.
:::

Cross out the rows now. The question asks for atoms, so the rows for molecules and ions go. The coin must stay whole, so the flame, the plasma and the two pans go. The scale has failed. *X-ray fluorescence* is left. The coin lies on a small window of a closed instrument that only trained people use, and nothing is used up (@sec:flm-coin).

::: figure fig:pik-case-coin {fig=a3-14-case-coin width=1}
The coin on the window of a closed instrument. X-rays go in, and other X-rays come back from its skin. On the right are the places where the lines of the two kinds are expected, computed. The heights are invented, a model.
:::

Compute the places with @eq:flm-moseley. Chromium has $10.2 \times 23^2 = 5400$ eV, iron $10.2 \times 25^2 = 6380$ eV and nickel $10.2 \times 27^2 = 7440$ eV. They are a whole keV apart. A coin of nickel shows one large line at 7.4 keV. But the steel coin shows this line as well, because it has a layer of nickel. So a line of nickel proves nothing here. *Look for the iron.* The layer is thin: of the X-rays of iron that go straight up, about a third come out through 0.0127 mm of nickel, computed as in @ex:pik-coin from the same table [@hubbell2004]. So the steel coin has a line at 6.4 keV, and a small one of chromium at 5.4 keV. The coin of nickel has neither. The answer takes a minute, and its error does not matter: the question was *which*, and not *how much*.

::: example ex:pik-coin (How deep does an X-ray look?)
A five-cent coin of the United States weighs 5.000 g, and the law gives it 75 percent copper and 25 percent nickel [@usc5112]. How much nickel is in it? And how much of the coin does an X-ray instrument see?

*The nickel.* $5.000 \times 0.25 = 1.25$ g.

*The depth.* The X-rays of nickel must come out through the metal above them. One gram of this alloy on one square centimetre weakens them as a strong filter does: the table of NIST gives 62 cm²/g at 7.48 keV [@hubbell2004]. With 8.93 g/cm³ the depth from which a share of $1/e$ still comes out is
$$ \frac{1}{62 \times \qty{8.93}{}} = \qty{0.0018}{}\ \text{cm} = 18\ \text{µm} . $$

*Read it.* Nine tenths of the signal come from the upper 41 µm. The coin is 1.95 mm thick, so the instrument sees about a fiftieth of it. For a coin that is the same all through, this is enough. For a coin with layers it is a trap.
:::

A two-euro coin has such layers. Its ring is the same alloy, 75 percent copper and 25 percent nickel. Its middle has three layers: nickel brass, nickel, nickel brass [@eucoins2014]. An X-ray instrument that looks at the middle reports copper, zinc and nickel. It never hears of the layer of pure nickel inside.

::: figure fig:pik-coin-with-three-layers {fig=a3-14-coin-with-three-layers width=1}
A cut through a two-euro coin, a drawing that is not to scale. The thin orange lines at the faces show how deep the instrument looks.
:::

So the report must say what was looked at: "The *skin* of this coin is nickel. No chromium and no iron were seen." The second sentence is the one that decides. Could somebody have put a thick skin of nickel on another metal? The X-rays cannot tell. But here two things speak together. No iron comes through, and only two kinds were made in that year, and the other one would show its iron. The instrument answers only because we knew the two possible answers before.

## The tonic water {#sec:pik-tonic}

The third person has a bottle of tonic water. The label says 65 mg of quinine in a litre. (We made up this label. It is a model.) He asks if the label is right.

Quinine is a molecule that glows, and little else in the drink does. You have met the way. In a laboratory the drink is made 25 times thinner, it gets some acid, and an instrument reads the blue glow (@sec:glw-tonic). A liquid column could do it as well, with more work and at a higher price. So the glow it is.

::: figure fig:pik-case-tonic {fig=a3-14-case-tonic width=1}
The way of the tonic water: one part of the drink in 25 parts, the glow, the line of standards, and back by the factor of 25.
:::

But how good must the answer be? "Is the label right?" has no number in it. Ask back: from which difference on would you call it wrong? He says: "5 mg/L." By the rule of a third the error must be at most $5/3 = 1.7$ mg/L @eq:vad-third.

::: example ex:pik-tonic (Is a reading of 70 a proof?)
You measure once and find 70 mg/L. When five groups of a university measured the same drink, their results scattered with a standard deviation of 3.7 mg/L for one drink and 2.7 mg/L for another [@harcher2025]. Together this is about 3.2 mg/L for one group. Is the label with 65 wrong?

*Count in errors.* The distance is $70 - 65 = 5$ mg/L, and $5/3.2 = 1.6$. A distance of 1.6 errors or more comes by chance in about 12 of 100 cases, when the label is right.

*So it is not proved wrong.* It is not proved right either. One reading is too weak for this question.

*What would do?* You need $u \le 1.7$. The mean of $n$ groups has the error $3.2/\sqrt n$. So $n \ge (3.2/1.7)^2 = 3.5$, and four full groups are needed, each from a fresh part of the drink.

*Look for the trap.* This counts only what changes from group to group. If all four use the same bad standard, all four are wrong together, and the mean hides it. So one of them should be a drink with a known amount added (@sec:vad-known-addition).
:::

::: figure fig:pik-label-and-reading {fig=a3-14-label-and-reading width=1}
One reading and the mean of four, both at 70 mg/L, against a label with 65. The bars are one standard uncertainty long to each side, and the thin lines are three.
:::

The report: "We found 70 mg/L, ± 1.6 mg/L, from four groups. This is 5 mg/L more than the label says, and it is three times the error." It does not say why.

## A cheaper way {#sec:pik-cheaper}

Somebody at your side will say: "This can be done for less." Take it seriously. It is often true.

There is a good way to defend a choice, and it uses one question: *what would the cheaper row have answered?* For the tea, a lamp without a column would have given one number for all that takes up the light. It would have been too high, and nobody would have seen it. For the coin, the scale would have said 4.54 g, for either kind. For the tonic water, one reading in place of four would have said 70, and you would have called an honest label wrong or a wrong one right.

If you cannot name what goes wrong with the cheaper row, take the cheaper row.

::: check chk:pik-who-needs-none
Look at @fig:pik-check-who-needs-none. Four people stand at the counter.

1. Who needs no instrument at all? Where does the answer stand?
2. Who needs only a scale?
3. For whom would you look at the number of samples first?
4. One of the wishes is not yet a question. Which one, and what do you ask back?
:::

::: figure fig:pik-check-who-needs-none {fig=a3-14-check-who-needs-none width=1}
For @chk:pik-who-needs-none. Four wishes at one counter.
:::
