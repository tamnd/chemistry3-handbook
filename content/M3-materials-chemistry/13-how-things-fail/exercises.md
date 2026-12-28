---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. For the two alloys of @fig:tir-measured-curve the highest stress is $1501\,N^{-0.156}$ for the aluminium and $1043\,N^{-0.077}$ for the steel, both in MPa and for equal pull and push. All of these are problems for paper. Please break nothing for them.

## First steps

::: exercise exr:tir-door {level=1 kind=estimation}
The door of a school kitchen has two hinges and a handle with a spring.

- *(a)* Estimate how often the door is opened in ten years. Write down each number that you guess.
- *(b)* Is this more or less than the 1.2 million loads that broke a bar at 172 MPa?
- *(c)* The spring in the handle gets two swings for each opening, one from each side. What does this change?
:::

::: exercise exr:tir-four-histories {level=1 kind=context}
To which of the five families of @sec:tir-five-families does each case belong? Give the word of the story that tells it to you.

- *(a)* A clothes rail of plastic held twenty coats. After two winters it hangs down in the middle.
- *(b)* The spring of a garden gate breaks one morning. The gate had opened and closed some hundred times a day.
- *(c)* A ladder slips, and a rung hits the edge of a wall. The rung is bent.
- *(d)* A rubber ring in a cupboard was never used. After twelve years it falls to pieces in your hand.
- *(e)* A nail in a wet fence has become thin in the middle.
:::

::: exercise exr:tir-solder {level=1 kind=computation}
A solder melts at 183 °C. In a radio on a sunny shelf it has 60 °C.

- *(a)* Compute $T_\mathrm{h}$.
- *(b)* Somebody computes $60/183 = 0.33$ and says: "Cold." What went wrong?
- *(c)* At which temperature would the solder be at 0.35?
:::

::: exercise exr:tir-read-the-line {level=1 kind=data}
Use @fig:tir-measured-curve first, and then the equations above.

- *(a)* Read the life of the aluminium bar at 250 MPa.
- *(b)* Compute it.
- *(c)* A part gets 500 such loads a day. For how many days does the line say that it lives? Why do you not write this number on the part?
:::

## Two ideas

::: exercise exr:tir-crank {level=2 kind=context views=true}
The crank of a bicycle is an arm of forged aluminium alloy. It passes your push from the pedal to the chain wheel. A part has a job, and the job decides. @fig:tir-problem-bicycle-crank shows a crank with two scratches of the same depth.

- *(a)* *In numbers.* What is one load for the crank? How many does it get on 20 km, if you turn it 70 times a minute at 20 km/h?
- *(b)* *What the hand can find.* Where does the crank bend more, near the pedal or near the axle? Why?
- *(c)* *At the end of the scratch.* One scratch runs along the arm, and one runs across it. At which one do the rows of atoms feel more, and why?
- *(d)* The owner wants to polish the scratch away and ride on. What do you say?
:::

::: figure fig:tir-problem-bicycle-crank {fig=m3-13-problem-bicycle-crank width=1}
For the problem with the crank. Seen from the side, with the push on the pedal.
:::

::: exercise exr:tir-next-look {level=2 kind=computation}
An inspector finds a crack with a half length of 4.0 mm in a sheet that carries no person. After 50,000 more loads it has 5.0 mm. The last length is 25 mm.

- *(a)* Find $B$ in @eq:tir-loads-to-grow.
- *(b)* How many loads are left?
- *(c)* A colleague says: "It grew 1 mm in 50,000 loads, and 20 mm are left. So it has a million." Where is his mistake?
- *(d)* When is the next look, if one wants three chances?
:::

::: exercise exr:tir-glue {level=2 kind=computation}
A glue in an oven of 65 °C had lost half its strength after 60 days. It is to work at 20 °C.

- *(a)* How many years does that give with $E_\mathrm{a} = \qty{60}{kJ/mol}$?
- *(b)* And with 90 kJ/mol?
- *(c)* The activation energy was never measured. What do you ask the laboratory to do next?
:::

::: exercise exr:tir-two-faces {level=2 kind=context views=true}
@fig:tir-problem-two-faces shows the faces of two broken bolts from the same machine.

- *(a)* *What the eye sees.* Where did the crack of each bolt begin, and which part tore last?
- *(b)* *What the grains did.* One of the two bolts had a high load and one a low load. Which is which? Look at the size of the last part.
- *(c)* *In numbers.* The last part of bolt a is one fifth of its area. The bolt bore 12 kN at the end, and the whole area is 80 mm². How large was the mean stress on the last part?
- *(d)* Tell the story of bolt b in four sentences, from its first day to its last.
:::

::: figure fig:tir-problem-two-faces {fig=m3-13-problem-two-faces width=1}
For the problem with the two bolts. Drawn, not photographed.
:::

