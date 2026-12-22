---
title: Solutions
---

## Check yourself

::: answer chk:count-the-ways
1. Ten. In the row for five places the numbers are 1, 5, 10, 10, 5 and 1, and three heavy atoms are the fourth of them. The formula gives $5 \times 4 \times 3/(3 \times 2 \times 1) = 60/6 = 10$. Three heavy atoms leave two light ones, so it must be the same number as for two heavy atoms.
2. The chances of one way are $3\times3\times3 = 27$, $3\times3\times1 = 9$, 3 and 1 of 64. The ways are 1, 3, 3 and 1. The lines have 27, 27, 9 and 1 of 64. The first two are equally high: three times as many ways, each a third as likely.
3. $6.5/1.07 = 6.1$, so six. The formula $\ce{C6H6}$ would add less than 0.1 % for its hydrogen, and this changes nothing.
4. Right: at a *given* place a ¹³C is rare, about 1 in 94. Wrong: the molecule has 100 such places. The share of the molecules with none is $0.9894^{100} = 0.34$, and about two of three molecules have at least one.
5. Six ways of filling the four places give this mass, and no other mass has so many.
:::

::: answer chk:mean-and-spread
1. $400 \times 0.4935 = 197$. The spread is $\sqrt{400 \times 0.4935 \times 0.5065} = 10.0$. Do not take $\sqrt{197} = 14$ here, because $p$ is not small.
2. The number is $900 \pm 30$, so you know it to 3.3 %. For 1 % the root must be a hundredth of the count, and this needs 10,000 drops. At the same rate it takes 11 minutes.
3. "You did not throw these." The spread of 100 coins is 5, and his numbers stray by less than 1. The chance that ten throws all fall between 49 and 51 is about one in two million. Data can be too good.
4. The root of 31 is 5.6, so 42 is two spreads above the mean. By @eq:cha-poisson a minute with 42 or more comes once in 29 minutes. On a long tape it would be strange if it never came.
5. $4.4\times10^{-15} \times 10^{-7} \times \const[4]{N_A} = 265$ ions, and $\sigma = 16$. The share is 6 %, against 19 % in the small cell.
:::

::: answer chk:big-numbers
1. $\sigma = \sqrt{10^6}/2 = 500$ heads. That is 0.05 % of the million throws.
2. $1/\sqrt{\bar k} = 10^{-4}$ needs $\bar k = 10^8$, a hundred million ions.
3. The volume is $100/(2.43\times10^{25}\ \mathrm{m^{-3}}) = 4.1\times10^{-24}\ \mathrm{m^3}$, and the edge is its cube root, 16 nm. The pressure strays by $1/\sqrt{100} = 10\,\%$.
4. The new throws bring 500, so 1,020 of 2,000, or 51 %. He knows that the share goes to one half, and he thinks that the number must do so too.
5. $50\ln 50 - 50 = 145.60$. The error is 2.88, a little less than the 3.22 at 100. As a share it is 1.9 %, twice as large as the 0.9 % at 100.
:::

::: answer chk:sharing-energy
1. A row of three dots and two bars has $5!/(2!\,3!) = 10$ ways. If the first place is empty, the other two share three packets in 4 ways. The chance is 40 %.
2. Nothing is special. The place had luck, and the next passes do not know of it. Later it is an average place: empty in half of the looks, with one packet in a quarter of them.
3. $1/x^3 = 8$ times as many. The share with three or more is $x^3$, also one eighth.
4. By 1.69, since $\frac{\qty{40000}{J/mol}}{R}\left(\frac{1}{\qty{298.15}{K}} - \frac{1}{\qty{308.15}{K}}\right) = 0.524$ and $\mathrm{e}^{0.524} = 1.69$. For 80 kJ/mol the exponent is twice as large, and the factor is the square of the first one, 2.85.
5. A magnet of twice the field, 18.8 T, doubles the distance of the levels. Half the temperature, 149 K, does the same for the ratio $E/(k_\mathrm{B}T)$.
:::

