//go:build !(js && wasm)

package main

import (
	"fmt"
	"os"
)

func main() {
	fmt.Fprintln(os.Stderr, "P1: this is the WebAssembly bundle of P1; build it with GOOS=js GOARCH=wasm (sims/README.md)")
	os.Exit(2)
}
