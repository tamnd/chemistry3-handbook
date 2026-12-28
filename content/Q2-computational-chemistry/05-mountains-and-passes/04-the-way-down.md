---
title: The way down
---

You have found a pass. The list shows one letter i, and the picture looks like the reaction that you had in mind. Can you write the paper now? Not yet. A pass is a gate between two valleys, and so far you know the gate and nothing else. In this section we go through it, first to one side and then to the other.

## Let it run {#sec:sad-let-it-run}

Stand on the pass and take a small step along the direction in which the ground falls. Now there is a slope, and you can follow it. Go a short piece against the slope, look at the new slope, go again. This is the plain walk of @alg:min-steepest with small steps of equal length. It ends in a valley. Then go back to the pass and start to the other side.

::: figure fig:sad-both-sides {fig=q2-05-way-down-both-sides width=1}
The steepest way down from the high pass of the test surface, to both sides. One way ends in the left valley and the other in the middle one. There is a dot after each piece of 0.1.
:::

::: definition def:sad-irc (Way down from a pass) {concept=intrinsic-reaction-coordinate lean="none: a definition, with nothing to prove"}
The steepest way down from a pass to both sides, drawn in coordinates in which each length is multiplied by the root of the mass of its atom, is the **intrinsic reaction coordinate**. Programs shorten the name to IRC. The place on it is given by the length of the way, counted from the pass.
:::

The name is from Kenichi Fukui. In his Nobel lecture of 1981 he called it "the centre line of the reaction path, so to speak" [@fukui1981lecture]. And why the root of the mass? "Steepest" depends on the ruler. If you draw the map in centimetres along $x$ and in feet along $y$, the steepest way looks different. With the masses there is one ruler that nature herself uses: the same push moves a light atom farther than a heavy one. On the test surface nothing has a mass, so there we use the map as it is.

Here is the walk as a program. It feels the slope at the start of a piece, goes *half* the piece, and feels again. Then it takes the whole piece with the slope of the middle. This small care keeps it on the line in a curve.

```go file=examples/Q2/pass/pass.go region=down
// Down follows the steepest way from a pass, in pieces of the same length.
// The side is +1 or -1. It stops when the height does not fall any more.
func Down(top place, side, piece float64) (path []place) {
    soft, _ := Split(top)
    p := top.Plus(soft.Times(side * piece))
    path = []place{top, p}
    for {
        height, slope := surface.At(p)
        half := p.Plus(slope.Times(-piece / 2 / slope.Long()))
        _, slope = surface.At(half)
        next := p.Plus(slope.Times(-piece / slope.Long()))
        if h, _ := surface.At(next); h >= height {
            return path
        }
        p = next
        path = append(path, p)
    }
}
```

For the two passes that the walker has found, it prints this:

```text
pass (-0.8220, 0.6243)
  down to the left valley, 1.03 long
  down to the middle valley, 0.80 long
pass (0.2125, 0.2930)
  down to the middle valley, 0.33 long
  down to the right valley, 0.53 long
```

Now you can draw the picture that every chemist knows: the height against the length of the way (@fig:sad-profile). It is no sketch any more. Each point of the line is a place on the land.

::: figure fig:sad-profile {fig=q2-05-profile-of-the-way width=1 interactive=profile-of-the-way}
The height along the way from the left valley over the high pass to the middle one, and on over the low pass to the right one. On a screen you slide along the line and see the place on the map.
:::

## It ends in another valley {#sec:sad-another-valley}

The program needs no opinion about where the way should end. That is its worth.

::: example ex:sad-wrong-gate (A gate to the wrong place)
*A student wants the pass from the left valley to the right one. She takes the straight line between them. Its highest point is at (−0.196, 1.008) with the height 12.7. From there she lets the program search, and after ten steps it settles with one curvature below zero. She writes, "Left to right, barrier 106.0." Is it right?*

*First proof.* One curvature below zero: it is a pass.

*Where is it?* The place is (−0.8220, 0.6243), the high pass.

*The way down.* One side ends in the left valley, as she wished. The other one ends in the *middle* valley (@fig:sad-another). She has never named this valley, and perhaps she did not know that it exists.