::: answer chk:many-small-steps
1. $\sigma = 10$. For 200 heads the chance is $1/(10\sqrt{2\pi}) = 4.0\,\%$. For 220 the factor is $\mathrm{e}^{-20^2/200} = \mathrm{e}^{-2} = 0.135$, which gives 0.54 %.
2. Twice the width needs four times the time, 4 days. Ten times the width needs 100 days.
3. The distance is $0.1\,N$ and $\sigma$ is $0.5\sqrt N$. From $0.1\,N = 6 \times 0.5\sqrt N$ follows $\sqrt N = 30$ and $N = 900$.
4. No click: exactly $\mathrm{e}^{-2} = 13.5\,\%$, and by the bell $\mathrm{e}^{-1}/\sqrt{4\pi} = 10.4\,\%$. Eight clicks: exactly 0.086 %, and by the bell 0.0035 %. Far out the bell is wrong by a factor of 25.
5. The start is more likely than any other *single* place. But there are many other places. After 100 steps 92 % of the walkers are somewhere else.
:::

## Problems

::: answer exr:cha-ten-bases
1. 1,048,576; 2. 153,090; 3. 14.6 %.
:::

::: solution exr:cha-ten-bases
1. Each place has four choices, so there are $4^{10} = 1{,}048{,}576$ rows. That is $2^{20}$, the same number as for the twenty coins.
2. The four G can sit on $\binom{10}{4} = 210$ sets of places. Each of the other six places has three choices, which makes $3^6 = 729$. The product is 153,090.
3. $153{,}090/1{,}048{,}576 = 14.6\,\%$. You get the same from @eq:cha-binomial with $p = \tfrac14$. The mean is 2.5, so four is a little more than one $\sigma$ above it.
:::

::: answer exr:cha-propane
1. 56 for both; 2. four, with 70 ways; 3. six ways and two ways.
:::

::: solution exr:cha-propane
1. $\binom83 = \frac{8 \times 7 \times 6}{3 \times 2 \times 1} = 56$. Five D leave three H, and to place the three H is the same task. So it is 56 again.
2. The row of the triangle for eight places is 1, 8, 28, 56, 70, 56, 28, 8, 1. Its middle belongs to four D.
3. The molecule is a chain $\ce{CH3-CH2-CH3}$. Six places are at the ends, and two are in the middle. You can turn the molecule and swap its ends, so the six ways at the ends give one substance, and the two in the middle give the other. We counted ways, and not substances. If each of the eight places gets the D with the same chance, there is three times as much of the first substance as of the second.
:::

::: answer exr:cha-bromoform
1. Four lines, at 250, 252, 254 and 256, with 13.0, 38.0, 37.0 and 12.0 %. 2. Three ways, and you cannot tell them apart.
:::

::: solution exr:cha-bromoform
1. The lightest molecule has the mass number $12 + 1 + 3 \times 79 = 250$, and each ⁸¹Br adds 2. With $p = 0.4935$ the chances are $0.5065^3 = 0.130$, then $3 \times 0.5065^2 \times 0.4935 = 0.380$, then $3 \times 0.5065 \times 0.4935^2 = 0.370$, and $0.4935^3 = 0.120$.
2. The line at 252 has one ⁸¹Br, and it can sit on the first, the second or the third place. Draw the carbon atom, the H on top and the three Br below. A third of a turn about the axis from C to H takes one drawing into the next. So it is one kind of molecule, with three ways to be made. The line is high because of the three ways.
:::

::: answer exr:cha-draw-four
Bars of 5, 20, 30, 20 and 5 throws. The mean is 2 and $\sigma$ is 1. The dots miss by about 2, 4, 4, 4 and 2.
:::

::: solution exr:cha-draw-four
The ways are 1, 4, 6, 4 and 1, together 16, and $80/16 = 5$. The spread is $\sqrt{4 \times \tfrac12 \times \tfrac12} = 1$, so the band goes from 1 to 3 heads. Each bar is a count of throws and strays itself. For the middle bar this is $\sqrt{80 \times \tfrac{6}{16} \times \tfrac{10}{16}} = 4.3$, for its neighbours 3.9, and for the outer ones 2.2. If all your dots sit exactly on the bars, somebody has helped them. The shape is that of the $\ce{CBr4}$ molecules in @fig:cha-ways.
:::

