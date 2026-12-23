---
title: A ray that bends
---

In a laboratory of the nineteenth century stands a glass tube with nearly all the air pumped out. It has two metal plates inside, and they are connected to a source of high voltage. The glass at the far end glows green. Nothing that you can see has crossed the tube, and yet something has arrived.

William Crookes put a cross of mica in the way, as in @fig:nuc-cathode-tube, and the glow had a dark cross in it. So the thing that makes the glass glow comes from the negative plate, the [cathode]{.idx}, and it travels in straight lines. People called it the [cathode ray]{.idx}.

::: figure fig:nuc-cathode-tube {fig=p1-04-cathode-tube width=0.85}
A cross of mica stops the ray, and its shadow stands on the glowing glass. The experiment is by Crookes, and the drawing follows the words of [@thomson1906]. The blue lines show the path. The ray itself cannot be seen.
:::

Light travels in straight lines too, and it throws shadows. Around 1890 many physicists in Germany took the ray for some kind of wave. Many in England took it for a stream of particles with a negative charge [@thomson1906]. Both sides knew the shadow, so the shadow could not decide. What could?

## Push it from the side {#sec:nuc-push-from-the-side}

A charged plate pushes and pulls on charges. It does nothing to light. So let the ray run between two plates, one positive and one negative, and watch the spot at the end of the tube. If the ray is light, the spot stays where it is.

@fig:nuc-ray-bends has the plates and the spot. Heinrich Hertz made this test, and the spot stayed. In Cambridge J. J. Thomson repeated it, and at first the spot stayed for him too. Then he found out why. The ray had made the last traces of gas in the tube conduct electricity, and the gas shielded the ray from the plates. He pumped the tube emptier, and the spot moved [@thomson1897]. An experiment that shows nothing can mean that nothing is there. It can also mean that something hides it.

::: figure fig:nuc-ray-bends {fig=p1-04-ray-bends width=1 interactive=ray-bends}
The ray between two plates that are 1.5 cm apart. The spot moves away from the negative plate. The shifts are those of one line in the table of [@thomson1897]: 8 cm in 110 cm of path, computed for 225 V. The bend is drawn three times larger than it was, and the tube is cut short.
:::

Which way does the ray turn? When the upper plate is negative, it goes down. When the upper plate is positive, it goes up. It turns away from the negative plate each time, so its own charge is negative. The shift grows in proportion to the voltage, and Thomson could still see it at two volts. He also bent the ray into a metal cup with a magnet, and the cup became negative.

## How light is it? {#sec:nuc-how-light}

Can the size of the bend tell the mass? Not with the plates only. A light particle bends far, but so does a slow one. Two things are unknown, and one measurement cannot give both. Thomson needed a second push that depends on the speed in another way, and he used a magnet. Between two coils with a current, a moving charge gets a push to the side, and this push is larger for a faster charge. The push of the plates is the same for all speeds. So let the two push against each other, as in @fig:nuc-two-pushes. Only at one speed are they equally strong, and only then does the ray go straight on.

::: figure fig:nuc-two-pushes {fig=p1-04-two-pushes width=0.85}
The two pushes on each coulomb of charge in the tube of Thomson, with the fields of @ex:nuc-thomson. If the particles are too slow, the plates win. If they are too fast, the coils win. The dashed line shows the speed at which nobody wins.
:::

::: example ex:nuc-thomson (The speed and the charge for each kilogram)
We use the first line of the table that Thomson gives for this method, in the units of today. The electric field between the plates is the voltage divided by the distance, $\mathcal{E} = \qty{225}{V}/\qty{0.015}{m} = \qty{15000}{V/m}$. The magnetic field is $B = \qty{5.5e-4}{T}$. The plates are $l = \qty{0.05}{m}$ long. The electric field without the magnet moved the spot by 8 cm in 110 cm of path. So the angle is $\theta = 0.0727$, in radians, sideways over forward.

*The speed.* The plates push a charge $Q$ with the force $Q\mathcal{E}$, and the coils push it with $QvB$. Thomson changed the current in the coils until they moved the spot as far as the plates had done. When the two then push against each other, the spot is back in the middle. So $Q\mathcal{E} = QvB$. The charge cancels, and
$$ v = \frac{\mathcal{E}}{B} = \frac{\qty{15000}{V/m}}{\qty{5.5e-4}{T}} = \qty{2.73e7}{m/s}. $$
That is about one tenth of the speed of light.

