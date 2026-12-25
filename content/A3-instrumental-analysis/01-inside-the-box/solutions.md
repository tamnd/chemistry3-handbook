---
title: Solutions
---

## Check yourself

::: answer chk:five-boxes
1. The lamp that gets weaker is the source. The finger mark is on the cup, so it belongs to the sample. The wrong wavelength is the selector. Light from the window falls on the detector. The program that rounds to one decimal is the number.
2. The microphone is the detector. Both are transducers.
3. The source is a lamp at the camera. The sample is the plate. The selector is made of the lens and a filter for the colour of the lamp. The detector is the chip behind the lens. The number comes from a converter and a program that reads letters.
4. The selector. The balance cannot tell the push of the wind from a load. The person who shuts the windows does its work.
:::

::: answer chk:from-light-to-a-current
1. \qty{22}{nA}. The light gives $42 - 2 = \qty{40}{nA}$, half of it is 20, and the dark current of 2 stays.
2. The red one, by the factor $675/450 = 1.5$.
3. Nothing certain. It is caught or it is not. Only of a million photons can you say that half of them count.
4. It stands in the reading of the sample and in the reading of the blank, at the same wavelength, and the ratio removes it.
:::

::: answer chk:from-a-current-to-a-number
1. The stairs with 16 steps are 4 bits, those with 32 steps are 5 bits, and the line that looks smooth has 8 bits and 256 steps.
2. $\qty{2}{V}/4096 = \qty{0.49}{mV}$.
3. Not in this way. $1.90 \times 40 = 76$, far above the roof of \qty{2}{V}. First a steady \qty{1.90}{V} must be subtracted. Then the rest is 0 to \qty{0.05}{V}, and 40 times this is 0 to \qty{2}{V}.
4. How large is a step? And does it still show the same number when you change the sample a little?
:::

::: answer chk:is-twice-as-much-twice-the-number
1. The first five. The sixth lies a little below the line of the others, and the last two are on the roof.
2. Twice. The shares are 0.503 and 0.251.
3. Half of 0.92 is 0.46, and the reading was 0.71. The first reading was in the bend or on the roof. Dilute further, until half the concentration gives half the reading, and use only those readings.
4. How much does the reading tremble? And where is the roof? Ten times the slope with ten times the tremble is no gain.
:::

::: answer chk:if-it-were-not-there
1. Cup B, clear filtered juice without the reagent. Cup A is water with the reagent. The yellow colour of the juice is missing in it, so that the juice counts as a result. Cup C is cloudy juice without the reagent. It scatters light that the filtered sample does not scatter. A careful person reads one more cup: water with the reagent against water, since the reagent can have a colour of its own.
2. $(0.312 - 0.012)/(0.612 - 0.012) = 0.500$.
3. No. The empty reading is that of the bowl, without the sugar, at the same place on the plate.
4. What does the device show for water without the poison? A unit without a blank says nothing.
:::

## Problems

::: answer exr:ins-ph-meter
(a) Source: none of its own, the ions do the work. Sample: the liquid. Selector: the glass, which answers to hydrogen ions. Detector: the glass with the second electrode, which give a voltage. Number: converter and screen. (b) See below. (c) A selector. (d) One uses two liquids with a known pH.
:::

::: solution exr:ins-ph-meter
*(a)* The glass bulb stands in two boxes. It selects, because it answers to hydrogen ions much more than to other ions, and it turns their amount into a voltage [@wikipediaglasselectrode2026]. The box of the source has no part of the meter in it. The energy for the voltage comes from the ions themselves, inside and outside of the glass.

*(b)* For example: the hydrogen ions of the liquid sit down on the glass, this *becomes* a voltage between the two electrodes, the voltage *becomes* a count of steps, and a program turns the steps into a pH.

*(c)* The thermometer shows the heat of whatever touches it. The glass is choosy. So the pH meter has a selector, and nobody needs to separate the hydrogen ions first.