::: answer exr:cha-which-made-up
Chart (b). Its spread is 1.1, and it must be near 2.24.
:::

::: solution exr:cha-which-made-up
Compute the spread. The mean of (b) is $10.0$, and the mean of the squared distances is $(5 \times 4 + 12 + 11 + 5 \times 4)/50 = 1.26$, so the spread is 1.1. The coins must give $\sqrt5 = 2.24$. Charts (a) and (c) have 2.5 and 2.1. A shorter way: from 8 to 12 heads come in 73.7 % of the throws. That all 50 throws fall there has the chance $0.737^{50}$, about 1 in 4 million.

Did you suspect (c), because of the hole at 9 heads and the lonely throw with 17? Such holes are normal with 50 throws. Three heads or fewer, or 17 or more, turn up in one of eight series of this length. Invented lists are too smooth, and nobody dares to write down a 17.
:::

::: answer exr:cha-decays
1. $100 \pm 10$; 2. it is 3 $\sigma$ off, look again; 3. 100 seconds, and it does not matter.
:::

::: solution exr:cha-decays
1. $\bar k = 2\times10^6 \times 5\times10^{-5} = 100$, and $\sigma = \sqrt{100} = 10$. In 96 % of the seconds the count is from 80 to 120.
2. 131 is 3.1 $\sigma$ above the mean. In some six hundred seconds there will be one like this or higher. If it was the only second that you counted, count again before you believe in anything.
3. A count of 10,000 has a spread of 100, which is 1 %. It takes 100 seconds. In this time $100 \times 5\times10^{-5} = 0.5\,\%$ of the atoms decay. The mean rate over the 100 seconds is 0.25 % below the first one, and this is small beside 1 %.
:::

::: answer exr:cha-exact-pressure
For the bottle the pressure strays by one part in $8\times10^{11}$. The pore has 1.6 molecules on average and is empty 21 % of the time.
:::

::: solution exr:cha-exact-pressure
A mole has $6\times10^{23}$ molecules, and their number in a given volume strays by $1/\sqrt{6\times10^{23}} = 1.3\times10^{-12}$. No gauge has twelve digits. For the bottle the sentence is as good as true.

The pore has the volume $(4\times10^{-9}\ \mathrm{m})^3 = 6.4\times10^{-26}\ \mathrm{m^3}$, so $\bar k = 1.56$. By @eq:cha-poisson it is empty with the chance $\mathrm{e}^{-1.56} = 0.21$. One moment there is no pressure in it, and the next moment there is twice the usual one. What stays useful is the *mean* over a long time or over many pores. A real pore has walls that hold molecules, so its mean can be another one.
:::

::: answer exr:cha-two-halogens
1. (a) has two Cl, (b) two Br, (c) one of each. 2. 146, 234 and 190. 3. Four with ³⁵Cl⁷⁹Br, four with ³⁵Cl⁸¹Br, one with ³⁷Cl⁷⁹Br and one with ³⁷Cl⁸¹Br.
:::

::: solution exr:cha-two-halogens
1. Two bromine atoms behave like two fair coins: 1 to 2 to 1, and this is (b). Heavy chlorine is rarer, so two of them are rare and give a small last line, as in (a). The third one lies between. Check (a): $0.758^2 = 0.575$, $2 \times 0.758 \times 0.242 = 0.367$ and $0.242^2 = 0.059$. Divided by the first they are 100, 64 and 10.
2. The ring has $6 \times 12 + 4 = 76$. With $2 \times 35$ it is 146, with $2 \times 79$ it is 234, and with $35 + 79$ it is 190.
3. The chances are $0.758 \times 0.5065 = 0.384$ for ³⁵Cl⁷⁹Br, $0.758 \times 0.4935 = 0.374$ for ³⁵Cl⁸¹Br, $0.242 \times 0.5065 = 0.123$ for ³⁷Cl⁷⁹Br and $0.242 \times 0.4935 = 0.119$ for ³⁷Cl⁸¹Br. In ten molecules this is 4, 4, 1 and 1. The middle line has two kinds of molecule, and ³⁷Cl⁷⁹Br makes only a quarter of it.
:::