*The bend.* Now the coils are off. The particle is between the plates for the time $l/v$. All this time the force $Q\mathcal{E}$ gives it the sideways acceleration $Q\mathcal{E}/m$, so it leaves with the sideways speed $Q\mathcal{E}l/(mv)$. The angle is the sideways speed divided by the forward speed, $\theta = Q\mathcal{E}l/(mv^2)$. Solve for the charge divided by the mass:
$$ \frac{Q}{m} = \frac{\theta\,v^2}{\mathcal{E}\,l} = \frac{\qty{0.0727}{} \times (\qty{2.73e7}{m/s})^2}{\qty{15000}{V/m} \times \qty{0.05}{m}} = \qty{7.2e10}{C/kg}. $$
One kilogram of these particles would carry 72 billion coulombs.
:::

Is this much? Compare it with the lightest charged thing that was known, the hydrogen ion of a water electrolysis. One mole of these ions carries 96,485 C and has a mass of 1.007 g, which makes $9.58\times10^{7}$ C/kg. The ray has about 750 times as much charge for each kilogram.

@fig:nuc-charge-to-mass has all seven values of Thomson's table. They lie between 6.7 and 9.1 times $10^{10}$ C/kg. The value that we have today is $1.759\times10^{11}$ C/kg, which is 1836 times the value of the hydrogen ion. So Thomson was too low by a factor of about two. He knew one reason, and he wrote it down: his coils also acted on the ray outside the plates, and he had not corrected for it. With the correction his values would be higher. For his question this did not matter. A factor of two does not touch a factor of a thousand.

::: figure fig:nuc-charge-to-mass {fig=p1-04-charge-to-mass width=0.85}
The charge for each kilogram. Each step on the axis is a factor of ten. The small dots are the seven values of [@thomson1897], in the units of today. The two large dots are modern values.
:::

Two readings of this number are possible. The particles have little mass, or each of them has a large charge. Thomson named both, and the bend cannot decide between them. He leaned to the small mass, because the ray gets much farther through air than a molecule could. To be sure you need the charge of one particle, and that is the work of the next section.

But one more thing was in the table. He changed the gas from air to hydrogen and to carbon dioxide, and he changed the metal of the cathode from aluminium to platinum. The number stayed the same, as far as he could measure it. So the particle does not carry the mark of the gas or of the metal. Each of these substances gives off the same one.

An atom was "the thing that cannot be cut". That is what the Greek word means. Now something came out of it, and the same something came out of every substance that he tried. So the first thing to give up was the atom without parts. Thomson called the particles corpuscles. We call them [electrons]{.idx}.

## What is left over? {#sec:nuc-what-is-left}

An atom as a whole has no charge. Take a negative particle out, and what stays behind is positive. If the electron is as light as it looks, then nearly all of the mass stays behind too. So where in the atom are the positive charge and the mass?

@fig:nuc-plum-pudding-question shows two answers. In answer A the positive charge fills the whole atom like a cloud, and the electrons sit inside it. This was the atom of Thomson in the years before 1911 [@rutherford1911]. In answer B the positive charge is all in one place, and the electrons are far out around it.

::: figure fig:nuc-plum-pudding-question {fig=p1-04-plum-pudding-question width=0.85}
Where is the positive charge? Both atoms are neutral, both have the same size and the same six electrons. The number six is only for the drawing, and nothing is to scale.
:::

Answer A sounds more reasonable. In answer B, what stops the electrons from falling into the middle? Nobody had an answer to that, and you will have to wait for it until Chapter 6. A ray in a tube cannot decide between A and B, because it shows you only what comes out. To learn about the inside you have to shoot something in.

::: check chk:a-ray-that-bends
1. The shadow of the cross is sharp. What does this say about the ray, and what does it not say?
2. A tube has the upper plate positive, and the ray bends down. What is the sign of the charge of this ray?
3. You double the voltage between the plates and change nothing else. What happens to the shift of the spot? And what must you do with the magnetic field to bring the spot back to the middle?
4. A friend says: "Thomson weighed the electron." What did he measure, and what is still missing?
:::
