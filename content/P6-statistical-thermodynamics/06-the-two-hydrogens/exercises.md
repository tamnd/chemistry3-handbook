---
title: Problems
---

Light hydrogen has $\theta_\mathrm{r} = 85.35$ K, and heavy hydrogen $\ce{D2}$ has 43.03 K. The constants of nature are in the front of the volume. All energies are counted from the level $J = 0$. The hydrogen in these problems exists on paper only.

::: exercise exr:oph-para-cold {level=1 kind=computation}
Hydrogen has rested for a long time at 30 K.

*(a)* Compute the terms of $J = 0$ and $J = 1$, with the weights of the spins.

*(b)* What is the share of para hydrogen? The table of 1948 has 97.021 % [@woolley1948].

*(c)* How large is the term of $J = 2$? Was it right to leave it out?

*(d)* At which temperature are there as many ortho as para molecules? Use the same two terms. The full sums say 77.9 K.
:::

::: exercise exr:oph-nine-states {level=1 kind=computation}
**Count it first.** A deuteron can stand in three ways: up, across and down. Write them as U, A and D.

*(a)* Write down all states of two marked deuterons.

*(b)* Which of them do not change when you exchange the two? Put the others into pairs.

*(c)* From each pair you can make one function that keeps its sign and one that changes it. How many of each kind do you have in all?

*(d)* Now take nuclei with four ways to stand. Count again without writing the whole list, and compare with @eq:oph-weights.
:::

::: exercise exr:oph-allowed {level=1 kind=context views=true}
Here are six molecules. Which of them exist, and which are forbidden by the sign?

| Molecule | spins of the nuclei | $J$ |
| ------------- | -------------------- | ---: |
| $\ce{H2}$ | cancel | 2 |
| $\ce{H2}$ | go together | 2 |
| $\ce{H2}$ | cancel | 1 |
| $\ce{D2}$ | one of the six states that keep their sign | 0 |
| $\ce{D2}$ | one of the three states that change it | 0 |
| $\ce{HD}$ | any | 1 |

*(a)* Decide for each of the six, with the sign of the turning and the sign of the spins.

*(b)* Draw the two ladders of $\ce{D2}$ up to $J = 3$. Write the number of states with the spins beside each level.

*(c)* A sample of $\ce{H2}$ is cooled to nearly 0 K, fast. Mark in a drawing of its two ladders where the molecules sit.
:::

::: exercise exr:oph-one-kilogram {level=1 kind=computation}
One kilogram of fresh liquid hydrogen, three quarters of it ortho. A mole has 2.016 g.

*(a)* How many moles is this?

*(b)* How much heat is set free when all of it has become para?

*(c)* How much heat would it take to boil the whole kilogram? One mole takes 903 J [@woolley1948].

*(d)* Suppose that the hydrogen had become para *before* it was made liquid. How much heat would still come out? At 20.4 K the share of ortho after a long rest is 0.21 %.
:::

::: exercise exr:oph-ortho-by-hand {level=2 kind=computation}
The heat of ortho hydrogen at 100 K, as in @ex:oph-by-hand.

*(a)* How high is the step from $J = 1$ to $J = 3$, in kelvins and in units of $kT$?

*(b)* Compute the terms of the two levels and the share of $J = 3$.

*(c)* Find the heat in units of $R$.

*(d)* The authors of 1948 have 0.036 $R$ and we have 0.033 $R$. A true molecule gets longer when it turns fast. In which direction does this move the level $J = 3$, and does it explain the difference?
:::

::: exercise exr:oph-read-the-share {level=2 kind=data}
Somebody has a sample of hydrogen that does not change during a measurement. Its turning takes 0.39 $R$ at 100 K and 0.84 $R$ at 150 K. (We made these two numbers up.)

*(a)* Find the share of para hydrogen from each of the two. The heats of the pure kinds are in @ex:oph-three-curves.

*(b)* Do the two agree? At which temperature did the sample rest before it was measured?

*(c)* At which of the temperatures 100, 150, 200 and 298 K can one read the share best? Which would be a bad choice?