::: answer exr:cha-all-left
About once a second. For once a year 55 molecules are enough, and for once in the age of the universe 88.
:::

::: solution exr:cha-all-left
The chance is $(\tfrac12)^{30} = 9.3\times10^{-10}$. With $10^9$ new pictures in a second it happens about once in each second.

A year has $3.2\times10^7$ s, so $3.2\times10^{16}$ pictures. The chance must be one in this number, and $N = \log_2(3.2\times10^{16}) = 54.8$. For $4\times10^{26}$ pictures $N = 88.4$. So the step from "all the time" to "never" takes some 60 molecules. A bubble that you cannot see has millions of them. And if the mixing were a thousand times faster, only 10 molecules more would make up for it.
:::

::: answer exr:cha-two-counts
1. 20 and 20.5; the difference strays by 29. 2. Nothing is shown. 3. About 18 times as long, three hours each.
:::

::: solution exr:cha-two-counts
1. $\sqrt{400} = 20$ and $\sqrt{420} = 20.5$. The squares are 400 and 420, and their sum is 820. So the difference is $20 \pm 28.6$.
2. The difference is only 0.7 of its own spread. Two measurements *without* any sample differ by 20 or more nearly every second time. The sample may be active, and it may not. The measurement does not say.
3. Let the first count be $k$. The second is $1.05\,k$, and the difference $0.05\,k$ has the spread $\sqrt{2.05\,k}$. From $0.05\,k = 3\sqrt{2.05\,k}$ follows $k = 9 \times 2.05/0.0025 = 7380$. That is 18.5 times 400, so each measurement needs 185 minutes.
:::

::: answer exr:cha-two-boxes
1. Mean 4 and spread 1.6. 2. 0.77 %, 24 % and 11 %. 3. In (b); it is the most common one, but it is seen only a quarter of the time.
:::

::: solution exr:cha-two-boxes
1. A molecule is in the small box with the chance $p = \tfrac13$. So the mean is $12/3 = 4$, and $\sigma = \sqrt{12 \times \tfrac13 \times \tfrac23} = 1.63$.
2. By @eq:cha-binomial: (a) $(\tfrac23)^{12} = 0.0077$; (b) $\binom{12}{4}(\tfrac13)^4(\tfrac23)^8 = 495 \times 0.012346 \times 0.039018 = 0.238$; (c) $\binom{12}{6}(\tfrac13)^6(\tfrac23)^6 = 924 \times 0.00137 \times 0.0878 = 0.111$.
3. The pressures are equal when the numbers are in the ratio of the volumes, 8 to 4. Three of four looks find something else. Equal numbers, as in (c), would mean twice the pressure in the small box. With a mole of molecules the picture would *always* look like 2 to 1, to eleven digits.
:::

::: answer exr:cha-pays-back
The next minute has 10 on average, not less. After ten more minutes the mean of all 13 is about 10.9. Three minutes with 42 or more come once in 45 trials. The counter or the source may have changed.
:::

::: solution exr:cha-pays-back
The source does not know that it is ahead. For the next ten minutes you expect 100 clicks, and $(42 + 100)/13 = 10.9$. After a hundred more it is $1042/103 = 10.1$. The excess of 12 stays, and it drowns.

In three minutes you expect 30, and 42 is $12/\sqrt{30} = 2.2$ spreads above. Adding up @eq:cha-poisson from 42 on gives 2.2 %. So the student should also ask whether the mean *is* still 10. Has somebody put a sample next to the counter? If the next three minutes show about 42 again, chance is a poor explanation.
:::

