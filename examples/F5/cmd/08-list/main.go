// Command 08-list reads a list of steps and prints what each step takes and gives. With amounts behind the name of the file
// it also prints how fast each step goes and how fast each amount changes.
//
//	go run ./F5/cmd/08-list F5/data/08-robertson.txt A=0.9 B=2e-5 C=0.1
package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

func main() {
	if len(os.Args) < 2 {
		stop(fmt.Errorf("wanted the name of a file, and then amounts such as A=0.9"))
	}
	n, err := network.Open(os.Args[1])
	if err != nil {
		stop(err)
	}
	amounts := map[string]float64{}
	for _, word := range os.Args[2:] {
		name, value, _ := strings.Cut(word, "=")
		v, err := strconv.ParseFloat(value, 64)
		if err != nil {
			stop(fmt.Errorf("found %q; wanted a name, = and a number, as in A=0.9", word))
		}
		amounts[name] = v
	}
	c, err := n.Start(amounts)
	if err != nil {
		stop(err)
	}

	fmt.Print("step")
	for _, name := range n.Names {
		fmt.Printf(" %8s", name)
	}
	fmt.Println()
	for j, change := range n.Change {
		fmt.Printf("%4d", j+1)
		for _, v := range change {
			if v == 0 {
				fmt.Printf(" %8s", ".")
			} else {
				fmt.Printf(" %+8g", v)
			}
		}
		if len(amounts) > 0 {
			fmt.Printf("   rate %.4g", n.Rates(c)[j])
		}
		fmt.Println()
	}
	if len(amounts) == 0 {
		return
	}
	fmt.Print("slope")
	for i, slope := range n.Slopes(c) {
		if i == 0 {
			fmt.Printf("%8.3g", slope)
			continue
		}
		fmt.Printf(" %8.3g", slope)
	}
	fmt.Println()
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
