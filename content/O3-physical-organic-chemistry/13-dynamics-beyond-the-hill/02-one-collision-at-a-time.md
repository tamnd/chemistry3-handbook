---
title: One collision at a time
---

In a flask each molecule meets others all the time, and at the end you know the mean of a great many meetings. If you want to see one trajectory, you have to take the crowd away.

## An empty chamber {#sec:dyn-empty-chamber}

::: figure fig:dyn-crossed-beams {fig=o3-13-crossed-beams width=1}
The machine as a sketch. Two thin beams cross in an empty chamber. An electric field pushes the iodide ions onto a plate, and a camera takes a picture of the flashes. Where an ion lands depends on its speed and its direction only.
:::

The machine has two beams. One of them holds chloride ions, all with nearly the same speed. In the other one there are molecules of iodomethane that fly side by side. The beams cross, and now and then an ion and a molecule meet, one pair at a time. An iodide ion that is born there flies away and meets nobody else. A short push of an electric field sends it to a plate, it makes a flash, and a camera takes the picture. The field is built in such a way that ions with the same velocity land on the same spot [@mikosch2010].

So each spot on the picture is a velocity: the *direction* from the middle is the direction of flight, and the *distance* from the middle is the speed. We look at it from the common centre of the two partners. Seen from there, both come in, from opposite sides, and the two products fly apart in opposite directions.

::: figure fig:dyn-how-to-read-a-ring {fig=o3-13-how-to-read-a-ring width=1}
How to read the map. Each point is one iodide ion. P flies straight on and fast. Q flies back and slowly. R has the speed of P and another direction. The dashed circle is the largest speed that the energy allows.
:::

## Speeds from energies {#sec:dyn-speeds}

What do two numbers in electronvolts have to do with a ring? You need one step from energy to speed. Only the *relative* speed counts, because two partners that fly side by side do not meet.