*(d)* At 150 K the whole $C_p$ is about $3.3\,R$. How exactly must one measure it, to know the share of para to one percent of all molecules?
:::

::: exercise exr:oph-rest-and-warm {level=2 kind=context}
Hydrogen gas has rested at 77.36 K beside a surface with unpaired electrons, until half of it was para (50.4 %). Then it flows away from the surface and is warmed fast to 298.15 K.

*(a)* What share of para does it have when it arrives in the warm?

*(b)* Compute the heat of its turning there, in units of $R$. By how much does it differ from normal hydrogen?

*(c)* At 298.15 K the turning energy of para hydrogen is 2200.6 J/mol in the mean, and that of ortho hydrogen 2274.2 J/mol. How much energy does this gas lack, compared with normal hydrogen?

*(d)* Now it meets such a surface again, in a vessel that lets no heat in. Does it get warmer or colder, and by how much? Its $C_V$ is 20.6 J/(K mol).
:::

::: exercise exr:oph-two-tanks {level=2 kind=context views=true}
Two tanks of hydrogen stand for years, one at 298 K and one at 77 K. Both have such a surface inside, so the gas could follow. Then a little gas of each is taken out and measured fast at many temperatures.

*(a)* Draw a hundred molecules for each tank, with open marks for para and filled marks for ortho.

*(b)* @fig:oph-half-para has the two curves of the heat. Which one belongs to which tank? Give two reasons.

*(c)* Both curves come close to one $R$ at the warm end. Why must they?

*(d)* One of the two gases is a better cooling gas between 80 and 200 K, if you count the heat that one mole takes with it. Which one? How much more heat does it take on the way from 100 to 200 K? Read it from the figure.
:::

::: figure fig:oph-half-para {fig=p6-06-problem-half-para width=1}
The heat of the turning of two gases that do not change during the measurement. One rested at 298 K and the other one at 77 K.
:::

::: exercise exr:oph-follow {level=2 kind=derivation}
What does a gas take that follows? Let $p$ be the share of para, and $U_\mathrm{para}$ and $U_\mathrm{ortho}$ the mean energies of the two ladders for one mole.

*(a)* Write the energy of the gas, and take its slope. Show that the heat has a part from each ladder and a third part, $(U_\mathrm{ortho} - U_\mathrm{para})$ times the slope of the ortho share.

*(b)* The two shares are to each other as $q_\mathrm{even}$ to $3\,q_\mathrm{odd}$. Show that the ortho share has the slope $p(1-p)(U_\mathrm{ortho}-U_\mathrm{para})/(RT^2)$.

*(c)* At 77.36 K, $p = 0.504$, and the two energies differ by 1391 J/mol. How large is the third part? Add $p\,C_\mathrm{para} + (1-p)\,C_\mathrm{ortho}$ and compare with @ex:oph-three-curves.

*(d)* Can the third part ever be negative? What does this say about the two curves of @fig:oph-fast-or-slow?
:::

::: exercise exr:oph-table-twelve {level=2 kind=data}
**Is this a test?** The table of 1948 gives the share of para after a long rest [@woolley1948]. At 60, 80 and 120 K it has 65.569, 48.537 and 32.959 %.

*(a)* Compute the three shares with @eq:oph-share.

*(b)* By how much do they differ from the table, in percent of all molecules?

*(c)* The authors used the spectrum of $\ce{H2}$, and so did we. What does the agreement test, and what does it not test?

*(d)* Suppose that nature had the weights one to two and not one to three. Would the agreement be worse? Which figure of this chapter would show the error?
:::

::: exercise exr:oph-hot-weights {level=3 kind=derivation}
Why do warm gases need only the number two?

*(a)* Write $t = T/\theta_\mathrm{r}$. Show that $q_\mathrm{even}$ and $q_\mathrm{odd}$ both come close to $t/2$ in a warm gas.

*(b)* At $t$ = 1, 2 and 3 the difference $q_\mathrm{even} - q_\mathrm{odd}$ is 0.606, 0.128 and 0.019. How does it go down? What do you expect at $t = 5$?