::: exercise exr:tir-sixth-bar {level=2 kind=data}
The five broken bars of steel in the lab give the line $1043\,N^{-0.077}$ (in MPa). The sixth bar did not break. Look at @fig:tir-some-have-a-floor.

- *(a)* A student counts the sixth bar as broken at 13.7 million loads. His line is $982\,N^{-0.072}$. What does each line say about the stress for 100 million loads?
- *(b)* Both numbers use a part of the axis on which nobody measured. Which of the two lines is wrong in its use of the data?
- *(c)* What would the curve look like if this steel has a floor at 310 MPa? Which bars would you test next?
:::

::: exercise exr:tir-double-load {level=2 kind=context}
We made up this line from an advertisement: "Our swing was tested with the double load. So it lasts for ever."

- *(a)* What does the test show, and what does it not show?
- *(b)* Which story in this chapter shows that such a test can even mislead the maker?
- *(c)* Write an honest line that is no longer than the one above.
:::

## An evening each

::: exercise exr:tir-mixed-loads {level=3 kind=derivation}
Real parts get high and low loads in turn. Suppose that each load uses up the share $1/N$ of the life, where $N$ is the life at its height.

- *(a)* Show that the part breaks when $n_1/N_1 + n_2/N_2 = 1$.
- *(b)* A part of the aluminium alloy gets 200 loads of 200 MPa and 2 loads of 345 MPa each day. For how many days does it live?
- *(c)* Which share of the damage comes from the two high loads?
- *(d)* In @sec:tir-first-jet some bars first got 3,600 high loads, and then they held far longer than new ones. What does this say about the assumption?
:::

::: exercise exr:tir-stronger-metal {level=3 kind=derivation}
A designer loads each metal with the same share $1/n$ of its yield strength $\sigma_\mathrm{y}$.

- *(a)* Show that the last length is $a_\mathrm{last} = \dfrac{1}{\pi}\Bigl(\dfrac{nK_\mathrm{c}}{\sigma_\mathrm{y}}\Bigr)^2$.
- *(b)* Two thin sheets had $K_\mathrm{c} = 62.2$ and 44.4 MPa m$^{1/2}$ [@hudson1969]. For their yield strengths take our round numbers 350 and 500 MPa. Compute both last lengths for $n = 2$.
- *(c)* The second sheet makes the part lighter. What does the maker pay for it?
- *(d)* A thick plate of the same alloy has a smaller $K_\mathrm{c}$ than a thin sheet. Why must one not take a number from a table without its thickness?
:::

::: exercise exr:tir-blade {level=3 kind=computation}
A part of Nimonic 80A has to bear 247 MPa for 20,000 hours. Two bars were tested at this stress: one broke after 13,386 hours at 650 °C, the other after 1,735 hours at 700 °C [@manson1959]. Look at @fig:tir-one-number-for-heat-and-time.

- *(a)* Compute $P$ with the constant 20 from each bar, and from it the highest temperature for 20,000 hours. The two answers should be equal. Are they?
- *(b)* Do the same with the constant 15.
- *(c)* Which constant fits this alloy better? Find the one that makes both bars agree exactly.
- *(d)* Why does the maker choose a temperature that is lower than all of these?
:::

::: exercise exr:tir-bend-in-the-line {level=3 kind=derivation}
Two reactions age a plastic side by side, with the rates $k_\mathrm{A}$ and $k_\mathrm{B}$ and the activation energies $E_\mathrm{A} > E_\mathrm{B}$.

- *(a)* Show that the slope of $\ln(k_\mathrm{A}+k_\mathrm{B})$ against $1/T$ is $-E/R$ with $E = \dfrac{k_\mathrm{A}E_\mathrm{A}+k_\mathrm{B}E_\mathrm{B}}{k_\mathrm{A}+k_\mathrm{B}}$.
- *(b)* What is $E$ far above and far below the temperature at which both are equally fast?
- *(c)* For the two reactions of @sec:tir-trap find this temperature.
- *(d)* A laboratory tests at 60, 70 and 80 °C and finds a nice straight line. Which $E$ does it find at 70 °C, and what does the line hide?
:::

::: exercise exr:tir-one-in-a-thousand {level=3 kind=data}
Take the ten bars of 24S-T3 from Table 2 of the lab. Suppose that the *logarithms* of the lives follow the bell curve.

- *(a)* Compute the mean and the standard deviation of the ten logarithms.
- *(b)* On a bell curve one in a thousand lies more than 3.09 standard deviations below the mean. Which life does that give?
- *(c)* Do the same with the four bars of @ex:tir-scatter, all at 414 MPa. How far is the promise below the shortest life now?
- *(d)* Now look at 75S-T6. Why is the bell curve a bad guess there?
- *(e)* Say in one sentence why four bars do not allow a promise of one in a thousand.
:::
