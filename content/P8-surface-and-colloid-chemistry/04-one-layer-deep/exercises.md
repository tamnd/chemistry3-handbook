---
title: Exercises
---

Take $kT = \qty{4.12e-21}{J}$ and $RT = \qty{2479}{J/mol}$ at 25 °C, and $g = \qty{9.81}{m/s^2}$. For clean water you can use 74.2 mN/m at 10 °C, 72.7 at 20 °C and 72.0 at 25 °C [@iapws2014]. Each problem has a full solution in the next part.

## Short ones {#sec:lyr-short-ones}

::: exercise exr:lyr-coin {level=1 kind=estimation}
A coin is 23 mm wide. (a) How many molecules of stearic acid cover one side of it, if each stands on 0.20 nm²? (b) What is their mass? (c) Which part of a drop of 50 mm³ of melted acid would that be? Is it easy to put so little on a coin?
:::

::: exercise exr:lyr-report {level=1 kind=computation}
A report says: "Twenty litres of oil ran out, and the film on the lake has 0.4 square kilometres." (a) How thick is the film? (b) How many layers of 1.3 nm would that be? (c) How much oil would have been enough for one layer on this area? (d) A film does not lie evenly. Which two places do you expect on this lake?
:::

::: figure fig:lyr-problem-balance {fig=p8-04-problem-balance width=0.95}
A trough 5 cm wide, with a strip that is pushed in from the right. Five places of the strip, and the weight that lifts the disc, in hundredths of the weight on clean water. The numbers are invented for this problem.
:::

::: exercise exr:lyr-balance {level=1 kind=computation}
Clean water has 74.0 mN/m in this kitchen. (a) Compute the film pressure for each of the five places in @fig:lyr-problem-balance. (b) Which force does the strip feel at the last place? (c) At about which length do the molecules begin to touch? (d) How much palmitic acid is on the water, if it touches at 0.21 nm² for each molecule?
:::

::: figure fig:lyr-problem-four-molecules {fig=p8-04-problem-four-molecules width=1}
Four molecules, A to D, drawn as standing or bent chains with their heads down.
:::

::: exercise exr:lyr-four-molecules {level=1 kind=estimation}
(a) Sort the four molecules in @fig:lyr-problem-four-molecules by the area that each needs in a closed layer. (b) Sort them by the area for each *chain*. (c) Which two layers have about the same height? (d) One gram of A and one gram of C are spread. Which one covers more water, or is it nearly the same? No table is needed.
:::

::: exercise exr:lyr-salt-water {level=1 kind=data}
In 1891 Agnes Pockels measured a full solution of table salt. The weight that lifted her disc was 1.154 of the weight on water [@pockels1891]. (a) Such a solution has about 5.4 mol/L [@wikipediasaltwaterdata2026]. What do 1.6 mN/m for each mole in a litre predict for the ratio? (b) Which sign has the surface excess? (c) How much salt is missing at the top, in mol/m²? (d) She pushed the surface together as far as she could, and the weight stayed the same. Why does the salt behave so differently from a fat?
:::

## Two ideas in each {#sec:lyr-two-ideas}

::: exercise exr:lyr-strip-stops {level=2 kind=estimation views=true}
A trough holds clean water at 16 °C with 73.3 mN/m. A strip of paper floats on it and reaches from wall to wall, 5 cm. In front of it lie 30 cm of surface with a thin film of palmitic acid, 1.2 nm² for each molecule. Now soap is put behind the strip. It takes the tension there down to 40 mN/m and holds it there. (a) Draw the surface in front from above and from the side, before the soap comes. Which state is it? (b) Which force moves the strip in the first moment? (c) The strip runs and pushes the film together. At which film pressure does it stop? (d) Read the area for each molecule at this pressure from @fig:lyr-push-the-barrier. How far has the strip run? (e) More soap is added behind. Does the strip move on?
:::

::: figure fig:lyr-problem-two-errors {fig=p8-04-problem-two-errors width=0.8}
The ratio that a trough gives, film area divided by cell area, for a skin that is two full layers. Across: the share of the fats that was taken out of the cells. Up: the area for each molecule at the pressure at which the film was read.
:::