*(d)* A voltage across the glass has no natural zero, and there is no water "without hydrogen ions". One reads two buffers with a known pH and draws a line through them. The two buffers do the work of the blank *and* of the calibration line.
:::

::: answer exr:ins-photons-violet
(a) $2.0 \times 10^{12}$. (b) \qty{0.16}{\micro A}. (c) \qty{0.28}{\micro A}. (d) One photon gives one electron, whatever its energy.
:::

::: solution exr:ins-photons-violet
*(a)* One photon has $hc/\lambda = \qty{4.97e-19}{J}$, so $N = \qty{1.0e-6}{}/\qty{4.97e-19}{} = \qty{2.01e12}{}$ each second.

*(b)* $i = 0.50 \times \qty{2.01e12}{} \times \qty{1.602e-19}{} = \qty{1.6e-7}{A}$.

*(c)* The number of photons grows by $700/400 = 1.75$, and so does the current: \qty{0.28}{\micro A}.

*(d)* The energy of the *light* is the same in both cases, and it is \qty{1.0}{\micro W}. In violet light it comes in fewer and larger packets. The diode counts packets.
:::

::: answer exr:ins-steps-3v
(a) \qty{0.81}{mV}. (b) With 2 or 3. (c) The blank would become \qty{200}{V}. Subtract the voltage of the blank first.
:::

::: solution exr:ins-steps-3v
*(a)* $\qty{3.3}{V}/4096 = \qty{0.806}{mV}$.

*(b)* $2.0/0.806 = 2.5$. The meter sees a change of 2 or 3 steps. The result can be wrong by a fifth, and no program can repair it.

*(c)* An amplifier multiplies all that it gets. It must get only the *difference* between blank and sample. So the box needs a steady voltage of \qty{2.000}{V} that is subtracted before the amplifier. Then \qty{2.0}{mV} become \qty{200}{mV}, which are 248 steps.
:::

::: answer exr:ins-three-values
(a) 0.051, 0.216 and 0.527. (b) 4.2 and 2.4. (c) None of them. It would have 188.
:::

::: solution exr:ins-three-values
*(a)* For 64: $v = 64/255 = 0.251$, and $((0.251 + 0.055)/1.055)^{2.4} = 0.290^{2.4} = 0.051$. In the same way 0.216 and 0.527.

*(b)* $0.216/0.051 = 4.2$ and $0.527/0.216 = 2.4$. Equal steps of the value are neither equal steps nor equal factors of the light. It is a rule of its own.

*(c)* The value 192 comes near with 0.527, but half of the light is 188.
:::

::: answer exr:ins-three-samples
(a) 0.040 for each mg/L. (b) \qty{10}{mg/L}. (c) B is in the bend, near 29 or \qty{30}{mg/L}, and not sure. C is on the roof: more than about \qty{50}{mg/L}. (d) \qty{60}{mg/L}. (e) 29.5, too small by a factor of 2.
:::

::: solution exr:ins-three-samples
*(a)* The line goes from 0.02 for the blank to 0.42 at \qty{10}{mg/L}: $b_1 = 0.40/10 = 0.040$.

*(b)* $(0.42 - 0.02)/0.040 = \qty{10}{mg/L}$.

*(c)* The curve reaches 1.07 between 29 and \qty{30}{mg/L}. Here it is already less steep, so that a small error in the reading becomes a larger one in the concentration. At 1.20 the curve is flat. All concentrations above about \qty{50}{mg/L} give this reading, and the only honest sentence is "more than 50".

*(d)* $(0.26 - 0.02)/0.040 = \qty{6.0}{mg/L}$ in the diluted cup, and ten times as much in C, \qty{60}{mg/L}.

*(e)* $(1.20 - 0.02)/0.040 = 29.5$. He is wrong by a factor of 2, and nothing on the screen has warned him.
:::

::: answer exr:ins-unknown-box
(a) The selector is the place of the detector beside the cup. (b) Almost nothing. (c) Light flies off to the side. The reading grows at first, and with a lot of mud it falls again. (d) How cloudy a liquid is. The blank is filtered water in the same cup.
:::

