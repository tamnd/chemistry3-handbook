//go:build js && wasm

package main

import (
	"encoding/binary"
	"math"
	"syscall/js"

	clock "github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
)

// array gives x to JavaScript as a Float64Array, in one copy.
func array(x []float64) js.Value {
	b := make([]byte, 8*len(x))
	for i, v := range x {
		binary.LittleEndian.PutUint64(b[8*i:], math.Float64bits(v))
	}
	u := js.Global().Get("Uint8Array").New(len(b))
	js.CopyBytesToJS(u, b)
	return js.Global().Get("Float64Array").New(u.Get("buffer"))
}

// fn makes a JavaScript function of n numbers; a call with fewer numbers, or with a value that is not a number, gives
// null.
func fn(n int, f func(a []float64) any) js.Func {
	return js.FuncOf(func(_ js.Value, args []js.Value) any {
		if len(args) < n {
			return nil
		}
		a := make([]float64, n)
		for i := range a {
			if args[i].Type() != js.TypeNumber {
				return nil
			}
			a[i] = args[i].Float()
		}
		return f(a)
	})
}

// whole is a, if a is a whole number that an int holds, or -1.
func whole(a float64) int {
	if a != math.Trunc(a) || a < 0 || a > 1e9 {
		return -1
	}
	return int(a)
}

func result(x []float64, err error) any {
	if err != nil {
		return nil
	}
	return array(x)
}

// number gives a number to JavaScript, or null for an error.
func number(x float64, err error) any {
	if err != nil {
		return nil
	}
	return x
}

func main() {
	mix := func(a []float64) clock.Clock { return clock.Clock{C0: a[0], M0: a[1], K0: a[2], K1: a[3]} }
	oneByOne := map[string]any{
		"curve":   fn(6, func(a []float64) any { return result(clockCurve(mix(a), a[4], whole(a[5]))) }),
		"formula": fn(3, func(a []float64) any { return number(clockFormula(a[0], a[1], a[2])) }),
		"switch":  fn(4, func(a []float64) any { return number(mix(a).Switch()) }),
		"box": fn(9, func(a []float64) any {
			return result(clockBox(mix(a), whole(a[4]), whole(a[5]), whole(a[6]), a[7], whole(a[8])))
		}),
		"boxSwitch": fn(7, func(a []float64) any {
			return number(clockBoxSwitch(mix(a), whole(a[4]), whole(a[5]), whole(a[6])))
		}),
	}
	crowd := map[string]any{
		"frames": fn(9, func(a []float64) any {
			return result(crowdFrames(whole(a[0]), whole(a[1]), a[2], a[3], a[4], whole(a[5]), whole(a[6]), a[7], whole(a[8])))
		}),
		"k": fn(4, func(a []float64) any { return number(crowdK(whole(a[0]), a[1], a[2], a[3])) }),
		"left": fn(6, func(a []float64) any {
			return result(crowdLeft(whole(a[0]), whole(a[1]), a[2], a[3], a[4], whole(a[5])))
		}),
	}
	seven := func(f func(a, b, qa, qb, seed, run, steps int) ([]float64, error)) js.Func {
		return fn(7, func(a []float64) any {
			return result(f(whole(a[0]), whole(a[1]), whole(a[2]), whole(a[3]), whole(a[4]), whole(a[5]), whole(a[6])))
		})
	}
	twoBlocks := map[string]any{
		"trace":  seven(blocksTrace),
		"places": seven(blocksPlaces),
		"shares": fn(3, func(a []float64) any { return result(blocksShares(whole(a[0]), whole(a[1]), whole(a[2]))) }),
	}
	blood := map[string]any{
		"state": fn(4, func(a []float64) any { return result(bloodState(a[0], a[1], a[2], whole(a[3]))) }),
		"curve": fn(4, func(a []float64) any { return result(bloodCurve(a[0], a[1], a[2], whole(a[3]))) }),
	}
	five := func(f func(water, layer, swap, seed, minutes int) ([]float64, error)) js.Func {
		return fn(5, func(a []float64) any {
			return result(f(whole(a[0]), whole(a[1]), whole(a[2]), whole(a[3]), whole(a[4])))
		})
	}
	paintedIons := map[string]any{"trace": five(paintedTrace), "places": five(paintedPlaces)}
	g := js.Global()
	if g.Get("chbSim").IsUndefined() {
		g.Set("chbSim", map[string]any{})
	}
	g.Get("chbSim").Set("oneByOne", oneByOne)
	g.Get("chbSim").Set("collide", crowd)
	g.Get("chbSim").Set("twoBlocks", twoBlocks)
	g.Get("chbSim").Set("blood", blood)
	g.Get("chbSim").Set("paintedIons", paintedIons)
	if ready := g.Get("chbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("P2")
	}
	select {}
}
