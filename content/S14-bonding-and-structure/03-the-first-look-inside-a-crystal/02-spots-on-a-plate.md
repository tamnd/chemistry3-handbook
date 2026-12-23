---
title: Spots on a plate
---

Laue had an idea, but he needed people who could work with X-rays. His older colleagues had doubts. He said later that it took "a certain amount of diplomacy" until Walter Friedrich and Paul Knipping were allowed to do the experiment [@laue1920, pp. 351 and 352]. They did it, and it worked.

## The set-up of 1912 {#sec:brg-the-set-up-of-1912}

Look at @fig:brg-set-up-of-1912. A tube gives X-rays. A small hole in lead lets a thin beam through. The beam hits a crystal, and behind the crystal stands a photographic plate in a dark box.

::: figure fig:brg-set-up-of-1912 {fig=s14-03-set-up-of-1912 width=1}
The experiment of Friedrich and Knipping in our drawing. Most of the beam goes straight on. What else arrives at the plate?
:::

The first crystal was copper sulfate, because large blue pieces of it are easy to get. They did not turn it in any special way. The plate showed the thick spot of the straight beam, and round it some other spots [@laue1920]. Then they took a crystal with a more regular form, zinc sulfide, and set it straight. @fig:brg-laue-spots shows the kind of pattern that such a crystal gives.

::: figure fig:brg-laue-spots {fig=s14-03-laue-spots width=0.7}
The spots of a cubic crystal with the beam along an edge of the cube. We computed the places with the rule of @sec:a-mirror-of-layers. It is a drawing and not the photograph of 1912. Turn the page by a quarter: what changes?
:::

A quarter turn changes nothing, and a cube looks the same after a quarter turn too. So the pattern has to do with the crystal and not only with the rays. But how does a crystal make *spots*?

## Two waves in step {#sec:brg-two-waves-in-step}

Two people push a child on a swing. If they push at the same moment, the swing goes high. If one pushes forward while the other pulls back, nothing happens. Waves do the same, as @fig:brg-two-waves-in-step shows.

::: figure fig:brg-two-waves-in-step {fig=s14-03-two-waves-in-step width=1}
Two equal waves meet. On the left they are in step, and the sum is twice as high. On the right the second one is half a wave late, and the sum is nothing.
:::

*In step* means that hill meets hill. The waves are in step when one of them is late by one whole wave, or by two, or by any whole number. When it is late by half a wave, hill meets valley, and they put each other out.

Now think of a million waves, each one from an atom of its own. In most directions they arrive with all kinds of delay. Some give a hill and others a valley, and the sum is nothing. Only in a few directions are they *all* in step. There the sum is large. That is a spot.

You can see this with light tonight. Never do it with the Sun or with a laser, because cloth does not protect your eyes. Look at a street lamp far away through a fine curtain or an umbrella (@fig:brg-lamp-through-cloth).

::: figure fig:brg-lamp-through-cloth {fig=s14-03-lamp-through-cloth width=1}
A street lamp seen with the bare eye, and the same lamp seen through fine cloth. The threads of the cloth are much closer together than you can see from where you stand. This is a drawing: we look for a person who takes the photograph.
:::

The lamp gets a cross of small lamps with coloured edges. The threads run in two directions, and the cross has two arms.

## Finer steps, wider spots {#sec:brg-finer-steps-wider-spots}

Take a clear film with fine lines, all at the same distance. We call this distance the *step*. Light goes through between the lines. What happens to the spots when the steps get smaller? Guess first. Then look at @fig:brg-finer-steps-wider-spots.

::: figure fig:brg-finer-steps-wider-spots {fig=s14-03-finer-steps-wider-spots width=1 interactive=finer-steps-wider-spots}
Red light through three films. The steps are 4000, 2000 and 1000 nm. On the web page you change the step yourself.
:::

The spots go *apart*. This surprises most people, so here is the reason. Look at the small triangle in @fig:brg-one-wave-late. The light from one gap must be one whole wave later than the light from the next gap. If the gaps are close together, you must look far to the side before the way is longer by one whole wave.

::: figure fig:brg-one-wave-late {fig=s14-03-one-wave-late width=1}
Light from two gaps goes in the same direction. The marked piece is the longer way of the lower ray. When it is one wavelength long, the two rays are in step.
:::

The triangle has a right angle. Its long side is the step, and the side opposite the angle is one wavelength. So

$$ \sin(\text{angle}) = \frac{\text{wavelength}}{\text{step}}. $$

::: example ex:brg-angle-of-the-film (Red light through a film)
A film has 500 lines in each millimetre. At which angle does red light of 630 nm have its first spot?

The step is 1 mm divided by 500, so it is 2000 nm. The sine of the angle is
$$ \frac{630}{2000} = \qty{0.315}{}. $$
That is an angle of 18.4°. With steps of 1000 nm the sine would be 0.63, and the angle 39.1°.
:::

@fig:brg-two-films shows it for one lamp and two films. The film with the finer lines throws the colours farther out.

::: figure fig:brg-two-films {fig=s14-03-two-films width=1}
One white lamp through a film with 300 lines and through one with 600 lines in each millimetre. In each picture red stands farthest out. Why? (A drawing with computed places.)
:::

You will measure this yourself in @lab:brg-light-through-a-film. There you find a step that you cannot see, from an angle that you can.

::: check chk:brg-which-grid
@fig:brg-check-which-grid shows the spots of one lamp through three films, A, B and C. Which film has the finest lines? And what happens to all three patterns if the lamp is blue and not red?
:::

::: figure fig:brg-check-which-grid {fig=s14-03-check-which-grid width=1}
For @chk:brg-which-grid. The lamp and the wall are the same in all three cases.
:::

Now read the rule backwards. The wavelength is known, the angle is measured, and the step comes out. A pattern of spots is a ruler for things that nobody can see. With light you measure lines on a film. With X-rays you measure atoms.

::: definition def:brg-x-ray-diffraction (X-ray diffraction) {lean="none: a definition, with nothing to prove"}
When X-rays go through a crystal, the waves from its atoms are in step in a few directions only. This is called **X-ray diffraction**. The angles of these directions tell the distances in the crystal.
:::
