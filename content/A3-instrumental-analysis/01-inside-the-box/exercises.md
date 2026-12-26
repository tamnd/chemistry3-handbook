---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it. In an estimate, a factor of three either way is a good result. A photon with the wavelength $\lambda$ in nanometres has the energy $1240/\lambda$ in electronvolts, and one watt of such photons gives $\lambda/1240$ amperes when each photon frees an electron. Numbers without a source are invented for this page. All of this is work on paper.

## First steps

::: exercise exr:ins-ph-meter {level=1 kind=context views=true}
A pH meter has a thin glass bulb that stands in the liquid. A voltage appears across the glass, and it depends on the hydrogen ions outside. A second electrode gives the voltage something to be compared with.

- *(a)* Draw the five boxes, and write one part of the pH meter into each of them. Which box is empty, or shared by two parts?
- *(b)* Say the same as one sentence that follows the signal from the liquid to the screen. Use the word "becomes" at least twice.
- *(c)* Hold your drawing against that of the kitchen thermometer in @fig:ins-kitchen. Which box does the pH meter have that the thermometer does not have?
- *(d)* A pH meter has no blank. What does one do in its place?
:::

::: exercise exr:ins-photons-violet {level=1 kind=computation}
\qty{1.0}{\micro W} of violet light with \qty{400}{nm} falls on a diode with the yield 0.50.

- *(a)* How many photons arrive each second?
- *(b)* What is the current?
- *(c)* The same power now comes as red light with \qty{700}{nm}, and the yield is the same. What is the current?
- *(d)* A friend says: "Violet light has more energy, so it must give more current." Where is his mistake?
:::

::: exercise exr:ins-steps-3v {level=1 kind=computation}
A small meter has a converter with 12 bits and a range from 0 to \qty{3.3}{V}. The blank gives \qty{2.000}{V}. The sample gives \qty{2.0}{mV} less.

- *(a)* How large is one step?
- *(b)* With how many steps does the meter see the sample?
- *(c)* You own an amplifier with the factor 100. Why can you not put it straight before the converter? What must happen first?
:::

::: exercise exr:ins-three-values {level=1 kind=data}
Three patches in one picture have the values 64, 128 and 192.

- *(a)* Turn each of them into a share of light with @eq:ins-share.
- *(b)* The values go up in equal steps. By what factor does the light grow from the first patch to the second, and from the second to the third?
- *(c)* One of the patches is a paper with half of the light of white paper. White has the value 255 here. Is it one of the three? Which value would it have?
:::

## Two ideas at once

::: exercise exr:ins-three-samples {level=2 kind=data}
@fig:ins-problem-response shows the response of an instrument, and three samples with their readings: A 0.42, B 1.07 and C 1.20.

- *(a)* Find the sensitivity in the straight part.
- *(b)* Read the concentration of A from the straight line.
- *(c)* What can you say about B? About C?
- *(d)* You dilute C, one part in ten parts, and read 0.26. What was the concentration of C?
- *(e)* Somebody reads C from the straight line, as if it had no end. What does he write, and by what factor is he wrong?
:::

::: figure fig:ins-problem-response {fig=a3-01-problem-response width=0.95}
For @exr:ins-three-samples. The curve was made with known solutions. A model.
:::

::: exercise exr:ins-unknown-box {level=2 kind=context views=true}
@fig:ins-problem-open-box shows an instrument with its lid off. Nobody tells you what it is for. A small lamp sends a band of light into a cup. The detector does not stand behind the cup but beside it.

- *(a)* Give each part its box. Which part is the selector? Look at the *place* of things and not only at the things.
- *(b)* The cup has clean water in it. What does the detector show, more or less?
- *(c)* Now the water has fine mud in it. Draw what happens to the light, and then draw the reading against the amount of mud, for little mud and for a lot of it.
- *(d)* What does the instrument measure? What goes into its blank?
:::

::: figure fig:ins-problem-open-box {fig=a3-01-problem-open-box width=0.95}
For @exr:ins-unknown-box, seen from above.
:::

::: exercise exr:ins-window-in-the-corner {level=2 kind=data}
A student takes a picture of three fields in the same light. One is white, one gives back half as much and one a quarter as much. She reads the values 255, 201 and 148.

- *(a)* Turn them into shares of light.
- *(b)* Compute the ratio of the half field to the quarter field, and of the white field to the half field. Both should be 2.
- *(c)* What has happened? What was the share of the white field in truth, on the same scale?
- *(d)* What does she change before the next picture?
:::

::: exercise exr:ins-dark-left {level=2 kind=computation}
A detector shows \qty{0.010}{V} in the dark. The blank gives \qty{1.010}{V}, and three solutions give 0.510, 0.110 and \qty{0.020}{V}.

- *(a)* Compute the three absorbances in the right way.
- *(b)* Compute them again as if there were no dark reading.
- *(c)* The solutions had 3, 10 and \qty{20}{mg/L}. Draw both sets of points. What would you think about the dye if you saw only the second set?
:::

::: exercise exr:ins-gain-or-time {level=2 kind=computation}
A signal uses only 40 of the 1024 steps of a converter. You can pay for one of two things: an amplifier with the factor 20, or a program that collects light twenty times as long in a detector that adds it up.