::: answer exr:cha-two-levels
1. 0.018 and 0.135. 2. The square root. 3. At 1735 K; no. 4. The factor of two is in the exponent.
:::

::: solution exr:cha-two-levels
1. At 300 K $RT$ is 2.494 kJ/mol, and $\mathrm{e}^{-10/2.494} = \mathrm{e}^{-4.01} = 0.018$. At 600 K it is $\mathrm{e}^{-2.005} = 0.135$.
2. $\sqrt{0.0182} = 0.135$. Twice the temperature halves the exponent, and half the exponent is the square root.
3. $E/(RT) = \ln 2$ gives $T = 10{,}000/(8.314 \times 0.6931) = \qty{1735}{K}$. The ratio comes closer and closer to one when it gets hotter, and it never passes it.
4. The number of molecules in the upper shape is not in proportion to $T$. From 300 K to 600 K it grows from 1.8 % to 11.9 % of all, by a factor of nearly seven.
:::

::: answer exr:cha-class-titres
1. About 20. 2. By 4. 3. About one. 4. It is six spreads off, so look for a cause.
:::

::: solution exr:cha-class-titres
1. The top of the bell is $1/(\sigma\sqrt{2\pi}) = 1/(0.10 \times 2.507) = 3.99$ for each mL. Times 0.05 mL this is 0.199, so 20 of 100. The figure has 24.
2. The number in one bar is a count too: $\sqrt{100 \times 0.2 \times 0.8} = 4$. So the 24 of the figure are one spread off, and 14 would be no surprise either.
3. The bars at 24.55, 24.60 and 24.65 lie 2.5, 3 and 3.5 $\sigma$ from the mean. The top has 19.9 %. The factors are $\mathrm{e}^{-2.5^2/2} = 0.044$, 0.011 and 0.002, and so the bars have 0.88, 0.22 and 0.04 %. Together this is one student. This class has none, apart from the red one.
4. The bell gives about 1 in $10^9$ for a value six spreads away. Do not trust this number itself, since the bell is poor so far out. But the message is clear: this value has a cause of its own, such as a misread burette. It also counts for much: with it the spread of the class is 0.11 mL and not 0.10. Ask the student and look at the notes. Write down what you did with the value and why.
:::

::: answer exr:cha-three-on-four
1. 20 ways: 4, 12 and 4. 2. 50, 30, 15 and 5 %. 3. 57, 24.5, 10.5 and 4.5 %. 4. 4, 6, 6 and 4.
:::

::: hint exr:cha-three-on-four
How many bars separate four places? For part 2 give the first place its packets and count what the other three can do with the rest. In part 4 two places can share $n$ packets in $n + 1$ ways.
:::

::: solution exr:cha-three-on-four
1. Three dots and three bars make $\frac{6!}{3!\,3!} = 20$ rows. All three on one place: 4 ways. Two on one and one on another: $4 \times 3 = 12$. One on each of three places: 4, since one place stays empty. The sum is 20.
2. If the first place has $j$ packets, three places share the other $3 - j$. The ways are 10, 6, 3 and 1, so the chances are 50, 30, 15 and 5 %.
3. $x = 0.75/1.75 = 0.429$. The chances are 57, 24.5, 10.5 and 4.5 %, and 3 % have four or more. The small crowd has fewer empty places, and it has none with four. A large store always has a fourth packet to give, and here there are only three.
4. A half with $n$ packets has $n + 1$ ways, and the other one has $3 - n + 1$. The products are $1 \times 4$, $2 \times 3$, $3 \times 2$ and $4 \times 1$. So the even sharings, 1 to 2 and 2 to 1, have 12 ways of 20, and all in one half has only 8. With more packets and places the even sharing wins by far. That is why heat goes from hot to cold until both are equally warm, and why you never see it go back.
:::

::: answer exr:cha-binomial-to-poisson
1. 0.0155 and 0.0180, against 0.0183. 2. See the solution. 3. 800 places. 4. Their places were atoms.
:::

