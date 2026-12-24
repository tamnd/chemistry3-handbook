// Command 13-rebuild makes three plots and one table of a paper again, from the readings of its authors:
//
//	go run ./F5/cmd/13-rebuild
//	go run ./F5/cmd/13-rebuild -seed 7 -made made/seed-7
package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/rebuild"
)

// stop ends the program if a step went wrong, and says which way.
func stop(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

func main() {
	// region flags
	data := flag.String("data", "../data/P4/frere-enzyme", "the folder with what was measured")
	made := flag.String("made", "made", "the folder for what this program makes")
	seed := flag.Int("seed", 1921, "the first number of the die")
	skip := flag.Int("skip", 0, "how many readings to leave out at the start of each run")
	flag.Parse()
	// endregion

	// region steps
	stop(rebuild.Compare(*data, *data+"/SHA256SUMS", "extract/readings.csv", "extract/runs.csv"))
	stop(rebuild.Clear(*made))
	runs, err := rebuild.Read(*data+"/extract", *skip)
	stop(err)
	rates, err := rebuild.Rates(runs, 48.9)
	stop(err)
	uK, uV, err := rebuild.Bags(runs, *seed, 300)
	stop(err)
	constants, err := rebuild.Constants(runs, rates, uK, uV)
	stop(err)
	stop(rebuild.Write(*made, rates, constants))
	fmt.Print(constants)
	stop(rebuild.Compare(*made, "F5/data/13-made.txt", rebuild.Made...))
	fmt.Println("5 files made, and all have the checksums of the book")
	// endregion
}