::: exercise exr:lyr-two-errors {level=2 kind=computation views=true}
Take a cell whose skin is two full layers of fats, with 0.65 nm² for each molecule in the cell. A laboratory takes out the share $f$ of the fats and reads the film at the area $a$ for each molecule. (a) Show that the ratio of film area to cell area is $2fa/(\qty{0.65}{nm^2})$. (b) With $f=0.5$ the laboratory finds a ratio of 2. Which $a$ did it read? Find the point in @fig:lyr-problem-two-errors. (c) Only the second fault is repaired, so $a=\qty{0.65}{nm^2}$. Which ratio comes out, and what would the laboratory have said about the cell? (d) Draw the skin that this laboratory would then believe in, and the true one. (e) Which test shows that $f$ is too small?
:::

::: figure fig:lyr-problem-other-soap {fig=p8-04-problem-other-soap width=0.95}
The tension of a soap without charge at 25 °C. The numbers are invented for this problem.
:::

::: exercise exr:lyr-other-soap {level=2 kind=data}
(a) Read the slope of the falling line in @fig:lyr-problem-other-soap for one power of ten, and turn it into a slope against $\ln c$. (b) Compute $\Gamma$ and the area for each molecule. (c) At which concentration is the kink? (d) A friend says that this soap is a salt with two ions. Which area does he get, and why does it look strange? (e) Follow the line up to clean water. What does the concentration there tell you?
:::

::: exercise exr:lyr-weak-current {level=2 kind=context}
Pockels put a little dirt on both sides of her strip, more of it on the left. Both surfaces still had the full tension on her balance. Then she took the strip away, and a weak current ran from the left to the right. She wrote that its cause was a pressure, and she put a word into brackets: "(osmotic?)" [@pockels1891]. (a) Suppose that the left side had 10 nm² for each molecule and the right side 100 nm². How large are the two film pressures at 25 °C? (b) Her balance showed one part in a hundred. Could it see the difference? (c) Which side pulls harder, and does the current run the right way? (d) Is "osmotic" a good word? Compare $\Pi_\mathrm{f}A = nRT$ with @def:osm-osmotic-pressure.
:::

::: exercise exr:lyr-warm-and-cold {level=2 kind=derivation}
A pond is shut in by banks. One half has 20 °C and the other 10 °C, and a flat gas lies on it. (a) First forget that water itself has another tension when it is warm. Show that the gas comes to rest when $a/T$ is the same on both sides. (b) Now take the water into account. Which way does the surface run, and which film pressure at the cold side stops it, if hardly any molecules are left at the warm side? (c) How large is $a$ there, by the law of the flat gas? (d) Which of the two effects is larger on a real pond?
:::

::: exercise exr:lyr-hundred-nanometres {level=2 kind=computation}
You want a coat of 100 nm on a clean plate of 5 cm × 5 cm, from layers of 2.44 nm. (a) How many layers are needed? (b) The first layer goes on when the plate is lifted. How many times does the plate go down and up after that? (c) Which area of film is used for both faces of the plate? (d) What is the mass of the acid in it, with 2.4 mg for each square metre? (e) Name two things that must be right in each of the dips.
:::

::: figure fig:lyr-problem-puddle-rainbow {fig=p8-04-problem-puddle-rainbow width=1}
Oil on a wet road. On the left a cut through the film: it is thickest in the middle. Light comes back from the oil and from the water below it.
:::

::: exercise exr:lyr-puddle {level=2 kind=context}
A drop of oil lies on a wet road and shows rings of colour. The index of the oil is 1.47 and that of water 1.33. A wave that comes back from a denser medium is turned over, crest into trough. One that comes back from a less dense medium is not. (a) Which of the two reflections in @fig:lyr-problem-puddle-rainbow is turned over? (b) So what does the film do with light when it is much thinner than a wave? (c) Compute the smallest thickness at which yellow light of 589 nm comes back strongly. How many layers of 1.3 nm is this? (d) Franklin saw colours near the oil, and farther out the oil was too thin to be seen. Explain both. (e) Why is Blodgett's glass dark at a quarter of a wave and the road bright?
:::

::: exercise exr:lyr-not-black {level=2 kind=computation}
At a face between two media with the indices $n_1$ and $n_2$ the share $r=(n_1-n_2)/(n_1+n_2)$ of the height of a wave comes back. The share of the light is $r^2$. (a) How much light comes back from bare glass with 1.64? (b) With a coat of a quarter of a wave the two heights are subtracted. How much light comes back with a coat of 1.471? (c) Which index would make the glass fully black, and how do you find it without a computer? (d) What comes back when the coat is half a wave thick?
:::

## Longer ones {#sec:lyr-longer-ones}