::: solution exr:ins-unknown-box
@fig:ins-answer-open-box has the names of the boxes.

::: figure fig:ins-answer-open-box {fig=a3-01-answer-open-box width=0.95}
The instrument of @exr:ins-unknown-box with the names of its boxes.
:::

*(a)* Lamp: source. Cup: sample. Diode: detector. Converter and screen: number. Nothing in the picture is a filter. But the detector sees only light that has changed its direction. Light that goes straight on never reaches it. So *geometry* selects here.

*(b)* Clean water sends hardly any light to the side. The detector shows its dark reading and a little light from the walls of the cup.

*(c)* Each grain throws light to all sides, and some of it flies to the detector. With few grains, twice the mud gives twice the light. With a lot of mud the light cannot get deep into the cup, and the light that is thrown aside cannot get out. The reading goes over a hill. So *one* reading can belong to two amounts of mud. Dilute and read again!

*(d)* It measures how cloudy the water is. The blank is the same water after a good filter, in the same cup. Your drawing says where the light goes, the graph says how the number follows, and only both together show why a high amount can look like a low one.
:::

::: answer exr:ins-window-in-the-corner
(a) 1, 0.584 and 0.296. (b) 1.97 and 1.71. (c) The white field is on the roof. In truth it was near 1.17. (d) Less exposure.
:::

::: solution exr:ins-window-in-the-corner
*(a)* and *(b)* $0.584/0.296 = 1.97$ is near 2, as it should be. $1/0.584 = 1.71$ is not.

*(c)* The two darker fields agree with each other. The white one does not fit, and 255 is the largest value that the file has. So the white is cut off. From the half field it should be $2 \times 0.584 = 1.17$, which the file cannot show.

*(d)* She makes the picture darker, until the white field has a value of about 230. Repeating the picture ten times would not help. It would give 255 ten times.
:::

::: answer exr:ins-dark-left
(a) 0.301, 1.000 and 2.000. (b) 0.297, 0.963 and 1.703. (c) One would think that the line of the dye bends.
:::

::: solution exr:ins-dark-left
*(a)* The blank minus the dark is \qty{1.000}{V}, so the shares are 0.500, 0.100 and 0.010.

*(b)* The shares become $0.510/1.010 = 0.505$, 0.109 and 0.0198.

*(c)* The right points lie on a straight line through zero with the slope 0.100 for each mg/L. The others bend away from it, by 1, 4 and 15 percent. One would look for a reason in the chemistry of the dye. The reason was a shutter that nobody closed.
:::

::: answer exr:ins-gain-or-time
(a) 800 steps in both cases. One step is 2.5 percent of the signal before and 0.13 percent after. (b) 5 percent with the amplifier, 1.1 percent with the longer time. (c) The time, unless the sample changes.
:::

::: solution exr:ins-gain-or-time
*(a)* $40 \times 20 = 800$ either way, and $1/40 = 2.5$ percent, $1/800 = 0.13$ percent.

*(b)* The amplifier gets the signal of 400 photons. They tremble by $\sqrt{400} = 20$, or 5 percent, and an amplifier makes signal and tremble larger together. In twenty times the time there are 8000 photons, with a tremble of $\sqrt{8000} = 89$, or 1.1 percent.

*(c)* The stairs were *not* the largest trouble here, and only the longer time helps against the other one. If there were millions of photons, the light would be calm, and the amplifier would do. One takes the amplifier also when the sample changes or fades within seconds.
:::

::: answer exr:ins-dying-detector
(a) 0.301, 0.300, 0.302, 0.301 and 0.301. (b) Lamp or detector is ill, the glass is well. (c) The tremble grows from 0.25 to 0.36 percent of the blank. (d) 0.456.
:::

::: solution exr:ins-dying-detector
*(a)* The ratios are 0.500, 0.501, 0.499, 0.500 and 0.500.

