---
title: Where a Switch Comes to Rest
---

The dye of your eye goes one way, and then enzymes bring it back on a detour. Other molecules go back and forth in the same flask, and light can do both. One calls such a molecule a *light switch*. *If light turns it on and light turns it off, where does it end?*

## A switch with two colours {#sec:ret-switch}

The best known switch is *azobenzene*: two benzene rings with a bridge of two nitrogen atoms. The N=N bond is a double bond, so it has a straight form and a bent one, like C=C (@def:cpx-cis-trans).

::: figure fig:ret-switch {fig=p9-09-switch-with-two-colours width=1}
Azobenzene, straight and bent. Straight arrows are light and the wavy arrow is the way in the dark. The two carbon atoms at the far ends are 9.0 Å apart in the straight form and 5.5 Å in the bent one [@merino2012].
:::

Near ultraviolet light, 320 to 350 nm, turns most of the straight molecules into bent ones. Blue light, 400 to 450 nm, turns most of them back [@merino2012]. Ultraviolet light can harm eyes and skin, and lamps for it belong to trained people in a laboratory. The substance does not belong in your hands either: it is harmful and may cause cancer [@wikipediaazobenzene2026]. Here it is a drawing.

What does the bent form gain and lose? The straight form is flat and has the lower energy, by about 50 kJ/mol. The bent form is shorter by more than a third and has a strong side of plus and one of minus. So with a small dose of light a long, flat molecule becomes a short, thick one. If you hang it into a plastic, into a film or into a lock of a protein, something will move.

Both ways are photoisomerizations. And each of the two forms takes light of *both* colours, only not equally well.

::: figure fig:ret-spectra {fig=p9-09-spectra-of-both-forms width=1}
What the two forms of azobenzene take: a sketch, not measured. The heights and rough places of the four hills are from a review [@merino2012]: about 25,000 and 400 for the straight form, 8500 and 1500 for the bent one, in L/(mol cm). The widths and the exact places are ours. The upright axis goes in factors of ten.
:::

Look for the two vertical lines. At 340 nm the straight form takes many more photons than the bent one. At 440 nm it is the other way round. Nowhere is one of them zero. That is the whole trouble.

## The tug of war {#sec:ret-tug}

Shine light of one colour on straight molecules. They turn, and the first bent ones appear. These take light as well, and they turn back. At first there are few of them. Then they get more, and the stream back grows, while the stream out gets thinner. At some mixture both streams are equal, and from then on nothing changes that you could see.

::: definition def:ret-photostationary (Photostationary state) {concept=photostationary-state lean="none: a definition, with nothing to prove"}
A mixture under steady light is in a **photostationary state** when for each molecule that the light turns one way, another one is turned back in the same time. The shares then stay as they are for as long as the light shines.
:::

::: figure fig:ret-streams {fig=p9-09-two-streams-at-rest width=1 interactive=two-streams-at-rest}
Two streams between two pools, with the chosen numbers of the first colour below. The width of an arrow is the number of molecules that turn in a second. Move the share of the bent form until both arrows are equally wide. A model.
:::

Which mixture is it? Four numbers decide.

::: derivation der:ret-mixture (The mixture at rest) {lean="none: two rates set equal; a model with assumptions of physics"}
*What a molecule takes.* In a thin solution under light of one colour, the photons that a form takes are proportional to its concentration and to its $\varepsilon$ (@def:sol-absorbance). Call the straight form $t$ and the bent one $c$.

*What it does with them.* Of its photons, the straight form uses the share $\Phi_{t\to c}$ to turn, and the bent one uses $\Phi_{c\to t}$.

*Two rates.* With a factor $q$ for the strength of the lamp, the same for both,
$$ r_{t\to c} = q\,\varepsilon_t\,\Phi_{t\to c}\,[t], \qquad r_{c\to t} = q\,\varepsilon_c\,\Phi_{c\to t}\,[c]. $$

*At rest they are equal.* The factor $q$ falls out:
$$ \frac{[c]}{[t]} = \frac{\varepsilon_t\,\Phi_{t\to c}}{\varepsilon_c\,\Phi_{c\to t}}. $$