::: derivation der:dyn-speed-of-a-meeting (Speeds before and after the meeting) {lean="none: the algebra of two conservation laws, with physics in the premises"}
*Before.* Two partners with the masses $m_1$ and $m_2$ come together with the relative speed $v$. Seen from their common centre, their energy of motion is
$$ E = \tfrac12\,\mu v^2, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}, $$ {#eq:dyn-reduced}
with the reduced mass $\mu$. (@exr:dyn-two-into-one lets you find this.) So the speed is
$$ v = \sqrt{\frac{2E}{\mu}} . $$ {#eq:dyn-speed}

*After.* The reaction sets the energy $Q$ free. The products can have at most $E + Q$ as motion, and then nothing is left inside them. With the reduced mass $\mu'$ of the products, their relative speed is at most $\sqrt{2(E+Q)/\mu'}$.

*Share it.* Seen from the centre the two momenta are equal and opposite, so the light product is the fast one. Product 3 gets the part $m_4/(m_3 + m_4)$ of the relative speed. Its largest speed is
$$ v_{3,\max} = \frac{m_4}{m_3 + m_4}\,\sqrt{\frac{2(E+Q)}{\mu'}} . $$ {#eq:dyn-largest}
:::

The unit of energy in these papers is the electronvolt, for one particle. For one mole it is $\qty{1}{eV} = \qty{96.5}{kJ/mol}$.

::: example ex:dyn-speeds (How fast do they meet?)
*The question.* Chloride and iodomethane meet with 0.39 eV and with 1.90 eV. What are the relative speeds?

*The mass.* $\mu = 35.45 \times 141.94/177.39 = \qty{28.37}{g/mol}$, and that is $\qty{0.02837}{kg/mol}$.

*The slow meeting.* $0.39 \times 96.5 = \qty{37.6}{kJ/mol}$. So $v = \sqrt{2 \times 37600/0.02837} = \qty{1630}{m/s}$.

*The fast meeting.* $1.90 \times 96.5 = \qty{183}{kJ/mol}$, and $v = \qty{3600}{m/s}$.

*Compare.* In a gas at 25 °C these two partners meet with 470 m/s on average, and $RT$ is 2.5 kJ/mol. Both beams are far from what happens in a warm flask. "Slow" is a word of this section.
:::

::: example ex:dyn-time-of-a-meeting (How long does a meeting last?)
*The question.* How long does the chloride need for a way of 5 Å, about the size of the scene?

*Divide.* $5 \times 10^{-10}/1630 = 3.1 \times 10^{-13}$ s in the slow meeting and $1.4 \times 10^{-13}$ s in the fast one. That is 0.31 and 0.14 picoseconds.

*Compare.* A molecule of iodomethane at room temperature needs about 3 ps for one turn. If nobody pushes it, it stands still during the meeting. So a molecule that turns round once has been pushed, or the partners have stayed together for longer.
:::

## Two models, two pictures {#sec:dyn-two-models}

Before you look at the data, say what each model foretells.

**Model A, the straight hit.** Chloride comes from behind, and iodide is pushed out at the front, in one go. Then iodide must fly on in the direction of the chloride. The energy has no time to get lost in the molecule, so iodide is fast, near the dashed circle. A picture of model A is *one spot at the edge*.

**Model B, the sticky pair.** An ion pulls a molecule with a dipole. The two partners catch each other, turn round and round, and only later the exchange takes place. By then nobody remembers from where the chloride came. Iodide must fly *in all directions* alike. The energy had time to go into swings and turns, so iodide is slow. A picture of model B is a *disc without a side*.

::: figure fig:dyn-slow-meeting-all-directions {fig=o3-13-slow-meeting-all-directions width=1}
The meeting at 0.39 eV. Left: what the two models foretell. Right: our sketch of the measured picture [@mikosch2010]. The numbers beside the circle are speeds of iodide.
:::

At 0.39 eV the picture is a disc (@fig:dyn-slow-meeting-all-directions). Its bright part ends at about 450 m/s, and the energy would allow 640. Model A is ruled out for this speed, and model B is left.

::: figure fig:dyn-fast-meeting-one-direction {fig=o3-13-fast-meeting-one-direction width=1}
The meeting at 1.90 eV, drawn in the same way. Most of the iodide has gone on in the direction of the chloride, at about 1,000 m/s.
:::

At 1.90 eV the picture has its spot at the edge, in the direction in which the chloride flew. The largest speed is 1,030 m/s, and most ions have nearly that. Now model B is ruled out for most of the meetings, and model A is left for them.

The same two partners, the same products, the same arrows, and two models. The energy of the meeting decides which of them you need.

## What keeps the partners together? {#sec:dyn-two-wells}

::: figure fig:dyn-double-well-of-sn2 {fig=o3-13-double-well-of-sn2 width=1}
The profile of an exchange at carbon in the gas, as a sketch without numbers. The ion is bound to the molecule before the pass and after it. The pass lies lower than the start. In water both valleys are gone, and the pass stands high.
:::

With no solvent a chloride ion feels the dipole of the molecule from far away. The energy falls before anything has happened, and the pair sits in a valley (@fig:dyn-double-well-of-sn2). Behind the pass there is a second valley, with the iodide bound to the chloromethane. (Chloromethane is a gas that catches fire easily. It is harmful to breathe, and it is suspected of causing cancer [@pubchem2026]. Here too we have only numbers of it.)

For this reaction the pass lies even lower than the start. So each meeting has enough energy, always. If the height were everything, nearly each meeting would give the product. But only about one of ten pairs that catch each other reacts [@mikosch2010]. The pass is low, and it is *narrow*: the chloride has to come from behind, and most of them do not. This is the entropy of Volume P4 (@sec:pas-eyring), seen in a single meeting.

A slow chloride falls into the first valley and gives a part of its speed to the swings and turns of the pair. Then it has too little left to run straight over the pass, and it stays for a while. A fast one runs through both valleys without stopping.

## Once round {#sec:dyn-turn}

And the slow ions in the middle of the fast picture? They lie on both sides of the centre, forward and back. They are too slow for a straight hit. Are they sticky pairs? At 1.90 eV a pair should hardly stay together.

Nobody can see that in the picture. So a computer rolled the balls: it placed the six atoms on their surface, gave them speeds as in the beams, and followed them. Most trajectories were straight hits (@fig:dyn-straight-hit). But in about one of ten there was a new way. The molecule turned round once by 360 degrees, about an axis that stands across the bond between carbon and iodine. Then the exchange took place, and the iodide left slowly, because much energy had gone into the turning and swinging of the chloromethane [@mikosch2010].

::: figure fig:dyn-straight-hit {fig=o3-13-straight-hit width=1}
The straight hit in five frames, a drawing and no computed film. Chloride moves into the umbrella of the three H atoms, the umbrella turns over, and iodide goes on in the same direction.
:::

::: figure fig:dyn-roundabout {fig=o3-13-roundabout width=1 interactive=roundabout-by-time}
The roundabout in five frames, a drawing and no computed film. The molecule turns once by 360 degrees, and only then the exchange takes place. The arrow shows the sense of the turn.
:::

The authors called it the *roundabout* [@mikosch2008]. Take care with the words here. The slow ions were *measured*. The turn was *computed*, and it agrees with the slow ions. The data have not shown a turning molecule to anybody.

::: example ex:dyn-roundabout (Where has the energy gone?)
*The question.* In a meeting at 1.90 eV one iodide ion leaves with 260 m/s. (This is an example: we have chosen a quarter of the largest speed, and it is no measured value.) How much energy stays in the chloromethane?

*What there is.* $1.90 + 0.55 = \qty{2.45}{eV}$, because the reaction sets 0.55 eV free [@stei2016].

*What flies.* The energy of motion goes with the square of the speed. A quarter of the speed is 1/16 of the energy, 0.15 eV.

*Answer.* 2.30 eV stay inside, 94 percent. That is 222 kJ/mol in the turning and swinging of one small molecule.

*A straight hit* with 1,000 m/s has $(1000/1030)^2 = 0.94$ of the energy as motion, and only 6 percent stay inside.
:::

::: figure fig:dyn-energy-left-inside {fig=o3-13-energy-left-inside width=1}
The part of the energy that stays in the chloromethane, against the speed of the iodide as a part of its largest speed. It is the same curve for both meetings.
:::

One more result, because it shows how much a single neighbour can do. A hydroxide ion was sent to iodomethane with no water molecule on it, with one, and with two. You would guess that the bare ion hits straight and that water makes it clumsy. But only with *one* water molecule the exchange in a line was the main way [@otto2012]. With two, the iodide came out slowly and in all directions [@wester2021].

::: figure fig:dyn-check-read-the-ring {fig=o3-13-check-read-the-ring width=1}
For the questions. Three maps of a product ion X from three model reactions. In each of them the partner flew from left to right.
:::

::: check chk:dyn-ring
1. Which map in @fig:dyn-check-read-the-ring belongs to a straight hit from behind, and which one to a pair that stays together for long?
2. In the third map X flies fast, and back to where the partner came from. Describe a meeting that does this.
3. A product has half of its largest speed. Which part of the energy is still inside?
4. Which of the sentences of @sec:dyn-turn are measured, and which are computed?
:::
