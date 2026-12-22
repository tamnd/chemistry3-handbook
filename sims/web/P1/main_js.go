//go:build js && wasm

package main

import (
	"encoding/binary"
	"math"
	"syscall/js"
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

func main() {
	shells := map[string]any{
		"rooms": fn(2, func(a []float64) any { return result(shellsRooms(whole(a[0]), whole(a[1]))) }),
		"left": fn(5, func(a []float64) any {
			return result(shellsLeft(whole(a[0]), whole(a[1]), whole(a[2]), a[3], whole(a[4])))
		}),
		"cloud": fn(5, func(a []float64) any {
			return result(shellsCloud(whole(a[0]), whole(a[1]), whole(a[2]), a[3], whole(a[4])))
		}),
	}
	stickyBalls := map[string]any{
		"box":   fn(3, func(a []float64) any { return result(stickyBox(a[0], a[1], whole(a[2]))) }),
		"pairs": fn(4, func(a []float64) any { return result(stickyPairs(a[0], a[1], a[2], whole(a[3]))) }),
	}
	g := js.Global()
	if g.Get("chbSim").IsUndefined() {
		g.Set("chbSim", map[string]any{})
	}
	g.Get("chbSim").Set("shells", shells)
	g.Get("chbSim").Set("stickyBalls", stickyBalls)
	if ready := g.Get("chbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("P1")
	}
	select {}
}