*(b)* Blank and glass have lost the same share. The glass has not changed, for its ratio stays. The lamp may be weaker or the detector may catch fewer photons. The table cannot tell which one, because both readings go through both boxes. A second lamp in the same detector would tell.

*(c)* \qty{0.002}{V} is 0.25 percent of 0.800 and 0.36 percent of 0.560. The answer stays right, and it gets less sharp. One day the instrument will be too dull for the work, though its mean is still good.

*(d)* $-\log_{10}(0.280/0.800) = 0.456$, wrong by half. The slow loss does no harm to somebody who reads the blank each time.
:::

::: answer exr:ins-six-digits
(a) 16,777,216. (b) 0.4122 with 0.0019, so two digits are sure and a third can be written. (c) Digits are not a measure of the error. (d) For example: how much do ten readings scatter, and what does it show for the blank?
:::

::: solution exr:ins-six-digits
*(a)* $2^{24} = \qty{16777216}{}$, more than 7 powers of ten.

*(b)* The mean is 0.41222 and the standard deviation is 0.0019. The second digit is safe, the third trembles by 2. One writes 0.412 with the standard deviation 0.002. The last three digits on the screen are only steps.

*(c)* The converter is not the box that trembles most. A finer staircase under the same tremble changes nothing. And "exact" would have to mean "near to the truth", of which a screen knows nothing.

*(d)* How large is the standard deviation of ten readings of one cup? What does the meter show for a glass whose value is known from elsewhere? Up to which reading does it stay straight? These are three, and each of them is worth more than a digit.
:::

::: hint exr:ins-grey-ink
Cut a piece of the field that is one repeat wide, and add up the light from its two parts. For *(d)*: what happens to the sum of the shares of the fields 1/4 and 3/4 when the ink runs?
:::

::: answer exr:ins-grey-ink
(b) Largest in the field with the least white: 35 percent for 1/8 and 1.7 percent for 3/4. (c) $w - 2\delta/p$, so 0.100 and 0.475. (d) The light of the fields 1/4 and 3/4 together falls from $1 + k$ to about 0.05 less, and the points no longer lie on one smooth curve with the white field.
:::

::: solution exr:ins-grey-ink
*(a)* A piece of the width 1 has $w$ of paper, which sends $w \times 1$, and $1 - w$ of ink, which sends $(1 - w)k$. For $w = 1$ the sum is 1 and for $w = 0$ it is $k$, as it should be.

*(b)* $(s - w)/w = (1 - w)k/w$. For $w = 1/8$ this is $7 \times 0.05 = 0.35$. For $w = 3/4$ it is $0.05/3 = 0.017$. The dark fields need the correction, and the bright ones hardly feel it.

*(c)* Each repeat has one white stripe with two edges, and it loses $\delta$ at each of them. The width of white falls from $wp$ to $wp - 2\delta$, and the share to $w' = w - 2\delta/p$. With $2\delta/p = 0.10/4 = 0.025$ one gets $0.125 - 0.025 = 0.100$ and 0.475. The *same* length takes a fifth of the thinnest white and a twentieth of the half.

*(d)* The fields 1/4 and 3/4 together send $\frac14 + \frac34 k + \frac34 + \frac14 k = 1 + k$ when the ink stays in its place. When it runs, each of them loses 0.025 of white, and the sum falls by about 0.05. All striped fields become darker by the same share 0.025, but the white field and the black one do not, since they have no edges. If you draw the curve with the shares from the ruler, the striped fields lie a little too low, and near white there is a jump. A second card with stripes twice as wide would settle it. Its loss is only half as large, so the same field would look brighter there.
:::

::: hint exr:ins-photons-in-the-eye
Go in three steps: lumens on the page, watts from the page, share into the eye. You need the area of the hole of the eye in square metres.
:::

::: answer exr:ins-photons-in-the-eye
(a) About \qty{0.08}{W}. (b) About 1 part in 40,000. (c) About $6 \times 10^{12}$. (d) It is about \qty{2}{\micro W}: no.
:::

