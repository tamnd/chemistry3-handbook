---
title: Problems
---

Take the indices from the table in @sec:lum-lean, $c = 2.998 \times 10^8$ m/s, $e = 1.602 \times 10^{-19}$ C, $\sigma_\mathrm{SB} = 5.670 \times 10^{-8}$ W/(m² K⁴) and $\varepsilon_0 = 8.854 \times 10^{-12}$ F/m. Air has the index 1. A part without a name is made up for this page. All designs are sums on paper.

## First steps

::: exercise exr:lum-four-panes {level=1 kind=computation}
A window has four panes of glass with an index of 1.523, one behind the other, with air between them.

1. How many faces does the light cross?
2. How much light passes by the simple count of @eq:lum-simple-stack?
3. How much passes when the light that goes to and fro is counted (@eq:lum-stack)?
4. Why is the second answer larger?
5. At how many panes does half of the light turn back? Use the better count.
:::

::: exercise exr:lum-six-looks {level=1 kind=context views=true}
Six things lie on a table: an ice cube, a heap of table salt, a red ruby, a new copper coin, the foam on a glass of water with soap, and a pane of window glass.

1. Sort them into the four looks of @fig:lum-four.
2. For each look write one line: what do the electrons do, and are there many faces?
3. Draw one thing of each look in three views: what the eye sees, how the light runs in it, and its bands with the filled part dark.
4. Which of the six could change its look without any change of its substance? How?
:::

::: exercise exr:lum-diamond-angle {level=1 kind=computation}
1. Compute the critical angle of diamond against air.
2. Compute it against water.
3. A ring with a diamond lies in water. Does the stone shine more or less than in air? Give two reasons, one with an angle and one with the share thrown back.
4. A ray inside a crystal of table salt meets the face to air at 42° from the upright line. Does it leave?
:::

::: exercise exr:lum-faces-in-a-sheet {level=1 kind=estimation}
A sheet of paper is about 0.1 mm thick. In one study the fibres of wood pulp were 19 µm wide on average [@chen2015paper]. They lie flat on each other, with air between them.

1. A fibre is flattened when the sheet is pressed. Take a thickness of 10 µm for it. About how many fibres lie on each other?
2. How many faces are there on the way through?
3. Many fibres are hollow, and the hollow can stay open. How does this change your number?
4. How much light passes with 20 faces, and how much with 40? Use the index 1.56.
5. A real sheet lets less light through than this. Name one thing that the model leaves out.
:::

## Two ideas at once

::: exercise exr:lum-two-readings {level=2 kind=data}
A made-up fibre is measured at five places. The table has the power of the light that is still in it.

| Distance / km | Power / mW |
| ---: | ---: |
| 10 | 0.64 |
| 20 | 0.40 |
| 30 | 0.26 |
| 40 | 0.158 |
| 50 | 0.101 |

::: figure fig:lum-problem-readings {fig=m3-09-problem-two-readings width=1}
The five readings, invented for this problem, on a scale of powers of ten.
:::

1. Why do the points lie on a straight line in this picture?
2. Compute the loss in dB/km from the first and the last reading.
3. How much power went in at the beginning?
4. How far could one go until 1 percent of it is left?
5. A second fibre loses 1.0 dB more at one place, where two pieces are joined badly. How would you see this in the picture?
:::

::: exercise exr:lum-stack-of-faces {level=2 kind=derivation}
Two layers stand one behind the other. The first lets the share $T_1$ pass and throws back $R_1$, the second $T_2$ and $R_2$. No light is taken, so $T + R = 1$ for each.

1. Light passes layer 1 and goes to and fro between the two. Add up all that leaves behind layer 2, and show that $T = T_1 T_2/(1 - R_1 R_2)$.
2. Show that $\dfrac{1 - T}{T} = \dfrac{R_1}{T_1} + \dfrac{R_2}{T_2}$. So the quantity $R/T$ is *added* when layers are put in a row.
3. Derive @eq:lum-stack for $N$ equal faces.
4. What passes a stack of 1,000 faces of paper fibre in air? What does the simple count say? Which of the two fits what you know about a thick book held in front of a lamp?
:::

::: exercise exr:lum-greenhouse-pane {level=2 kind=context}
A greenhouse has single panes. A film with $\epsilon = 0.15$ can go on one face of each pane. A part has a job, so begin with the job.

::: figure fig:lum-problem-greenhouse {fig=m3-09-problem-greenhouse-pane width=1}
One pane with the film on the side of the plants or on the side of the wind. The numbers beside the arrows are the heat that each way carries for bare glass, in W/(m² K).
:::

Through the air, 3 W/(m² K) pass from the room to the glass and 19 from the glass to the wind. Radiation between a face and its surroundings carries $\epsilon \times 5.14$ W/(m² K). Bare glass has $\epsilon = 0.83$.

1. Write the job of the pane in one sentence, with day and night in it.
2. Compute $U_\mathrm{w}$ for the bare pane, for the film inside and for the film outside.
3. Which side is better, and why? Say it with the two resistances.
4. On cold nights water condenses on the inner face. A layer of water takes nearly all radiation at 10 µm. What happens to your answer?
5. Where would you put the film, if you may change the window?
:::

::: exercise exr:lum-wet-shirt {level=2 kind=context views=true}
A light blue shirt gets a dark spot where water fell on it. The spot is a darker *blue* and not grey.

1. Draw a cut through the dry cloth and one through the wet cloth, with the way of the light. Use @fig:lum-spot as a model.
2. Draw beside it what the eye sees, and a sketch of the light that comes back against the wavelength for both.
3. Why does the wet place send back less light?
4. Why is the light that does come back from it more blue than before?
5. Will a drop of oil make the spot darker than water? Give the reason and what could spoil it.
:::

