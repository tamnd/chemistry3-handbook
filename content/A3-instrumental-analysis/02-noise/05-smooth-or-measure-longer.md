---
title: Smooth, or Measure Longer
---

## The button with the wave {#sec:noi-smooth}

Each program of an instrument has a button that makes a line smooth. You press it, and the fur is gone. No minute was spent, no photon was added. Where did the noise go?

The simplest filter is a moving mean. The program takes a window of, say, nine neighbouring points, computes their mean and writes it in the middle. Then it moves the window by one point and does it again. The noise falls by $\sqrt{9} = 3$, just as with nine readings. But they are not nine readings of the *same* thing. Beside the top of a peak the curve is lower than at the top. The window takes these lower points into the mean, and so the peak loses height (@fig:noi-smooth).

::: figure fig:noi-smooth {fig=a3-02-smoothing-eats-a-peak width=1}
One narrow peak on a trembling line, and what windows of 3, 9 and 27 points make of it. The true height is 100. The peak is 9.4 points wide at half its height. Simulated.
:::

| Window, points | Noise is divided by | Height that is left |
| ---: | ---: | ---: |
| 1 | 1.0 | 100 % |
| 3 | 1.7 | 98 % |
| 5 | 2.2 | 94 % |
| 9 | 3.0 | 83 % |
| 27 | 5.2 | 37 % |

(For a bell-shaped peak that is 9.4 points wide at half its height.)

Look at the last line. The screen shows a calm and rounded hill. It is two thirds too low, and nothing in the picture says so. A smooth line does not look like a doubtful one.

*So is the filter of no use?* It helps you to *find* a peak: with nine points the ratio of height to noise is 2.5 times as good as before. It hurts you when you want to know how *high* the peak is. Three rules keep you safe:

- Keep the window under half the width of the narrowest peak. Then the height loses about 6 percent at most.
- Do the same to the standards as to the sample. Then both lose the same share.
- Keep the raw record, and write down what the filter did.

The *area* of a peak does not suffer. What the filter takes from the top it puts down at the sides. This is one more reason to measure areas, as F5 does.

## No new light {#sec:noi-no-new-light}

Smoothing and measuring longer both take a mean. What is the difference?

If you measure four times as long, four times as many photons come in. If you smooth over four points, the same photons are shared out in another way. You pay for the calm line with your eye for narrow things. Sometimes this is a good bargain, for a wide band has no narrow things. But *smoothing brings no new light*.

There is a second price. After a filter the neighbours know each other. If you now take ten neighbours from the smooth line and compute their standard deviation, you get a small and flattering number. It says nothing about your sample.

## Light on, light off {#sec:noi-chop}

Slow noise and drift are strongest where all is slow. So why measure there? Put a wheel with holes into the beam. It turns, and the light goes on and off some hundred times in a second (@fig:noi-chop). Now the signal is not a level any more. It is a *change*, in step with the wheel. The program adds each reading with the light on and subtracts each one with the light off.

::: figure fig:noi-chop {fig=a3-02-chopped-light width=1}
Above: the detector sees the light go on and off, on a base that wanders. Below: the difference of each "on" and the mean of its two neighbours "off". The wandering is gone, and only the noise that is faster than the wheel is left. Simulated.
:::

You know this trick. It is blank, sample, blank, some hundred times in a second. Whatever is slower than the wheel drops out: the drift, the flicker noise, even the lamp of the room if it does not swing in step. In the picture of @fig:noi-by-frequency the signal has been moved from the steep slope at the left to the level floor at the right [@wikipediaflickernoise2026]. An amplifier that counts only what changes in step is called a [lock-in amplifier]{.idx} [@wikipedialockin2026].

What stays is the noise of the count. It has all frequencies in it, and no wheel can leave it behind. There is rain on the roof at each speed of the wheel.

## What to do, in which order {#sec:noi-order}

You have met many tricks. Here they are in the order in which they are worth trying.

1. **Look at the record,** in the order of time. Is it fur, waves or a walk?
2. **More light,** or more sample. It is the only thing that lifts the signal out of the rain.
3. **A blank near the sample:** before and after, or beside it in a second beam.
4. **Repeats,** up to the best number, and then a new blank.
5. **A narrow band or a filter,** as long as nothing narrow is lost.

Steps 2 and 4 look alike, and they are not. Suppose that a detector gets 100 electrons per second from the light and 900 from the dark. In ten seconds this makes a signal of 1,000 on a noise of $\sqrt{10\,000} = 100$, so $S/N = 10$. Twice the *time* gives $S/N = 14$. Twice the *light* gives $2000/\sqrt{11\,000} = 19$. If the dark is the enemy, a photon more is worth more than a second more. Without the dark current the two are worth the same.
