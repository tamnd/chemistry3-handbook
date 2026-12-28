---
title: Weak Bands Shine Slowly
---

Two flasks stand in the light. In each cubic centimetre they hold the same number of dye molecules. The first is so dark that you cannot look through it. The second is pale, like weak tea. Now all the molecules are excited at once. Which flask gives its light sooner?

It is the dark one, if both dyes can glow at all. A molecule that takes light greedily gives it back quickly. In this section you will see why, and then you will compute a time of a few nanoseconds from the area under a curve. No clock is needed.

## The same door both ways {#sec:glo-same-door}

When a molecule takes a photon, its cloud must swing in step with the light. How well it can do this is told by one number, the [[transition-dipole|transition dipole]] of the two states (@def:jmp-transition-dipole). It is a property of the *pair* of states, and it has no direction in time. Up or down, it is the same number.

::: figure fig:glo-same-door {fig=p9-03-same-door-both-ways width=1}
One door between two rooms. A wide door lets many in, and it empties the room quickly. A narrow door does neither. The door is the transition dipole, and the rooms are the two states.
:::

So a wide door has two effects. From below it means a strong absorption. From above it means a short wait. If you have measured the first, you know the second.

One thing is different on the two sides. Going up, the molecule needs light from outside. Going down, it needs none, and there the colour helps: the rate grows with the third power of the wavenumber (@sec:jmp-cube). Einstein found this connection in 1917, before anybody could compute a transition dipole (@der:wlt-einstein).

::: derivation der:glo-area-to-rate (From an area to a rate) {lean="none: two formulas of P5 divided by each other"}
**What we want.** The rate constant $k_\mathrm{f}$ of the glow, from the absorption of the same two states.

**Step 1. Two old formulas.** For a jump at the wavenumber $\tilde\nu$ with the transition dipole $\mu$, P5 gave the rate down and the area of the line up. With $\tilde\nu$ in cm⁻¹ and $\mu$ in debye (@eq:jmp-handy and @eq:jmp-area):
$$ k_\mathrm{f} = 3.136\times10^{-7}\,\mu^2\,\tilde\nu^3 , \qquad \text{area of } \sigma = 4.162\times10^{-19}\,\mu^2\,\tilde\nu . $$

**Step 2. Divide.** The dipole drops out, as it should, for it is the door and we want only the two rooms:
$$ k_\mathrm{f} = 7.535\times10^{11}\;\tilde\nu^2 \times \text{area of } \sigma . $$