::: solution exr:ins-photons-in-the-eye
*(a)* The page has \qty{0.062}{m^2} and gets $500 \times 0.062 = 31$ lumens. It gives back 25 of them, and $25/300 = \qty{0.083}{W}$.

*(b)* The hole has the area $\pi (\qty{2e-3}{m})^2 = \qty{1.26e-5}{m^2}$. The share is $\qty{1.26e-5}{}/(\pi \times 0.40^2) = \qty{2.5e-5}{}$.

*(c)* $0.083 \times \qty{2.5e-5}{} = \qty{2.1e-6}{W}$. A photon with \qty{550}{nm} has \qty{3.6e-19}{J}, so there are about \qty{5.8e12}{} each second.

*(d)* This is two of our microwatts. So reading is no work for a detector of weak light, and there is much to spare. In a room with a thousandth of the light one still gets thousands of millions of photons each second, and one still finds the door. The number 300 lumens for each watt is an upper value for white light. With a real lamp each watt of light gives less, so there are more photons. A factor of 3 does not matter here.
:::

::: hint exr:ins-between-two-steps
Draw the piece between the step $n$ and the step $n + 2$ as a line. Where does the voltage with its addition lie, and which part of this length lies above the step $n + 1$?
:::

::: answer exr:ins-between-two-steps
(a) Always $n$, and the mean is $n$. (c) $n + f$. (d) No.
:::

::: solution exr:ins-between-two-steps
*(a)* The voltage is always the same and lies above step $n$ and below step $n + 1$. All readings are $n$, and the mean is wrong by $f$. A hundred readings do not help.

*(b)* The addition $u$ lies between 0 and 1 with equal chances. The voltage with its addition is $n + f + u$. The converter says $n + 1$ when $f + u \ge 1$, that is when $u \ge 1 - f$. The piece from $1 - f$ to 1 has the length $f$, so this happens in the share $f$ of all readings. In the others the converter says $n$.

*(c)* The mean is $(1 - f)\,n + f\,(n + 1) = n + f$, the true value. *The tremble has carried the knowledge across the step.* Now many readings help, and without the tremble they did not. Instruments use this on purpose [@wikipediaadc2026]. It does not make a wrong converter right. If the steps stand at the wrong height, they still do.

*(d)* After the converter all readings are $n$, and $f$ is gone. What is lost in one box cannot be found in a later one. Random numbers in the program would only add noise.
:::

::: hint exr:ins-two-blanks-sea-water
There are two choices, the blank and the slope. Change one of them at a time, and you get four answers.
:::

::: answer exr:ins-two-blanks-sea-water
(a) 0.43 and \qty{0.24}{mg/L}. (b) 1.8. The blank makes a factor of 2.1, and the slope makes one of 1.2 the other way. (c) Whether the salt has the metal in it.
:::

::: solution exr:ins-two-blanks-sea-water
*(a)* Pure water: $(0.019 - 0.002)/0.040 = \qty{0.43}{mg/L}$. Salt water: $(0.019 - 0.011)/0.034 = \qty{0.24}{mg/L}$.

*(b)* The factor is 1.8. With the right blank and the wrong slope one gets $0.008/0.040 = 0.20$. So the blank takes the answer from 0.43 down to 0.20, a factor of 2.1. The slope brings it from 0.20 up to 0.24, a factor of 1.2. The two errors work against each other and hide a part of one another. This is no comfort.

*(c)* The salt may bring a trace of the metal with it. Then a part of the 0.011 is not caused by the salt but by the metal, and one subtracts too much. One reads the salt water at a second wavelength, or cleans it, or asks for a salt with a known content.

*(d)* For example: "The blank was salt water made from ... with the same steps as the sample; it read 0.011 against 0.002 for pure water." With this sentence somebody else can decide how far to trust the \qty{0.24}{mg/L}.
:::
