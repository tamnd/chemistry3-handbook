---
title: Exercises
---

No problem needs a computer, and a pocket calculator is enough for all of them. All readings, peaks and records here are invented or computed for the problems. The red light has the wavelength 632.8 nm, as in @sec:fou-ruler.

## First steps

::: exercise exr:fou-four-numbers {level=1 kind=computation}
The four readings are $3, 1, -1, 1$.

(a) Ask the four questions: 0, 1, 2 and 3 turns. The waves are $1,1,1,1$, then $1,0,-1,0$, then $1,-1,1,-1$, and for 3 turns again $1,0,-1,0$. Why can we leave out the second shadow here?

(b) Which waves are in the readings, and how high are they? For 0 turns and for $N/2$ turns the height is the sum divided by $N$, and not by $N/2$.

(c) Test your answer. Add the waves and compare with the readings.
:::

::: exercise exr:fou-which-looks-slow {level=1 kind=computation}
An instrument reads 50 times in a second.

(a) What is the half rate?

(b) How many turns per second do waves with 20, 30, 45, 55 and 70 turns seem to have?

(c) Which of them seem to go backwards?

(d) In the spectrum there is a line at 20 turns. Name the three slowest waves that could have made it.
:::

::: exercise exr:fou-length-for-width {level=1 kind=computation}
The path difference grows by 0.5 cm in a second, and each record goes from $-L$ to $L$.

(a) You are content with lines that are 4 per centimetre wide, with a hard end. How long is $L$, and how far does the mirror go to each side?

(b) Now you want the same width with the window of Hann. How long is $L$, and how many readings are there on one side, one for each wave of the red light?

(c) For a gas you want a width of 0.1 per centimetre with the window of Hann. Compute $L$, the way of the mirror and the number of readings on one side.

(d) How long does one scan last in (b) and in (c)?
:::

::: exercise exr:fou-which-window {level=1 kind=context views=true}
Use the table in @ex:fou-windows and @fig:fou-three-windows.

(a) You look for a trace of a gas. Its line should have 1 percent of the height of a strong line, and it stands $5/L$ away from it. Which windows can show it?

(b) Two lines of equal height stand $0.8/L$ apart. Which window can part them?

(c) You change from the box to the window of Hann. Say for each of the three views in @fig:fou-three-views what changes: the instrument on the table, the molecules in the beam, the record of the detector. Where does the change happen?
:::

## One more idea

::: exercise exr:fou-why-a-mirror {level=2 kind=derivation}
In @fig:fou-mirror-half the right half repeats the left half. Find out why.

(a) Put $N - j$ in the place of $j$ in @eq:fou-dft. Which part of the angle is made of full turns only?

(b) So $Y_{N-j}$ is made of the same arrows as $Y_j$, turned the other way round. Show that the two have the same length, if all readings are plain numbers.

(c) How many different lengths can 1024 plain readings give? And 1023?

(d) The hum of ethanol in F1 has an arrow for each reading, and not a plain number (@sec:wav-in-and-out). Is there still a mirror?
:::

::: exercise exr:fou-scans-ten-times {level=2 kind=estimation}
One scan takes 1.5 s. The noise in its spectrum is 2 percent of the height of the axis, and the line that you look for has 0.5 percent.

(a) How many scans make the noise ten times smaller, and how long does it take?

(b) You believe in a line when it is five times as high as the noise. How many scans do you need?

(c) You have the result of (a) and want to go down by another factor of ten. How long do you measure now? What else will happen in this time?
:::

::: exercise exr:fou-mean-by-hand {level=2 kind=computation}
A detector gives the readings $2, 3, 2, 4, 12, 4, 3, 2, 3$.

(a) Smooth them with the mean of five points. How many numbers come out?

(b) Smooth only the middle reading, with the mean of three points and with the parabola through five.

(c) The reading at the top was a spark, and the true value was 4. What do the three ways make of the spark? Which of them says that something is wrong?
:::