::: hint exr:cha-binomial-to-poisson
Write $(1-p)^N$ as $\mathrm{e}^{N\ln(1-p)}$. At the end use $\mathrm{e}^{-u} \approx 1 - u$ for a small $u$.
:::

::: solution exr:cha-binomial-to-poisson
1. $0.92^{50} = 0.0155$, $0.992^{500} = 0.0180$, and $\mathrm{e}^{-4} = 0.0183$. The first is 16 % too small and the second 1.6 %.
2. With $p = \bar k/N$ is $N\ln(1-p) \approx -Np - Np^2/2 = -\bar k - \bar k^{\,2}/(2N)$. So $(1-p)^N = \mathrm{e}^{-\bar k}\,\mathrm{e}^{-\bar k^{2}/(2N)}$, and the second factor is about $1 - \bar k^{\,2}/(2N)$. For 50 places this is $16/100 = 16\,\%$, and for 500 it is 1.6 %, as found.
3. $16/(2N) = 0.01$ gives $N = 800$. Check: $0.995^{800}/\mathrm{e}^{-4} = 0.990$.
4. Each polonium atom is a place. Their source had many millions, so the error is below one part in a million.
:::

::: answer exr:cha-m-plus-one
1. From 94 and from 188. 2. The hill moves to the right and gets wider and rounder. 3. 0.5 %; also the mean, or the highest line.
:::

::: hint exr:cha-m-plus-one
Use the ratio of two neighbours in @der:cha-rare before anything is left out. For the last part, what is the chance that 500 places are all light?
:::

::: solution exr:cha-m-plus-one
1. By @eq:cha-carbon the ratio of M+1 to M is $N \times 0.010714$. It is one at $N = 93.3$, so M+1 wins from 94 on. The next ratio is $\frac{N-1}{2} \times 0.010714$, and it is one at $N = 187.7$, so from 188 on. Other elements add their own part to both lines.
2. The centre is at $0.0106\,N$, and the width grows as its root. At 50 atoms the bars have the shape of rare events. At 500, with a mean of 5.3, they begin to look like a bell, but they still lean.
3. $0.9894^{500} = 0.49\,\%$. Only one molecule in 200 has the mass that the program names. The mean mass is what a balance feels. In the spectrum the highest line belongs to five atoms of ¹³C, and even this one has only 17.5 % of the molecules. (The mean number is 5.3.)
:::

::: answer exr:cha-one-ion
1. $1.7\times10^{-17}$ L, 255 nm, 90 cubes. 2. 37, 37 and 26 %. 3. Yes. 4. See the solution. 5. $5.3\times10^{-17}$ L.
:::

::: hint exr:cha-one-ion
For the last question but one, think about what a pH meter does, and for how long. What would an enzyme in the cube notice?
:::

::: solution exr:cha-one-ion
1. $1/(10^{-7}\ \mathrm{mol/L} \times \const[4]{N_A}) = 1.66\times10^{-17}\ \mathrm{L} = 1.66\times10^{-20}\ \mathrm{m^3}$. The cube root is $2.55\times10^{-7}$ m, or 255 nm. The cell of 1.5 fL holds $1.5\times10^{-15}/1.66\times10^{-17} = 90$ such cubes.
2. $\mathrm{e}^{-1} = 0.37$ for none, the same for one, and $1 - 2 \times 0.368 = 0.26$ for two or more.
3. The 24 looks have 8 empty cubes, 7 with one ion and 9 with two or three. You expect 8.8, 8.8 and 6.3, each give or take 2.4 or less. So they agree. The mean is $28/24 = 1.17$, and it should be $1.0 \pm 0.2$.
4. The formula needs a concentration, and a single look does not give one. No meter could follow it either: the ions are caught and set free all the time, and a reading is a mean over a long time or over many cubes. "pH 7" says that this mean is one ion for each cube. For an enzyme it says how often an ion comes by. (In pure water the ions come and go in pairs, so the chances are a little different. In a buffer they fit better.)
5. $10^{-7.5}$ is smaller by a factor of 3.16, so the volume is larger by this factor: $5.3\times10^{-17}$ L.
:::
