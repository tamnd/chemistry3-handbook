---
title: Problems
---

As in the other chapters, the stars count the ideas. The problems with three stars have a hint in the solutions.

These numbers help: the wavelength of an electron after $V$ volts is 1226 pm divided by $\sqrt{V}$. A room of 1 nm has the lowest level 0.376 eV. A photon of 1 eV has 1240 nm. And $a_0$ is 53 pm.

::: exercise exr:orb-a-head-start {level=1 kind=estimation}
In the experiment of @fig:orb-opening about one electron in a second left for the screen, with a speed of $1.45\times10^7$ m/s. Suppose that nothing stopped it. How far ahead would it be when the next one starts? Compare this with the Earth, which is 12,700 km wide. What does the answer say about electrons that push each other into stripes?
:::

::: exercise exr:orb-too-long-a-wave {level=1 kind=data}
Davisson and Germer sent electrons on nickel with rows of atoms 215 pm apart. How long is the wave at 25 V? What does the rule $\sin\theta = \lambda/d$ say then? Find the lowest voltage at which these rows can send out a beam. The paper gives 32.5 V for it [@davisson1927, p. 725].
:::

::: exercise exr:orb-allowed-sets {level=1 kind=computation}
Which of these sets $(n, \ell, m_\ell, m_s)$ can belong to an electron? Repair each wrong one by changing a single number: $(3, 2, -2, +\tfrac12)$, $(2, 2, 0, -\tfrac12)$, $(4, 0, 1, +\tfrac12)$, $(5, 3, -3, -\tfrac12)$, $(1, 0, 0, 1)$, $(0, 0, 0, +\tfrac12)$
:::

::: exercise exr:orb-places-in-four {level=1 kind=computation}
Which kinds of orbitals, 4s and so on, has the level $n = 4$, and how many are there of each kind? How many electrons find a place there? Then say without a list how many places the level $n = 6$ has. Which kinds does it have that $n = 4$ does not?
:::

::: exercise exr:orb-half-a-radius {level=1 kind=computation}
Guess first: which part of the dots of 1s lies within 26.5 pm, half of the Bohr radius? Then compute it. How many times more dots lie within the whole Bohr radius, and how many times more room is there?
:::

::: exercise exr:orb-name-them {level=1 kind=data views=true}
Name the four orbitals in @fig:orb-problem-name-them, as in 3s or 2p. Count the round nodes, then the flat ones. A direction such as $x$ or $z$ is not needed.

::: figure fig:orb-problem-name-them {fig=p1-06-problem-name-them width=1}
Slices through four orbitals of hydrogen. **Simulated.** Each picture has its own scale.
:::
:::

::: exercise exr:orb-wrong-poster {level=1 kind=context}
A made-up poster for a classroom shows @fig:orb-problem-wrong-poster. Find four mistakes in its words or in the line. Write a better sentence for each.

::: figure fig:orb-problem-wrong-poster {fig=p1-06-problem-wrong-poster width=0.8}
A poster with mistakes.
:::
:::

::: exercise exr:orb-unknown-shells {level=2 kind=data}
Somebody has collected 1000 dots from hydrogen atoms in one and the same orbital, and @fig:orb-problem-unknown-shells counts them. What is the chance to find the electron beyond 400 pm? Which orbital is it? It is one with $n$ smaller than 4. Then the hard part: in which of the first four shells is the *density* highest, and how many times higher is it than in the fourth?

::: figure fig:orb-problem-unknown-shells {fig=p1-06-problem-unknown-shells width=1}
Dots in shells of 50 pm. **Simulated.** Beyond 600 pm there are 22 more.
:::
:::

::: exercise exr:orb-match-views {level=2 kind=data views=true}
In @fig:orb-problem-match-views each graph belongs to one of the slices. Find the pairs and name the orbitals. Two of the graphs look alike. What tells them apart? Then say one thing about the orbital that the slice shows and the graph does not, and one for the other way round.

