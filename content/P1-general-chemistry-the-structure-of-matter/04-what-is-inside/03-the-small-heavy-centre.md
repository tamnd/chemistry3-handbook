---
title: The small, heavy centre
---

A person sits in a dark room and looks through a microscope at one square millimetre of zinc sulfide. Each faint flash is one alpha particle. In 1909 Hans Geiger and Ernest Marsden put such a screen behind a block of lead, where no particle could reach it on a straight path. Then they laid a plate of metal in the beam. Flashes came at once: about 67 in a minute from gold, 27 from silver and 3 from aluminium [@geiger1909].

@fig:nuc-foil-setup shows the box of their next and better experiment. The microscope goes around the foil with its screen, so that one can count the flashes at each angle $\theta$.

::: figure fig:nuc-foil-setup {fig=p1-04-foil-setup width=0.85}
The apparatus of 1913 from above, simplified after Figure 1 of [@geiger1913]. The air is pumped out of the box around it. The foil stood 2.5 cm from the source, or farther. The dashed microscope counts particles that come back.
:::

## Large turns are rare {#sec:nuc-large-turns-are-rare}

Here is the answer to the question at the start of the chapter. Of the alpha particles that hit gold 0.0004 mm thick, about one in 20,000 turned through a right angle on average [@rutherford1911, p. 669]. You can learn the size of the centre from this one count, with no law of force at all.

A gold atom has the room of a cube with an edge of 257 pm [@cod9008463], so the foil is about 1,560 atoms thick. The large turn must happen in one hit, because two such rare hits in a row are far too rare. So the chance for one layer of atoms is one in $1{,}560 \times 20{,}000$, which is one in 31 million. That is the part of each layer that the targets cover. In one atom, then, the target has one part in 31 million of the area, and it is 5,600 times narrower than the atom.

So nearly all of the atom is a place that an alpha particle crosses and does not notice. The electrons are there, but an alpha particle is 7,300 times as heavy as an electron. A hit with one of them cannot throw it back.

## Two atoms in the beam {#sec:nuc-two-atoms-in-the-beam}

Now test the two atoms of @sec:a-ray-that-bends. The first has its positive charge in a ball as large as the atom. The second has all of it in a point. Seven particles in @fig:nuc-two-atoms-in-the-beam look the same in both, and you must enlarge the middle of the second atom to see the difference.

::: figure fig:nuc-two-atoms-in-the-beam {fig=p1-04-two-atoms-in-the-beam width=1}
Alpha particles come from the left. The dots in (a) and (b) are electrons, drawn far too large and too few. The twelve paths in (c) are computed step by step, and the two brown ones turn back. One femtometre (fm) is $10^{-15}$ m.
:::

Take the ball first. With 79 charges in a ball as large as the atom, one atom turns the particle by 0.007° at the most. Outside such a ball there is no push, because the charge of the electrons cancels that of the ball. The particle crosses about 1,200 atoms, but their small pushes come from all sides and mostly cancel. After the whole foil it is off its path by about 0.2°. A turn of only 1° would be rarer than one in a million million, and no particle would ever come back.

With the charge in a point the answer is another one. In 1911 Rutherford found a formula for it from the push between two charges, and it says that one particle in 61,600 turns by more than 90°. That is about a third of the count of 1909, which was a rough one, with 90° as an average. So one rough count cannot test the law. The counts of 1913 can, because they compare many angles with each other, as in @fig:nuc-scatter-angles.

::: figure fig:nuc-scatter-angles {fig=p1-04-scatter-angles width=0.85}
The part of the particles that goes to each angle, for equal small screens at equal distances (part of all particles for each unit of solid angle). Both lines are computed. The dots are the counts for gold in [@geiger1913, Table II], all multiplied by one number to bring them to the height of the line.
:::

From 15° to 150° the count falls by a factor of 4,000, and the line of the point goes down with it. All eleven counts are within 27 percent of it. The two men had counted more than 100,000 flashes by eye to find this out.

::: simulation sim:nuc-alpha-scatter (Gold foil with two kinds of atoms) {sim=alpha-scatter}
The program knows no formula for the angles. It moves 100,000 alpha particles in small steps, and the only force is the push between the charges. With points it finds one turn of more than 90° in 61,700 particles. With balls the largest turn of all the particles is 0.65°. Change the size of the ball, the metal or the energy.
:::

## How near does it come? {#sec:nuc-how-near}

An alpha particle that flies straight at the centre slows down, stands still for an instant and goes back the same way. You can compute where it turns, and you need no path for it. Its energy is enough.