*(c)* Take two equal nuclei with the spin $I$. Show that the whole sum, with the spins, is $(2I+1)^2\,t/2$ in the warm.

*(d)* Two *different* nuclei with the same two spins have $(2I+1)^2\,t$. Explain the entropy $R\ln2$ between the two, without the words "even" and "odd".
:::

::: exercise exr:oph-hump {level=3 kind=derivation}
The hump that nobody measured, from two levels. Near 50 K nearly all molecules sit on $J = 0$, with one state, and on $J = 1$, with nine.

*(a)* Write $x = 2\theta_\mathrm{r}/T$. Show that the heat is $C/R = x^2 r/(1+r)^2$ with $r = 9\,\mathrm{e}^{-x}$.

*(b)* Show that the top is where $9\,\mathrm{e}^{-x} = (x-2)/(x+2)$.

*(c)* Solve this with a calculator, by trying. Find the temperature and the height of the top. The full sums have 2.07 $R$ at 49.1 K.

*(d)* The hump of a gas with *equal* numbers of states above and below is only 0.44 $R$ high (@ex:prt-top-of-the-hump). Why does nine times one make so much of it?
:::

::: exercise exr:oph-three-nuclei {level=3 kind=derivation}
**Count it first.** Ammonia has *three* equal protons. A third of a turn moves each proton to the place of the next one.

*(a)* Write the eight states of three arrows. Which of them does the third of a turn leave as they are? Into how many rings of three do the others go?

*(b)* A ring of three states gives three functions. One of them does not change in the turn. The other two change in two different ways, and we call these ways "second" and "third". How many functions are there of each of the three ways?

*(c)* A third of a turn is made of two exchanges. What does the law of the sign ask of it?

*(d)* The levels of ammonia fall into three groups of equal size in a warm gas, one group for each way. With the counts of (b) as weights, find the sum with the spins. Compare with eight times the sum without spins, and read off the symmetry number.
:::

::: exercise exr:oph-one-percent {level=3 kind=estimation}
No bottle is perfect. A good one lets in so much heat that 1 % of the liquid boils away in a day. One mole takes 903 J to boil.

*(a)* How much heat for each mole and day does the bottle let in?

*(b)* On the first day the change from ortho to para sets free 181 J for each mole. Compare.

*(c)* The share $x$ of ortho falls by $0.0114\,x^2$ in each hour. At which $x$ does the change set free just as much heat as the bottle lets in? After how many days is this?

*(d)* How much of the liquid is left then? Each small piece of heat boils a piece of the liquid that is still there. So the part that is left is $\mathrm{e}^{-h/903}$, where $h$ is the heat in joules that each mole of liquid has got until then.

*(e)* Which is the better way to spend money: a wall that is twice as good, or hydrogen that became para before it was made liquid?
:::

::: exercise exr:oph-lines-of-nitrogen {level=3 kind=data}
The spin of a nucleus from the strength of lines. Here are shares of the molecules of $\ce{^{14}N2}$ on six levels at 298.15 K, as computed from the spectrum with the weights that nature has. For nitrogen $\theta_\mathrm{r} = 2.863$ K.

| $J$ | 4 | 5 | 6 | 7 | 8 | 9 |
| ------------ | ----: | ----: | ----: | ----: | ----: | ----: |
| share in % | 9.48 | 5.26 | 11.08 | 5.59 | 10.87 | 5.11 |

*(a)* Take out what you know. Divide each share by $(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}$.

*(b)* What is the ratio of even to odd? Which spin $I$ belongs to it, by @eq:oph-weights?

*(c)* For $\ce{^{15}N2}$ the ratio is 3, and the *odd* levels are the strong ones. What is $I$, and which rule of the sign do these nuclei keep?

*(d)* Which pattern has $\ce{^{14}N^{15}N}$? And which ratio would you see for a nucleus with $I = \tfrac32$?

*(e)* Is this a test of the weights, or a measurement of the spin? What would you need for the other one?
:::
