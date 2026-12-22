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

// number gives a number to JavaScript, or null for an error.
func number(x float64, err error) any {
	if err != nil {
		return nil
	}
	return x
}

func main() {
	spreadOfS := map[string]any{
		"samples": fn(3, func(a []float64) any { return result(spreadSamples(whole(a[0]), whole(a[1]), whole(a[2]))) }),
		"law":     fn(3, func(a []float64) any { return result(spreadLaw(whole(a[0]), a[1], whole(a[2]))) }),
		"below":   fn(2, func(a []float64) any { return number(spreadBelow(whole(a[0]), a[1])) }),
	}
	g := js.Global()
	if g.Get("chbSim").IsUndefined() {
		g.Set("chbSim", map[string]any{})
	}
	g.Get("chbSim").Set("spreadOfS", spreadOfS)
	if ready := g.Get("chbSimReady"); ready.Type() == js.TypeFunction {
		ready.Invoke("F3")
	}
	select {}
}