::: figure fig:orb-problem-match-views {fig=p1-06-problem-match-views width=1}
Above, how many dots lie in a shell at each distance. Below, slices. The slices are **simulated**. The scales are different and are not given.
:::
:::

::: exercise exr:orb-colour-of-a-chain {level=2 kind=computation}
A dye has 8 electrons that can run along a chain. The room for them is 1.25 nm long. Which light does the box say that it takes up? In @fig:orb-dye-colour-from-a-box the computed waves were all too short by 52 to 104 nm. Which light do you expect from the real dye, and which colour does a solution of it have in white light?
:::

::: exercise exr:orb-in-the-nucleus {level=2 kind=estimation}
Can the electron of hydrogen be found *inside* the nucleus? The density of 1s hardly changes on such a short way, so take the density at the centre times the room of the nucleus. A proton has the radius 0.84 fm. In how many atoms must you look before you expect one such find? Compare the number with the atoms in one milligram of hydrogen, $6\times10^{20}$.
:::

::: exercise exr:orb-within-2p {level=2 kind=computation}
For 2p the share of the dots within the distance $x\,a_0$ is
$$ 1 - \mathrm{e}^{-x}\left(1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24}\right). $$
How many percent lie within one Bohr radius? Compare with 1s. Then test the claim that a ball with the radius $8a_0$, or 423 pm, holds 90 percent of the dots.
:::

::: exercise exr:orb-waves-on-a-circle {level=2 kind=derivation}
De Broglie put a wave on the circle of Bohr, as in @fig:orb-problem-wave-on-a-ring. After one turn it must meet itself hill on hill. Write this down as a rule for the radius $r$ and the number $n$ of waves. Put in $\lambda = h/(m_\mathrm{e}v)$. For a circle, the pull of the nucleus gives $m_\mathrm{e}v^2 = e^2/(4\pi\varepsilon_0 r)$. Remove $v$ and find $r$. What do you get for $n = 1$? The numbers are right. Name one experiment or one number of this chapter that the picture gets wrong.

::: figure fig:orb-problem-wave-on-a-ring {fig=p1-06-problem-wave-on-a-ring width=0.8}
A wave around the nucleus. On the right the end does not meet the start.
:::
:::

::: exercise exr:orb-seeing-with-electrons {level=2 kind=context}
Nobody can see a detail that is much finer than the wave he looks with. Green light has a wavelength of 500 nm. An electron microscope uses a beam of 100,000 V. How long is its wave, and how many times shorter than green light? An atom of gold is about 256 pm wide (@sec:nuc-how-near). Which of the two instruments can show such an atom? The rule with 1226 is made for slow electrons. For so fast a beam the right value is 3.70 pm. By how many percent is your number off?
:::

::: exercise exr:orb-lowest-point {level=3 kind=derivation}
In @sec:orb-why-no-collapse the energy of an electron at the distance $r$ was the sum $A/r^2 - B/r$, with $A$ = 38,100 and $B$ = 1440, in eV and pm. Make a table with $r$ = 30, 40, 50, 60 and 80 pm and guess the lowest point. Then find it exactly and without calculus, as a formula with $A$ and $B$. What changes for the ion He⁺, in which the nucleus pulls twice as strongly?
:::

::: exercise exr:orb-electron-in-a-nucleus {level=3 kind=estimation}
Some nuclei send out electrons. So it is tempting to say that these electrons were sitting inside before. Test it. Lock an electron into a nucleus of gold, a room of 14 fm, and compute the lowest level with @eq:orb-box. Compare it with $m_\mathrm{e}c^2$, which is 0.511 MeV. What is wrong with your number? Repair it, and compare the result with the pull. An electron at the centre of a gold nucleus has about $-24$ MeV. Can the nucleus keep it?
:::

::: exercise exr:orb-letter-to-the-editor {level=3 kind=context}
A newspaper writes: "Scientists take the first photograph of an orbital! At last we can see the path on which the electron flies." Write a letter to the editor with not more than six sentences. Say what is good about the news, what is wrong, and what the picture can show at best. A reader without any chemistry must understand it, so use no word that you do not explain.
:::