- *(a)* How many steps does the signal use in each case? How large is one step, as a share of the signal, before and after?
- *(b)* In the time of one reading 400 photons are caught. A count of $N$ trembles by about $\sqrt N$ (this is the subject of the next chapter). By how many percent does the signal tremble in each of the two cases?
- *(c)* What would you pay for? When would you choose the other one?
:::

::: exercise exr:ins-dying-detector {level=2 kind=data}
A laboratory reads the same grey glass each month, and a blank before it. The dark reading is taken away already.

| Month | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Blank in V | 0.800 | 0.741 | 0.683 | 0.622 | 0.560 |
| Grey glass in V | 0.400 | 0.371 | 0.341 | 0.311 | 0.280 |

- *(a)* Compute the absorbance of the glass for each month.
- *(b)* Which boxes can be ill? Which box is well, and how do you know?
- *(c)* The readings always tremble by \qty{0.002}{V}. What does the slow loss cost all the same?
- *(d)* A colleague saves time and uses the blank of month 1 all year. What absorbance does he write for the glass in month 5?
:::

::: exercise exr:ins-six-digits {level=2 kind=context}
An advert says: "Our new pocket meter shows SIX DIGITS, thanks to its converter with 24 bits. Six times more exact than the others!" You read one cup five times and get 0.412367, 0.409812, 0.414590, 0.411034 and 0.413275.

- *(a)* How many steps does the converter have?
- *(b)* Compute the mean and the standard deviation. How many of the six digits would you write?
- *(c)* What is wrong with the words "six times more exact"?
- *(d)* Write two questions to the seller that would tell you more than the number of digits.
:::

## Longer questions

::: exercise exr:ins-grey-ink {level=3 kind=derivation}
A field has black stripes and white stripes. The white ones take the share $w$ of the width. White paper sends back the light 1, and the ink sends back $k$.

- *(a)* Derive $s = w + (1 - w)k$, and test it for $w = 0$ and $w = 1$.
- *(b)* Somebody forgets the ink and takes $w$ for the share. Show that his error as a part of $w$ is $k(1-w)/w$. In which field is it largest? Compute it for $w = 1/8$ and $w = 3/4$ with $k = 0.05$.
- *(c)* The ink runs a little, so that each black stripe gets wider by the length $\delta$ on both sides. The stripes repeat after the length $p$. Derive the new share of white, and compute it for $w = 1/8$ and $w = 1/2$ with $\delta = \qty{0.05}{mm}$ and $p = \qty{4}{mm}$.
- *(d)* A printer that lets the ink run is a danger for the lab of this chapter. Which test with the finished picture would show it? Think of the fields 1/4 and 3/4.
:::

::: exercise exr:ins-photons-in-the-eye {level=3 kind=estimation}
You read this page on paper. How many photons of it come into one eye in each second? Take a well lit kitchen with \qty{500}{lx} [@wikipedialux2026], which means 500 lumens on each square metre. White light has at most about 300 lumens for each watt [@wikipedialuminousefficacy2026]. The page is 0.21 by \qty{0.297}{m} and gives back 80 percent. The hole of your eye is \qty{4}{mm} wide and \qty{0.40}{m} away.

- *(a)* Estimate the watts of light that leave the page.
- *(b)* What share of this light meets your eye? A flat white page sends the share $a/(\pi d^2)$ into a small hole of the area $a$ straight before it at the distance $d$.
- *(c)* Estimate the number of photons in each second. Take \qty{550}{nm} for all of them.
- *(d)* Compare this with the microwatt of @ex:ins-one-microwatt. Is your eye, when it reads, a detector for weak light?
:::

::: exercise exr:ins-between-two-steps {level=3 kind=derivation}
The true voltage lies between two steps of a converter, at the height $n + f$, with $f$ between 0 and 1. The converter always shows the whole number *below* the voltage that it gets.

- *(a)* The voltage does not tremble. What do 100 readings show, and what is their mean?
- *(b)* Now add a tremble before the converter: each reading gets a random addition, and all values between 0 and one step are equally likely. Show that the converter says $n + 1$ in the share $f$ of the readings and $n$ in the others.
- *(c)* What is the mean of thousands of readings? What has the tremble done?
- *(d)* Could one get the same by adding random numbers in the *program*, after the converter? Give a reason that uses the order of the boxes.
:::

::: exercise exr:ins-two-blanks-sea-water {level=3 kind=context}
A metal is measured in sea water. These are the readings:

| What is in the cup | Reading |
| --- | ---: |
| pure water | 0.002 |
| salt water made in the laboratory, without the metal | 0.011 |
| the sample of sea water | 0.019 |

A calibration with the metal in pure water has the slope 0.040 for each mg/L. A calibration in the salt water has the slope 0.034.

- *(a)* Compute the concentration with everything from pure water, and then with everything from salt water.
- *(b)* By what factor do the two answers differ? Which part of the difference comes from the blank, and which from the slope?
- *(c)* The salt for the salt water came out of a bag. What must you find out about it before you trust the reading 0.011?
- *(d)* Write the sentence about the blank that belongs in the report.
:::
