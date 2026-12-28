// Command 09-first-run lets 108 balls of argon move for ten picoseconds, from the good
// order of a crystal and with a push of 400 K.
//
//	go run ./Q2/cmd/09-first-run 1 10
//	go run ./Q2/cmd/09-first-run 1 10 quiet
//
// The first number is the seed of the push, the second is the step in fs. With the word
// quiet the balls are then cooled to 85 K, and the program counts their pairs in shells.
package main

import (
	"fmt"
	"math"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/balls"
)

func main() {
	if len(os.Args) != 3 && !(len(os.Args) == 4 && os.Args[3] == "quiet") {
		stop("wanted a seed and a step in fs, as in: 1 10")
	}
	seed, err1 := strconv.ParseUint(os.Args[1], 10, 64)
	fs, err2 := strconv.ParseFloat(os.Args[2], 64)
	if err1 != nil || err2 != nil || !(fs >= 0.5 && fs <= 200) {
		stop(fmt.Sprintf("found the seed %q and the step %q; wanted a whole number and 0.5 to 200 fs", os.Args[1], os.Args[2]))
	}
	b := run(seed, fs)
	if len(os.Args) == 4 {
		quiet(b)
	}
}

// region run

func run(seed uint64, fs float64) *balls.Box {
	b := balls.Argon()
	b.Push(400, seed)
	pairs := b.Forces()
	steps := int(math.Round(10000 / fs))
	fmt.Println("time/ps    pairs   motion    total  T/K  order")
	for k := 0; ; k++ {
		motion, kelvin := b.Motion()
		if k%(steps/10) == 0 {
			fmt.Printf("%7.1f %8.1f %8.1f %8.1f %4.0f %6.2f\n", float64(k)*fs/1000,
				pairs, motion, pairs+motion, kelvin, b.Order())
		}
		if !(math.Abs(pairs+motion) < 1e6) { // also true for NaN
			fmt.Printf("%d steps: the balls flew apart at %.2f ps\n", k, float64(k)*fs/1000)
			os.Exit(1)
		}
		if k == steps {
			return b
		}
		pairs = b.Step(fs / 1000)
	}
}

// endregion

// quiet cools the balls for 10 ps, lets them move alone for 20 ps, and prints the
// share of pairs against chance in shells of 0.03 nm.
func quiet(b *balls.Box) {
	const dt, width = 0.01, 0.03
	b.Forces()
	for k := 1; k <= 1000; k++ {
		b.Step(dt)
		if k%50 == 0 {
			b.Scale(85)
		}
	}
	sum := b.Shells(width)
	moments, warm := 1, 0.0
	for k := 1; k <= 2000; k++ {
		b.Step(dt)
		_, kelvin := b.Motion()
		warm += kelvin / 2000
		if k%10 == 0 {
			moments++
			for i, n := range b.Shells(width) {
				sum[i] += n
			}
		}
	}
	fmt.Printf("\nquiet run, 20 ps, mean temperature %.0f K\n", warm)
	fmt.Println("shell/nm      pairs   chance  ratio")
	for i, n := range sum {
		from, to := float64(i)*width, float64(i+1)*width
		if from < 0.299 {
			continue
		}
		pairs, chance := float64(n)/float64(moments), b.Chance(from, to)
		fmt.Printf("%.2f-%.2f %9.1f %8.1f %6.2f\n", from, to, pairs, chance, pairs/chance)
	}
}

func stop(why string) {
	fmt.Fprintln(os.Stderr, "09-first-run:", why)
	os.Exit(2)
}