::: exercise exr:fou-area-stays {level=2 kind=derivation}
A row of readings has a peak in the middle and only zeros near both ends.

(a) Each reading is divided by 5 and given to five places in the mean of five points. Show that the sum of all the numbers stays the same.

(b) Show it for the parabola with the weights $-3, 12, 17, 12, -3$ over 35. Which property of the weights do you need?

(c) The noise after a smoothing is the old noise times the root of the sum of the squares of the weights. Compute this number for both.

(d) Somebody proposes the weights $1, 2, 3, 2, 1$ over 10. What happens to the area?
:::

::: exercise exr:fou-hum-of-mains {level=2 kind=context}
@fig:fou-problem-hum shows a record of a column in a laboratory, read 1000 times in a second for 2 s. There is a peak, and on top of it a fine, regular wobble.

(a) Count the swings in the small window. How many turns per second has the wobble? Where in the laboratory could it come from?

(b) You make a transform of all the 2000 readings. For which $j$ do you expect the wobble?

(c) To save space, a colleague reads only 45 times in a second. Where is the wobble now, and why is it worse there?

(d) Take the mean of 20 neighbours at 1000 readings per second. What becomes of the wobble? In some countries the mains makes 60 turns per second. Which number of neighbours works there?
:::

::: figure fig:fou-problem-hum {fig=f5-07-problem-hum-of-the-mains width=1}
For @exr:fou-hum-of-mains. The whole record, and a piece of 0.1 s of it. Computed, not measured.
:::

::: exercise exr:fou-one-bad-reading {level=2 kind=data views=true}
Somebody closed a door, and one of eight readings went wrong. All the others are zero: $0, 0, 0, 8, 0, 0, 0, 0$.

(a) Compute the length of all eight numbers $Y_j$. You need no table of waves for it.

(b) Now the same spark sits on the readings of @ex:fou-eight, on the fourth reading. For how many of the eight questions is the answer wrong?

(c) In a real spectrum such a spark makes a fine regular ripple over the whole axis. An analyst takes it for many small lines of a gas. Look at the three views of @fig:fou-three-views: in which of them is the fault, and in which do you see it?

(d) What is the best place to repair it: the record or the spectrum? How do you find it?
:::

::: exercise exr:fou-read-program {level=2 kind=computation}
Read the program.

```go file=examples/F5/cmd/07-fold/main.go region=main
func main() {
    rate := 100.0
    for _, turns := range []float64{60, 90, 130, 250} {
        for turns > rate/2 {
            turns = turns - rate
        }
        fmt.Println(turns)
    }
}
```

(a) What does it print? Go through it by hand, line by line.

(b) What does a minus sign in the output mean for the eye?

(c) Which slow wave does it get wrong, if you put $-70$ into the list? Add what is missing.

(d) The last number that it prints is the half rate itself. Take a wave with 50 turns that begins at zero, and read it 100 times in a second. What do the readings look like? What does this say about @law:fou-half-the-rate?
:::

::: exercise exr:fou-ethanol-hum {level=2 kind=data}
In F1 you met the hum of ethanol, 16,384 readings, one every 208.0 µs (@ex:wav-record). Each reading is an arrow. @fig:fou-problem-ethanol has a part of its transform, once from all the readings and once from the first 400.

(a) How long is the record? How many turns per second lie between two neighbours $j$ and $j + 1$?

(b) Read off the figure how far apart the four lines are. How many steps of $j$ is that?

(c) About how many readings do you need, so that the four lines can part? Compare with the 400.

(d) How many products does the plain way need for the whole record, and how many the fast way? Note that $2^{14} = 16{,}384$.
:::

::: figure fig:fou-problem-ethanol {fig=f5-07-problem-ethanol-hum width=1}
For @exr:fou-ethanol-hum. The group of four lines in the transform of the computed hum. The dots belong to all 16,384 readings, and the open rings to the first 400.
:::

## One step further

::: exercise exr:fou-hard-end {level=3 kind=derivation}
What happens to a wave that makes 4.5 turns in the record, and so falls between two questions? Take readings that are arrows, $y_n = \mathrm{e}^{\mathrm{i}2\pi pn/N}$, where $p$ is the number of turns and need not be whole.