*So the trip has two passes.* From left to right it goes left, high pass, middle, low pass, right. The second climb is 8.5.

*What is still right?* The number 106.0 is the highest climb of the trip, so the slow part is the one that she found. But her sentence is wrong. There is no pass "from left to right", and there is a place in between where something can stay for a while.
:::

::: figure fig:sad-another {fig=q2-05-lands-in-another-valley width=1}
What the student drew, and what the way down says. Above, one hill between two valleys. Below, two hills with a third valley between them.
:::

With molecules this happens often. The pass of a turn looks like the pass of a reaction. A proton goes to the wrong neighbour. A product is only the first of three valleys, and in the real product the groups have turned a little further. Nobody sees it in the list of waves. The way down shows it at once.

## Three proofs {#sec:sad-three-proofs}

What do you need before you may say, "This is the pass of my reaction"? Three stamps on one sheet (@fig:sad-proofs).

::: law law:sad-three-proofs (Does it belong?) {evidence=lab:sad-which-is-the-pass lean="none: a rule for the report of a calculation"}
A pass belongs to a reaction if all three hold:

1. The slopes are zero and exactly one wavenumber is imaginary.
2. In its motion the right atoms move, those whose bonds change in the reaction.
3. The way down ends in the valley of the start on one side and in the valley of the product on the other.
:::

::: figure fig:sad-proofs {fig=q2-05-three-proofs width=1}
Three stamps for one pass: the list, the arrows, the two ways down.
:::

The first proof costs one Hessian. The second one costs a look, because the program prints the motion with the list. The third one is the dearest. For a molecule the way down takes many tens of calculations of the slope, but nothing else can take its place. If you cannot pay for the whole way, go a few steps to both sides and let the plain optimizer do the rest. It usually comes down into the same valleys. It is a proof with a small hole, so write down that you did it this way.

::: misconception mis:sad-one-wave (One imaginary wave proves the reaction)
"There is one imaginary frequency, so this is the transition state of my reaction." The first half says that it is *a* pass. A molecule of ten atoms has many of them, most of them for turns and flips. The list does not know what you were looking for. We found no study about how common this idea is. When you read a paper, look for the sentence about the way down (@sec:sad-three-proofs).
:::

## Beside the way {#sec:sad-beside}

The steepest way is a line on a map. Is it the way that a molecule takes? Let a ball without friction start on the high pass with a gentle push (@fig:sad-beside).

::: figure fig:sad-beside {fig=q2-05-side-of-the-way width=1}
Two balls start on the high pass with a gentle push, one to each side. The thin black line is the steepest way. The balls have mass 1 and no friction. Computed for the test surface.
:::

At first it follows the line. Then the line turns, and the ball does not. It has gained speed, and speed goes straight on. To the left it swings from one wall of the valley to the other and gets as far as 0.55 from the line. To the right it is stranger still. It runs through the middle valley without a stop, past the low pass and down into the right valley. The gate at the low pass is 31.6 units lower than its start, so nothing holds it back.

The steepest way is the path of a ball in thick honey. It stops at each moment and starts again. A real molecule has no honey around it, and in a gas nobody takes its energy away for a long time. For many reactions the difference is harmless, because each valley is deep and its walls send the molecule back often enough. When it is not harmless, you need the picture of Volume O3: balls that run over a land (@def:dyn-trajectory), and a valley that behaves as if it had not been there (@sec:dyn-twins).

So use the way down for what it can do. It proves which valleys belong together, and it gives a clean axis for a drawing. It is no film.

::: check chk:sad-way-down
1. A program goes down from a pass to one side and finds your starting molecule. Why must it also go down the other side?
2. Look at @fig:sad-check-belongs. Which of the two passes belongs to the change from P to Q?
3. Why do people multiply the lengths by the root of the mass?
4. The axis of a profile is "length of the way". A friend reads it as time. What do you tell him?
:::

::: figure fig:sad-check-belongs {fig=q2-05-check-does-it-belong width=1}
Two passes, X and Y, and the way down from each of them on both sides. The land is invented.
:::