::: exercise exr:lum-double-film {level=2 kind=computation}
A clear conductor has $1/\kappa = 5.2 \times 10^{-6}$ Ω m. A film of it is 70 nm thick.

1. Compute the resistance of a square.
2. The film is made twice as thick. What does a square have now? What does a square of twice the side length have?
3. A strip is 12 cm long and 4 mm wide. Compute its resistance for the film of 70 nm.
4. A large solar cell asks for 10 Ω for a square. How thick must the film be? Compare it with a wavelength of green light.
5. What speaks against this film, and what do the makers do instead? Think of thin fingers of metal on a solar cell.
:::

::: exercise exr:lum-check-a-sentence {level=2 kind=context}
*Check a sentence.* This one was invented for this page: "Our new glass lets in all the light and keeps out all the heat."

1. Which part of the sentence cannot be true for any bare pane? Give a number.
2. The sun shines nearly like a black body of 5,772 K. Then 12 percent of its energy lie below 0.40 µm, 37 percent between 0.40 and 0.70 µm, and 51 percent above. What does the light do in a room when it falls on a dark floor?
3. How much of the energy of the sun can a pane keep out at most, if it lets all visible light in?
4. The word "heat" can mean two things here. Name both, and say which one a film of silver treats in winter.
5. Write an honest sentence for the same glass. It must have a number, and it must name the job.
:::

## For a long evening

::: exercise exr:lum-two-warm-faces {level=3 kind=derivation}
Two large faces stand opposite each other. A black face at the temperature $T_1$ sends out $\sigma_\mathrm{SB}T_1^4$ for each square metre.

::: figure fig:lum-problem-faces {fig=m3-09-problem-two-warm-faces width=1}
Radiation that starts at the left face goes to and fro. At each face a part is taken and the rest is thrown back.
:::

1. The left face sends out $\epsilon_1\sigma_\mathrm{SB}T_1^4$. Which share of it does the right face take at the first meeting, and which share comes back?
2. Follow the radiation to and fro and add up all that the right face takes. Show that the sum is $\sigma_\mathrm{SB}T_1^4/(1/\epsilon_1 + 1/\epsilon_2 - 1)$.
3. Write the same for the way back and take the difference.
4. For $T_1$ close to $T_2$ show that $T_1^4 - T_2^4 \approx 4\bar T^3(T_1 - T_2)$. How good is this for 288 K and 278 K?
5. Put a thin sheet with $\epsilon = 0.03$ on both sides between two bare panes, without touching them. By which factor does the radiation fall, compared with one film on a pane?
:::

::: exercise exr:lum-no-reflection {level=3 kind=derivation}
A thin clear layer with the index $n_1$ lies on glass with the index $n_2$. Light comes from air and falls straight on it.

::: figure fig:lum-problem-layer {fig=m3-09-problem-no-reflection width=1}
Two waves come back, one from each face of the layer. They cancel when they are equally strong and meet crest on trough.
:::

1. The two waves should be equally strong. Set the shares of the two faces equal and show that $n_1 = \sqrt{n_2}$.
2. The second wave has a longer way. Both waves turn over at their face, because each time the index grows. Show that the layer must be $\lambda/4n_1$ thick.
3. Compute both numbers for window glass, 1.525, and green light of 550 nm.
4. No solid that lasts has such a small index. Magnesium fluoride has 1.378. For a layer of the right thickness the rest is $\left(\dfrac{n_2 - n_1^2}{n_2 + n_1^2}\right)^2$. Compute it and compare it with bare glass.
5. A plate of silicon has an index of about 4 in green light. Which layer does a solar cell ask for?
:::

::: exercise exr:lum-edge-at-two {level=3 kind=computation}
A film should let all light up to 2.0 µm pass and throw back what is longer. Take $\varepsilon_\infty = 4$ and $m^* = 0.35$ times $9.109 \times 10^{-31}$ kg.

1. Solve @eq:lum-mirror-edge for $n_\mathrm{e}$ and compute it.
2. A film with $1.2 \times 10^{27}$ electrons in a cubic metre and a thickness of 70 nm has 74 Ω for a square. The electrons move equally well in the new film. Compute its ohms for the same thickness.
3. For which job is such a film good: a screen, a solar cell for infrared light, or a window for a hot country? Give a reason for each.
4. Somebody wants the edge at 0.40 µm. How many electrons are needed, and what does the film look like?
:::

::: exercise exr:lum-glass-rainbow {level=3 kind=data}
A prism with an angle of $A = 60°$ at the top turns a ray that goes through it symmetrically by

$$\delta = 2\arcsin\!\left(n \sin\frac{A}{2}\right) - A$$

1. Derive this from @eq:lum-refraction. The ray inside runs parallel to the base.
2. Take the indices of fused silica for violet, yellow and red from the table in @sec:lum-table-compare. Compute the three angles.
3. How long is the band from violet to red on a wall 3 m away?
4. For window glass the angles are 40.10°, 39.22° and 39.00°. Which glass would you take for a prism, and which one for a lens? What is the job of each?
5. From which index on does no light get through this prism in the symmetrical way?
:::

::: exercise exr:lum-thin-silver {level=3 kind=estimation}
Inside silver green light falls to $1/\mathrm{e}$ of its strength after 12.6 nm, computed from the measured index [@polyanskiy2024]. A layer of silver atoms is about 0.24 nm thick.

1. Estimate how thick a film may be to let half of the green light pass. Leave out what the faces throw back.
2. How many layers of atoms is this?
3. Our full calculation for a film of 10 nm on glass gives 66 percent that pass, and your way gives another number. Which one is larger? Find a reason.
4. How much gets through a mirror of 100 nm?
5. A real film of 5 nm on glass is often no film at all. What do you think happens to the silver atoms, and why does this spoil the job?
:::