::: exercise exr:lyr-first-molecules {level=3 kind=derivation}
In a solution that is thin enough the tension falls along a straight line, $\gamma = \gamma_0 - bc$, for each substance that gathers at the surface and stays in one piece. (a) Find $\Gamma$ from @eq:lyr-gibbs. (b) Show that $\Pi_\mathrm{f} = \Gamma RT$, and say in words what this is. (c) A substance takes 2.0 mN/m off at 0.10 mmol/L and 25 °C. Which area does each molecule have? (d) Now look at @fig:lyr-tension-against-ln-c. Does the line there obey $\Pi_\mathrm{f} = \Gamma RT$ (with the factor 2)? What does the answer mean?
:::

::: exercise exr:lyr-added-salt {level=3 kind=derivation}
A soap with the concentration $c$ falls into two ions, a long one and a sodium ion. The water also has table salt with the concentration $c_\mathrm{s}$. (a) Write $\mathrm{d}\gamma$ as a sum of two terms, one for each ion that gathers at the surface. (b) Now only $c$ is changed. Show that
$$ m = 1+\frac{c}{c+c_\mathrm{s}}. $$
(c) Compute $m$ for $c = \qty{5}{mmol/L}$ and $c_\mathrm{s} = 0$, 5, 20 and 100 mmol/L. (d) The surface holds 3.4 µmol/m² in all four cases. Which slopes against $\ln c$ do you measure? (e) Somebody measures a soap in tap water and does not know its salt. How wrong can his area be?
:::

::: exercise exr:lyr-save-a-lake {level=3 kind=context}
An advertisement says: "One kilogram of our powder saves a whole lake from drying. It makes a layer that no water can cross." The powder is a long alcohol, \ce{C16H34O}, with 242 g/mol and 0.20 nm² for each molecule. (a) Which area can one kilogram cover at best? (b) Say that 5 mm of water dry away from this area each day. How many cubic metres is this? (c) In tests such films saved at best about 40 percent, and only 13 percent in a strong wind [@dhada2025]. How many cubic metres does the kilogram save on one day in the two cases? (d) What in the second sentence of the advertisement is wrong? (e) Which three questions would you ask before you put the powder on a lake where fish live?
:::

::: figure fig:lyr-problem-crumple {fig=p8-04-problem-crumple width=1}
A layer of oil that is pressed together. Left: the layer is full. Middle: the pressure is higher than beside a drop of the same oil, and nothing has happened yet. Right: a drop has formed.
:::

::: exercise exr:lyr-crumple {level=3 kind=context}
A drop of olive oil on water sends out molecules until the tension beside it has gone from 74 to 41 mN/m. (a) Which film pressure has a layer that is at rest beside a drop? (b) A layer without a drop is pressed up to 40 mN/m. One molecule of 1.2 nm² leaves it and goes into a drop. How much energy is won, in units of $kT$? (c) So the layer should break at once. Why can it stand for a while (@fig:lyr-problem-crumple)? Think of the drops that must begin small in Chapter 2. (d) Where in the layer would you look for the first drop? (e) Langmuir's layer of palmitic acid breaks at about 50 to 55 mN/m, and one of stearic acid measured in our time breaks at 53. Why should you not call this number a property of the acid?
:::

::: figure fig:lyr-problem-bump {fig=p8-04-problem-bump width=0.8}
A flat gas from above, in a square with the side $L$. One molecule runs towards the wall on the right and comes back.
:::

::: exercise exr:lyr-bump {level=3 kind=derivation}
Derive the law of the flat gas from bumps. (a) A molecule with the mass $m$ runs in the square of @fig:lyr-problem-bump with the speed $v_x$ towards the right wall. How often does it hit this wall in one second, and how much momentum does it give each time? (b) Which mean force do $N$ molecules give to the wall, and which film pressure? (c) For each direction the mean of $\tfrac12mv_x^2$ is $\tfrac12kT$. Finish the proof. (d) On water no molecule runs straight from wall to wall, for the water stops it after far less than its own length. Why is the law right all the same?
:::

::: figure fig:lyr-problem-three-lids {fig=p8-04-problem-three-lids width=1}
Three equal drops with fine grains. A is open. B has a lid with a row of holes above its rim. C has a lid with one hole above its middle. The rims are held by the table.
:::

::: exercise exr:lyr-three-lids {level=3 kind=context}
(a) Where does the water leave in each of the three cases in @fig:lyr-problem-three-lids? (b) Which way does the water in the drop flow in each case? (c) Predict the three stains. (d) An open drop dries on a warm plate, so its rim is warmer than its top. Now a second flow comes in. Which one, and what does it do? (e) You print a circuit with an ink that has grains of metal. Name three things that you can change to get a line that is even.
:::