*As a share.* With $x_\mathrm{pss} = [c]/([c]+[t])$,
$$ x_\mathrm{pss} = \frac{\varepsilon_t\,\Phi_{t\to c}}{\varepsilon_t\,\Phi_{t\to c} + \varepsilon_c\,\Phi_{c\to t}}. $$ {#eq:ret-mixture}

*What we left out.* The way back in the dark, other reactions of the dye, and light of a second colour. If the first one is not slow beside the light, look at @exr:ret-dark-way-back.
:::

Read the formula aloud: *of all turns that could happen, which share goes to the bent form?* It is the race of the streams again, this time between two molecules. For each form only a product counts, "how often does it take a photon" times "how often does it use it".

And look what is not in it. The strength of the lamp is gone. A brighter lamp brings you to the same place, only sooner.

::: example ex:ret-two-colours (One switch, two colours)
*Question.* An invented switch has these numbers. At 340 nm: $\varepsilon_t = 20\,000$, $\varepsilon_c = 1500$, $\Phi_{t\to c} = 0.15$, $\Phi_{c\to t} = 0.35$. At 440 nm: 400, 1500, 0.25 and 0.50. Where does it come to rest?

*Work.* At 340 nm the products are $20\,000 \times 0.15 = 3000$ and $1500 \times 0.35 = 525$. So $x_\mathrm{pss} = 3000/3525 = 0.85$.

At 440 nm they are $400 \times 0.25 = 100$ and $1500 \times 0.50 = 750$. So $x_\mathrm{pss} = 100/850 = 0.12$.

*Check.* At 340 nm the straight form takes more light, and the bent form wins the mixture. That is right, for *who takes the light leaves*.

*What it means.* The switch is never fully on and never fully off. It goes from 12 to 85 percent and back.
:::

Real switches do the same. A review lists molecules with an azobenzene part. One of them had 89 percent of the bent form in light of 350 nm, and with light of more than 400 nm still 54 percent was bent. Another one went to 78 percent and back to 37 [@merino2012].

Now you can answer the question that you wrote down before the first section. After a day in light of one colour you find a mixture, and the colour sets it. The answer was *C*.

## How long, and how strong? {#sec:ret-how-long}

::: figure fig:ret-time {fig=p9-09-mixture-against-time width=1}
The share of the bent form against time for the invented switch at 340 nm, from both ends. Solid lines: a lamp. Broken lines: a lamp of half the strength. All four end at 0.85. A model; the unit of time is the time in which the first lamp brings the switch nearer to rest by a factor of e.
:::

The mixture comes nearer to its place like a cup of tea that cools to the temperature of the room: fast at first, then slower. The rate constant of this approach is the *sum* of both ways, $q\,(\varepsilon_t\Phi_{t\to c} + \varepsilon_c\Phi_{c\to t})$. So a strong way back does not make the switch slower. It makes it stop earlier.

This is the point where a rule from thermodynamics tempts us. A mixture that stays, with two ways that are equally fast: is that not an equilibrium?

::: figure fig:ret-standstill {fig=p9-09-equilibrium-or-standstill width=1}
An equilibrium and a standstill in light. Both look quiet, and they are not the same.
:::

No. An equilibrium needs no supply. It stays when you close the box and go home, and nothing but the energies of the two forms sets its mixture. By energy, azobenzene in the dark has next to nothing of the bent form: with 50 kJ/mol between them, about two molecules in a thousand million. In light it is 85 percent of our switch. The light holds it up there, as a pump holds water in a fountain. Turn the pump off, and it all runs back.

That is why a photostationary state costs. All the time photons are taken, molecules turn to and fro, and warmth goes out.

::: check chk:ret-compute (Compute the mixture)
@fig:ret-check-compute gives four numbers for another invented switch.

1. Compute $x_\mathrm{pss}$.
2. The lamp is made ten times stronger. What is $x_\mathrm{pss}$ now?
3. You have to raise the share of the bent form without another colour. Which of the four numbers would you like to change, and in which direction?
4. The lamp goes off. What do you find after a week?
:::

::: figure fig:ret-check-compute {fig=p9-09-check-compute-the-mixture width=1}
For @chk:ret-compute. Both forms under light of one colour. Invented numbers.
:::