(a) Show that $Y_j$ is a sum in which each arrow is the one before it, turned by the same angle $\alpha = 2\pi(p - j)/N$.

(b) Such a sum has the length $|\sin(N\alpha/2)/\sin(\alpha/2)|$. Derive it, or test it for $N = 2$.

(c) What do you get if $p$ is a whole number? And for $N = 16$ and $p = 4.5$, for $j = 4$, $5$, $6$ and $12$?

(d) By how many percent is the highest number too small, for a large $N$? By how many if you first add as many zeros as there are readings?
:::

::: exercise exr:fou-four-hours {level=3 kind=estimation}
A sample gives a weak line, and one scan of 10 s is much too noisy. There are three offers. *A:* the instrument in your room, for four hours. *B:* an instrument whose detector has half the noise, for one hour. *C:* your instrument for four hours, but with half the length of the record, so that a scan takes 5 s.

(a) Compute the noise for A and for B, in parts of the noise of one scan in your room.

(b) Compute it for C. When is C better than A, and what does it lose?

(c) The lamp loses 1 percent of its light in each hour. For which of the offers does this matter most, and what can you do about it?

(d) Which do you choose, and what must stand under the spectrum?
:::

::: exercise exr:fou-one-wavenumber-apart {level=3 kind=computation}
Two lines of equal height stand at 1600 and 1601 per centimetre.

(a) After which path difference have the two waves come into step again for the first time? Why is a record that ends at the half of it too short?

(b) With the box two equal lines at the distance $d$ show a clear dip if $d \cdot L$ is at least 0.74, and with the window of Hann if it is at least 1.16. (Clear means: the middle lies at 80 percent of the tops.) Compute $L$ and the number of readings on one side for both, one reading for each wave of the red light.

(c) To save work, somebody reads only at each fifth wave of the red light. Where do the two lines appear?

(d) Somebody has a record with $L = \qty{0.4}{cm}$, adds zeros up to 4 cm and sees one smooth hill with many points. He writes: "There is one line at 1600.5." What do you write back?
:::

::: exercise exr:fou-published-peak {level=3 kind=data}
An article (invented) says: "One reading each second. The curve was smoothed with a mean of 11 points." The figure shows two peaks. The first has the height 38.0 and is 12.7 s wide at half height. The second has the height 46.4 and is 20.4 s wide. This table tells what a mean of 11 points does to a bell of the height 1:

| Width before, points | Height after | Width after, points |
| --: | --: | --: |
| 7.1 | 0.639 | 11.5 |
| 9.4 | 0.758 | 12.7 |
| 11.8 | 0.831 | 14.3 |
| 14.1 | 0.877 | 16.2 |
| 18.8 | 0.927 | 20.4 |

(a) Find the width and the height that each peak had before.

(b) In the figure the second peak is higher than the first by a factor of 1.22. What was the factor before?

(c) Compare the areas in the figure and before. The area of a bell is $1.064$ times height times width.

(d) Suppose that the sentence about the smoothing were missing. What would a reader conclude from the figure? Write the sentence that a good article needs.
:::

::: exercise exr:fou-fast-four {level=3 kind=derivation}
Do the readings of @exr:fou-four-numbers once more, in the fast way.

(a) Split $3, 1, -1, 1$ into the even places and the odd places, and transform each pair. For two numbers $a$ and $b$ the transform is $a + b$ and $a - b$.

(b) Join them. The odd number for $j$ is turned by $j$ quarters of a turn with the clock, and that is a factor of $1$, $-\mathrm{i}$, $-1$ and $\mathrm{i}$. For $j = 2$ and $3$ you use the pairs again from their beginning. Why may you do that?

(c) Count the products of the plain way and of the fast one, with one product for each arrow that is turned or taken as it is.

(d) For which numbers of readings does the splitting work down to single numbers? What could a program do with 1000 readings?
:::