**Step 3. Chemists' units.** The shadow $\sigma$ of one molecule is $3.82\times10^{-21}\,\varepsilon$ (@eq:wlt-shadow). So
$$ k_\mathrm{f} = 2.88\times10^{-9}\;\tilde\nu^2 \int \varepsilon\,\mathrm{d}\tilde\nu . $$ {#eq:glo-one-line}

**Step 4. From a line to a band.** A dye has a broad band up and another broad band down. Going up, each piece of the band counts with its own $\varepsilon/\tilde\nu$, because this is what belongs to the door. Going down, each piece of the glow counts with $\tilde\nu^3$, and one needs the right kind of mean. In a liquid, light is slower than in empty space, and the rate grows with the square of the refractive index $n$. Together:
$$ k_\mathrm{f} \approx 2.88\times10^{-9}\; n^2\, \langle\tilde\nu_\mathrm{f}^{-3}\rangle^{-1} \int \frac{\varepsilon}{\tilde\nu}\,\mathrm{d}\tilde\nu . $$ {#eq:glo-strong-is-quick}

**Check.** For a narrow line at one place, with $n = 1$, the mean is $\tilde\nu^3$ and the integral is $\frac{1}{\tilde\nu}\int\varepsilon\,\mathrm{d}\tilde\nu$. This gives step 3 back.
:::

The equation at the end was printed by S. J. Strickler and Robert Berg in 1962, with the same number, $2.880\times10^{-9}$ [@stricklerberg1962]. (We have read the summary of their paper, not the paper.) Steps 1 to 3 are ours, from P5. That the mean over the glow must be taken in just this way, and the factor $n^2$, we take from them.

Do not be afraid of the angle brackets. $\langle\tilde\nu_\mathrm{f}^{-3}\rangle^{-1}$ is close to the third power of the wavenumber in the middle of the glow. For our green protein the exact mean is $6.80\times10^{12}$ cm⁻³. The third power of $10^7/528$ is the same number, and 528 nm lies in the middle of its glow.

## An area becomes a time {#sec:glo-area}

::: figure fig:glo-area {fig=p9-03-area-under-a-band width=1 interactive=area-under-a-band}
The way in of the green protein, with $\varepsilon/\tilde\nu$ up and the wavenumber to the right. The shaded area is the integral of @eq:glo-strong-is-quick. The curve is an excitation spectrum [@fpbasespectra2026], set to 55,900 L/(mol cm) at its top [@fpbaseegfp2026]. In the reader you move the edge of the area.
:::

::: example ex:glo-area-to-rate (The green protein without a clock)
*The question.* EGFP takes light with $\varepsilon = 55{,}900$ L/(mol cm) at its best. How long would an excited molecule wait, if light were its only way out?

*Guess first.* The band is strong, and strong means quick. A few nanoseconds.

*The area.* From 350 nm to the end of the band the program adds up 7,890 L/(mol cm).

*Put in.* With $n = 1.33$ for water:
$$ k_\mathrm{f} = 2.88\times10^{-9} \times 1.33^2 \times 6.80\times10^{12} \times 7{,}890 = 2.7\times10^{8}\ \mathrm{s^{-1}} . $$

*The time.* $\tau_\mathrm{n} = 1/k_\mathrm{f} = 3.7$ ns. This is the *natural lifetime*, the time with no other way out.

*Now with a clock.* FPbase has the yield 0.60 and the lifetime 2.6 ns. From these $k_\mathrm{f} = \Phi_\mathrm{f}/\tau = 0.60/(2.6\times10^{-9}) = 2.3\times10^{8}\ \mathrm{s^{-1}}$.

*Look back.* The two numbers differ by 18 percent. One comes from how dark a solution is, and the other from flashes and counts. No clock was near the first one.
:::

You can even do it in your head. Replace the area by a box: the height at the top, times the width at half height, divided by the place of the top. For EGFP the half heights are at 452 and 504 nm, so the width is 2,280 cm⁻¹. The box is $55{,}900 \times 2{,}280/20{,}450 = 6{,}230$ L/(mol cm), and this gives $2.2\times10^{8}\ \mathrm{s^{-1}}$. For a first look this is good enough.

::: figure fig:glo-strong-quick {fig=p9-03-strong-is-quick width=1}
Three proteins. To the right the rate constant from yield and lifetime, up the one from the area. The dots belong to an edge of the area at 350 nm. The bars show what other sensible edges would give. On the line both are equal. The thin lines are a factor of 1.5 away.
:::

## How far to trust it {#sec:glo-trust}

@fig:glo-strong-quick has three proteins. With the edge at 350 nm all three dots are nearer to the line than a factor of 1.5. The yellow one sits on the line, the green one is above it, and the blue one is below. With the edge at 410 nm the blue one would fall to 1.4, and that is farther away. Why are they not better?

*The edge.* Where does a band end? On the red side it is easy, for there the curve goes down to nothing. On the blue side the next band begins before the first has ended. Someone must draw a line. @fig:glo-band-end shows what the choice does.

::: figure fig:glo-band-end {fig=p9-03-where-does-the-band-end width=1}
The rate constant for four choices of the blue edge. Below: the way in of the green protein with the four edges. Between 350 and 420 nm the result falls from 2.7 to 2.3 × 10⁸ s⁻¹.
:::

*The curve.* We used an excitation spectrum in place of an absorption. By the two rules of Section 3 they agree. If the rule of Vavilov is broken a little, they do not.

*The number on the axis.* The height $\varepsilon$ counts all molecules in the flask. If some barrels hold a dye that is broken, the true height is larger. The refractive index inside a protein is not that of water. With 1.40 in place of 1.33 all three rates grow by 11 percent.

*The mirror.* The relation wants the two valleys to be alike. For quinine, or for the protein of the jellyfish, something large moves between going in and coming out, and you should not trust it.

The authors say this too: it holds for *strongly allowed* bands, and less for weak ones [@stricklerberg1962]. For a weak band the light often gets in by a back door, a shaking that lends strength from another state, and then the simple picture of one door fails.

Even so, look at what it can do over a wide range. With the same width and at the same place, a band of 50 L/(mol cm) belongs to a wait of microseconds, and a band of 50,000 to a wait of nanoseconds. No clock error and no edge will hide a factor of a thousand.

*In one line:* darkness in the flask is haste in the molecule.

::: figure fig:glo-check-pale {fig=p9-03-check-pale-or-dark width=1}
For @chk:glo-pale-or-dark. The absorptions of two invented substances, on a scale that goes in tens.
:::

::: check chk:glo-pale-or-dark
1. Which of the two substances in @fig:glo-check-pale gives its photon sooner? By which factor?
2. The dark one has the natural lifetime 4 ns. How long would the pale one wait if light were its only way out?
3. In truth an excited molecule of the pale one lives for 12 ns. Which share of its molecules glows? Say in one sentence why weak bands often belong to dark substances.
:::
