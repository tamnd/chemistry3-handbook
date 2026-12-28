---
title: A Short Note Is Wide
---

## Counting waves {#sec:wid-counting-waves}

How do you measure the tone of a sound? In the end you count. You count the swings in one second, and the number is the frequency. If the sound lasts for ten seconds, you count for ten seconds and divide by ten.

Now a sound lasts for a tenth of a second. You count 100 swings. Or were it 100 and a half? The sound stops, and nobody can tell you where the next swing would have ended. So the tone is 1000 Hz, or 1005, or 995. All of these fit into the short sound. It has no exact tone, and this is not your fault. There is not enough of it.

Turn this into a rule. If you can miss about half a swing in the time $t$, the frequency is unsure by about $1/(2t)$ to each side. *Ten times as long, ten times as sharp.*

::: figure fig:wid-cut {fig=p5-10-cut-the-wave width=1 interactive=cut-the-wave}
A wave that dies, and the tones in it. The wave has 10 swings in each of our units of time. Read the life of the swing beside the wave, and the width beside the hill. Computed.
:::

You have seen the exact form of the rule in F1 Chapter 10. A swing that falls as $\mathrm{e}^{-t/\tau}$ has a peak with the width $1/(\pi\tau)$ (@eq:wav-width). In @fig:wid-cut you can change the life and watch the peak. It never moves. It only gets wider and lower.

Before we use this for molecules, one word needs a meaning that everybody shares.

::: definition def:wid-line-width (Line width)
The **line width** $\Gamma$ is the full width of a line at half of its height, from the left side to the right side. The height is that of the [[absorbance]], counted from the ground below the line.
:::

Some books count from the middle to one side and call that the width, or the half width. Then all numbers are smaller by a factor of two. So when you take a width from a table, look first which one it is. In this book it is always the full one.

## A molecule rings too {#sec:wid-molecule-rings}

What does a molecule have to do with a ringing glass? In Chapter 2 light shook a mixture of two states, and the charge of the molecule swung to and fro. While it swings, it takes light or gives light, and the wave of this light goes on as long as the swing does.

In empty space, far from all others, a molecule in an upper state falls by itself after some time (@fig:wid-life-scale). Nobody knows when. Only the crowd has a rule: after the time $\tau$ the share 1/e, or 37 percent, is still up. This $\tau$ is the *life* of the state. It counts molecules, and so it counts energy.

The swing has another life. The energy of a swing goes with the *square* of its size. That is so for a glass, for a spring and for a wave. If the energy has fallen to a quarter, the swing is still at one half. So the swing dies more slowly than the energy.

::: law law:wid-swing-lives-twice (The swing lives twice as long) {evidence=lab:wid-ring-and-touch lean="none: the square of an exponential, one line of algebra"}
When nothing but the loss of energy disturbs it, the swing falls to 1/e in the time
$$ \tau_\mathrm{s} = 2\tau, $$ {#eq:wid-twice}
where $\tau$ is the life of the energy.
:::

The reason takes one line. The swing goes as $\mathrm{e}^{-t/\tau_\mathrm{s}}$, its square goes as $\mathrm{e}^{-2t/\tau_\mathrm{s}}$, and this square must be $\mathrm{e}^{-t/\tau}$.

F1 calls the life of the swing $\tau$, because there it was the only one. Here we have both, and so each formula has to say which one it means. This factor of two is the most common slip of the whole subject. It is worth a circle in your notebook.

::: law law:wid-life-and-width (Life and width) {evidence=lab:wid-ring-and-touch lean="none: an improper integral of a complex exponential; the library Mathlib has it"}
A state whose energy lives for the time $\tau$, and which nothing else disturbs, gives a line with the width
$$ \Gamma = \frac{1}{\pi c\,\tau_\mathrm{s}} = \frac{1}{2\pi c\,\tau} $$ {#eq:wid-life}
in waves per centimetre, if $c$ is in centimetres per second. In hertz it is $1/(\pi\tau_\mathrm{s}) = 1/(2\pi\tau)$. The widening of a line by a short life is called **lifetime broadening**.
:::

::: figure fig:wid-life-scale {fig=p5-10-life-and-width-on-one-scale width=1}
The life of the energy and the width that belongs to it, from 10 fs to 10 ms. Both scales are logarithmic, so the law is a straight line. Three cases of this chapter are marked. Calculated from the law.
:::

::: example ex:wid-one-picosecond (Three lives)
A molecule falls apart about 1 ps after the light has lifted it. An excited molecule in a solution shines and lives 1 ns. A molecule of hydrogen chloride that shakes in empty space keeps its energy for about 26 ms, as you can compute from the numbers of Chapter 2. How wide are the lines?

**Solution.** With $c = 2.998\times10^{10}$ cm/s and $\tau = 10^{-12}$ s:
$$ \Gamma = \frac{1}{2\pi\times \qty{2.998e10}{}\ \mathrm{cm/s}\times 10^{-12}\ \mathrm s} = \qty{5.3}{}\ \mathrm{cm^{-1}}. $$
You need this only once. A thousand times the life gives a thousandth of the width: 0.0053 cm⁻¹ for 1 ns. And 26 ms is $2.6\times10^{10}$ times 1 ps, so the width is $2\times10^{-10}$ cm⁻¹.

*Look at the last number.* The line stands at 2886 cm⁻¹. It is as sharp as if you knew the way around the Earth to within a few micrometres. No line in this book is ever seen as sharp as that. So something else must make them wide, and we have three more suspects.
:::

Is there a deeper reason for the law? You know it from Q1. A state that lives for ever has one exact energy. A state that dies is no such state. It is a mixture of energies, and the shorter it lives, the wider the mixture must be. If you put $E = hc\tilde\nu$ into the law, you get $\Delta E\cdot\tau = h/(2\pi)$. Many books call this the uncertainty of energy and time. For us it is enough to say it as in the beginning: *there is not enough wave to know its colour.*

## Read a life from a line {#sec:wid-read-a-life}

The law works in both directions, and backwards it is a stopwatch for things that no clock can follow. A line has a width of 53 cm⁻¹. If the life is the only reason, the state lives 0.1 ps, and that is about the time in which a bond of hydrogen chloride shakes nine times.

The words *if the life is the only reason* carry the weight. Each other reason adds width. So a width always gives you a *shortest* life: the state lives at least so long. You can never read from a wide line that a state must be short-lived, before you have looked at the other three.

::: check chk:wid-which-lives-longer
Two lines of one gas are drawn on one scale (@fig:wid-check-lives). Nothing but the life makes them wide. Which state lives longer, and by what factor?
:::

::: figure fig:wid-check-lives {fig=p5-10-check-which-lives-longer width=0.85}
Two lines on one scale, both drawn to the same height. The numbers are invented.
:::

If you have built the spectrum of a decay in F5 Chapter 7, you have already met this law from the other side. There a file held a signal that faded, and the program made a line out of it. In Chapter 12 a mirror in a machine will do the same, and there the wave is cut by a person who switches the machine off.
