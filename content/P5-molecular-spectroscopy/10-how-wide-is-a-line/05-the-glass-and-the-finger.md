---
title: The Glass and the Finger
---

**Not yet tested by a person.** We planned this lab on paper. The numbers in the drawing are computed, and nobody has tapped the glass for us yet.

## The question {#sec:wid-glass-question}

You tap a glass, and an app on a telephone shows which tones are in the sound. Then you tap it again, and a finger touches it at once. What happens to the peak? Does it move to another tone, does it get wider, or both?

Write your forecast before you start: the peak moves by ______ Hz, and it gets ______ times as wide.

::: lab lab:wid-ring-and-touch (Ring and touch) {kind=home kit=kitchen,pharmacy adult=true materials="drinking-glass 1 piece, paper 1 piece, safety-glasses 2 pieces"}

You need a plain drinking glass with a thick wall, a wooden spoon, a towel, safety glasses, paper and a pencil. You also need a telephone with a free app that shows the spectrum of a sound. The app must have a scale in hertz, and it is best if it can hold the picture still. It needs the microphone and nothing else, so say no when it asks for more. The work takes half an hour.

::: safety

Read this first, with everybody who is in the room. The danger is broken glass.

- **Who is there:** an adult sits at the table the whole time. No child under six years and no animal is in the room until all is put away.
- **The glass:** it is thick and empty, and it has no stem, no crack and no chip. Look at it against the light first. It is as warm as the room, so it does not come fresh from hot water or from the fridge.
- **The place:** it stands on a folded towel, away from the edge of the table. Nobody holds it.
- **The tap:** only with the wooden spoon, softly, on the side of the glass. No tap is harder than the first one.
- **The finger:** it touches the outside, near the rim. It never touches the edge itself.
- **A dull or rattling sound ends the lab.** The glass may have a crack then, and nobody uses it again. An adult wraps it in paper and puts it into the household waste.
- **Safety glasses:** everybody at the table wears safety glasses, from the first tap to the last.
- **Shoes:** nobody in the room is barefoot.
- **If the glass breaks,** everybody steps back. An adult with shoes and thick gloves takes the pieces up, wraps them in paper and puts them into the household waste.
- **A cut:** look first whether glass is in it. If not, press a clean cloth on it until the bleeding stops. If glass is in it, leave it there, do not press on it, and get medical help at once. A large or deep cut, or one that does not stop bleeding, needs medical help at once too [@nhscuts2026].
- **Glass in an eye:** nobody rubs, and nobody takes out a piece that sticks. Get medical help at once [@nhseye2026].
- **The sound stays low.** The telephone lies on the table beside the glass, and nobody holds it to the ear while the glass rings.
- **Throw away:** nothing is left over when the glass stays whole. A cracked or broken glass goes into the household waste, wrapped in paper, and never into the glass bank or loose into the bag.
- **Two numbers:** write them here before you start. Emergency: ______ Poison centre: ______

:::

::: figure fig:wid-lab-glass {fig=p5-10-lab-glass-free-and-touched width=1}
The glass stands on a folded towel, and the telephone lies beside it. On the left the glass rings freely. On the right a finger touches the outside near the rim, right after the tap.
:::

1. Put the telephone beside the glass and start the app. Be quiet, and look at the picture of the room. Which peaks are there without the glass? Write them down.
2. Tap once, softly, and let the glass ring. Hold the picture. Write down the place of the highest new peak. A glass has several tones, and we follow only this one.
3. Read its width at half of its height. If the app shows decibels, read it 3 dB below the top. That is half of the power, and our formulas mean this width.
4. Listen: how long can you hear the glass? Count the seconds.
5. Now two persons, or two hands: one taps as softly as before, and a finger of the other hand comes to the outside near the rim right after the tap and stays there. Hold the picture. Write down the place and the width of the same peak.
6. Do steps 2 to 5 three times. Use the same place for the tap and the same place for the finger.

| Try | Free: place, Hz | Free: width, Hz | Heard, s | Touched: place, Hz | Touched: width, Hz |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

**Afterwards.** If the glass has rung to the end without a rattle, it goes back to the kitchen. The towel is shaken out over a bin. Then small children and animals may come in again.

:::

## Compare {#sec:wid-glass-compare}

::: figure fig:wid-lab-sound {fig=p5-10-lab-two-spectra-of-sound width=1}
What we expect, computed for a tone of 1000 Hz whose swing falls to 1/e in 0.5 s and in 0.02 s. Each peak is drawn to its own full height. Your tone will be another one.
:::

::: example ex:wid-glass (From the ring to the width)
The swing of a free glass falls to 1/e in 0.5 s, and that of a touched one in 0.02 s. How wide are the two peaks?

**Solution.** We hear a swing, so we use $\tau_\mathrm{s}$ and hertz:
$$ \Gamma = \frac{1}{\pi\tau_\mathrm{s}} = \frac{1}{\pi\times\qty{0.5}{}\ \mathrm s} = \qty{0.6}{}\ \mathrm{Hz}, \qquad \frac{1}{\pi\times\qty{0.02}{}\ \mathrm s} = 16\ \mathrm{Hz}. $$
*The finger makes the peak 25 times as wide, and it makes the ring 25 times as short.* Both times are guesses for a thick glass. Yours may be shorter.
:::

Now to your own table.

- *Did the place move?* A little, perhaps. The finger adds some mass to the glass, and a heavier thing swings more slowly. But the main change should be the width.
- *Is the free peak as thin as that?* Hardly. An app listens for a short time, cuts the sound off and makes its spectrum. A piece of 0.2 s cannot show a peak thinner than about 5 Hz, whatever the glass does. So the width of your free peak is the width of the *app*. That is the fourth reason of this chapter, on your kitchen table (@sec:wid-window).
- *Does the ear agree?* A swing that you can follow down to a thousandth of its first size has lived for seven times $\tau_\mathrm{s}$. Divide your seconds by seven, compute the width, and compare it with what the app says.

**If it goes wrong.** You see no peak: tap nearer to the rim, as softly as before, or take a glass with a thicker wall. You see many peaks: follow the one that is still there after the others have gone. The touched peak is not wider: the finger came too late, or it lay too lightly on the glass.

**Change one thing.** Lay a small piece of cloth on the outside in place of the finger. Will the peak get wider or narrower than with the finger? Say it first.
