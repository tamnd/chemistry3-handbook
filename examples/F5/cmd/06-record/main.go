// Take one peak out of a real chromatogram, with three floors.
//
//	go run ./F5/cmd/06-record ../data/F5/liquid-chromatogram/extract/standard-0.10.csv 4.7 5.2
package main

import (
	"fmt"
	"math"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

func main() {
	if len(os.Args) != 4 {
		fmt.Println("write the path of a file and two limits in minutes behind the name of the program")
		os.Exit(2)
	}
	if err := look(os.Args[1], os.Args[2], os.Args[3]); err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}

func look(path, first, last string) error {
	from, err := strconv.ParseFloat(first, 64)
	if err != nil {
		return fmt.Errorf("first limit: found %q, and a time in minutes was expected", first)
	}
	to, err := strconv.ParseFloat(last, 64)
	if err != nil {
		return fmt.Errorf("second limit: found %q, and a time in minutes was expected", last)
	}
	file, err := os.Open(path)
	if err != nil {
		return err
	}
	defer file.Close()
	t, err := table.Read(file)
	if err != nil {
		return err
	}
	x, err := t.Column("time_min")
	if err != nil {
		return err
	}
	y, err := t.Column("signal")
	if err != nil {
		return err
	}
	// region record
	left, right := near(x, y, from), near(x, y, to) // means of 5 readings
	straight := peaks.Line(from, left, to, right)
	names := []string{"straight", "level", "zero"}
	for i, floor := range []peaks.Floor{straight, peaks.Level(right), peaks.Level(0)} {
		area, err := peaks.Area(x, y, from, to, floor)
		if err != nil {
			return err
		}
		fmt.Printf("%-8s  area %7.0f\n", names[i], area)
	}
	// endregion
	top, height, err := peaks.Top(x, y, from, to, straight)
	if err != nil {
		return err
	}
	front, back, err := peaks.Halves(x, y, from, to, 0.1, straight)
	if err != nil {
		return err
	}
	fmt.Printf("top at %.2f min, height %.0f, asymmetry %.2f\n", top, height, back/front)
	return nil
}

// near gives the mean of the five readings that lie nearest to a time.
func near(x, y []float64, time float64) float64 {
	middle := 0
	for i := range x {
		if math.Abs(x[i]-time) < math.Abs(x[middle]-time) {
			middle = i
		}
	}
	sum, n := 0.0, 0.0
	for i := max(0, middle-2); i <= min(len(x)-1, middle+2); i++ {
		sum = sum + y[i]
		n++
	}
	return sum / n
}
