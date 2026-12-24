// Add the strips under seven readings, as in Section 6.1.
//
//	go run ./F5/cmd/06-strips
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	// region strips
	time := []float64{0, 2, 4, 6, 8, 10, 12}       // s
	signal := []float64{1, 14, 61, 100, 61, 14, 1} // mV
	area, err := peaks.Area(time, signal, 0, 12, peaks.Level(0))
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("area %.1f mV s\n", area)
	// endregion
	_, err = peaks.Area(time, signal, 0, 15, peaks.Level(0))
	fmt.Println(err)
	time[3] = 3
	_, err = peaks.Area(time, signal, 0, 12, peaks.Level(0))
	fmt.Println(err)
}