::: derivation der:nuc-closest-approach (Where a head-on particle turns) {lean="none: one equation solved for the distance, with no step to prove"}
Far away the particle has only its energy of motion $E_\mathrm{k}$. It is a helium atom that has lost both electrons, so its charge is $2e$. The centre has the charge $Ze$. The heavy centre stays at rest. To bring the two charges to the distance $r$ costs the energy
$$ E = \frac{1}{4\pi\varepsilon_0}\,\frac{(2e)(Ze)}{r}. $$
At the turning point the speed is zero, so all of $E_\mathrm{k}$ is now in this form. Set the two equal and solve for the distance:
$$ r = \frac{1}{4\pi\varepsilon_0}\,\frac{2Ze^2}{E_\mathrm{k}}. $$ {#eq:nuc-closest-approach}
The electrons change nothing here that you could notice. The turning point is so near the centre that almost all of them are farther out.
:::

::: example ex:nuc-head-on (Shoot at the middle of a gold atom)
The fastest alpha particles in these experiments had the energy $E_\mathrm{k} = \qty{1.2316e-12}{J}$ [@iaealivechart2026]. Physicists write this as 7.69 MeV. One megaelectronvolt (MeV) is the energy that one elementary charge gains from a million volts, $1.602\times10^{-13}$ J. A gold atom has the charge number $Z = 79$; the next section tells how one knows. How near do they come to the centre?

*Solve.* The two charges give $2 \times 79 = 158$ times $e^2$:
$$ r = \frac{158 \times (\const{e})^2}{4\pi \times \const{epsilon_0} \times E_\mathrm{k}} = \qty{2.96e-14}{m}. $$

*Look back.* This is 29.6 fm. Rutherford took 100 charges and a faster particle, and he found $3.4\times10^{-14}$ m [@rutherford1911, p. 671]. The atom has a radius of 128 pm, more than 4,000 times as much. The count above gave a target of about 46 fm across, so the two ways agree within a factor of two.
:::

@fig:nuc-head-on-hill shows the same thing as a hill. The particle climbs until the hill is as high as its energy. The hill of a point has no top. What if the charge fills a ball? Outside the ball nothing changes. Inside it the push fades evenly to zero at the middle, so the hill gets a round top, one and a half times as high as at the edge of the ball.

::: figure fig:nuc-head-on-hill {fig=p1-04-head-on-hill width=0.85}
The energy, in MeV, that it takes to bring an alpha particle to a distance from the centre of a gold atom (computed). It passes over the ball of 60 fm, whose top is at 5.7 MeV. The ball as large as the atom has a top of 0.0027 MeV, too low for this picture.
:::

The top of the hill of a fat atom is 2.7 thousandths of an MeV. The particle has nearly 3,000 times as much energy, and it hardly slows down. This is the number that the opening of the chapter promised. For the hill to stop the particle, the radius of the ball must be below $1.5 \times 29.6 = 44$ fm. So a particle that comes straight back tells you: the charge sits in less than that.

## A marble in a park {#sec:nuc-a-marble-in-a-park}

Rutherford's particles had too little energy to touch the centre of gold, so they give only a largest size. The size is known today. The nucleus of a gold atom has a radius of about 7.0 fm, if you think of it as an even ball [@iaealivechart2026]. The atom is 18,300 times as wide. Make the [nucleus]{.idx} a marble of 1 cm, and look for the edge of the atom in @fig:nuc-atom-to-scale.

::: figure fig:nuc-atom-to-scale {fig=p1-04-atom-to-scale width=0.85}
An atom of gold at the scale of a marble. The marble itself would be far too small to see on this map.
:::

The atom is then about 180 m wide, and a football field fits in it. A book that draws the nucleus one centimetre wide would need a page as large as a park. That is why every picture of a whole atom in this book says that it is not to scale, or shows the nucleus as a dot that is far too large.

The centre is also heavy. A football that hits a tennis ball on the grass goes on, and the tennis ball flies off. The same football comes back from a wall. A particle that comes back from gold has hit something much heavier than itself. The electrons have almost no mass, so nearly all the mass of the atom is in the nucleus.

What had to go this time? The ball of spread charge, and with it the idea that an atom is filled with something. But be careful about what was measured. In 1911 Rutherford could not say if the centre is positive or negative, because a centre that pulls gives the same count at each angle [@rutherford1911, p. 688]. He also had only a rough number for the charge, about 100 for gold. And why do the electrons not fall into the centre that pulls them? His paper leaves this open, and it took a new kind of physics to answer it. Chapter 6 comes back to it.

::: check chk:the-small-heavy-centre
1. A foil is made twice as thick. What happens to the number of particles that turn by more than 90°? What would happen if the large turn needed two hits?
2. An alpha particle has half the energy of the one in the example. How near does it come to the centre of a gold atom?
3. Aluminium has $Z = 13$. How many times smaller is the target in an aluminium atom than in a gold atom, for the same particles? Compare areas.
4. A friend says: "Most particles go straight through, so most atoms are empty, and the few that turn have hit a full one." What is wrong with this?
:::
