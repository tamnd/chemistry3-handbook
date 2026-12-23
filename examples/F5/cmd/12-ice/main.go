// One question to the Crystallography Open Database: the record of ordinary ice, entry 1538173.
// Read the rules of the place yourself on the day you run it: https://www.crystallography.net
// The second run asks nobody, because the answer is in the store.
//
//	go run ./F5/cmd/12-ice
package main

import (
	"fmt"
	"os"
	"path/filepath"
	"time"

	"github.com/tamnd/chemistry3-handbook/examples/F5/ask"
)

func main() {
	a, err := ask.New("chemistry-practice/1.0", filepath.Join(os.TempDir(), "f5-ask-ice"), 5*time.Second)
	if err != nil {
		fmt.Println(err)
		return
	}
	// region ice
	file, err := a.Get("https://www.crystallography.net/cod/1538173.cif")
	if err != nil {
		fmt.Println(err)
		return
	}
	volume, err1 := ask.Field(string(file), "_cell_volume")
	units, err2 := ask.Field(string(file), "_cell_formula_units_Z")
	if err1 != nil || err2 != nil {
		fmt.Println(err1, err2)
		return
	}
	fmt.Println("volume", volume, "Å³, units", units)
	fmt.Printf("density %.3f g/cm³\n", ask.Density(units, 18.015, volume))
	// endregion
	fmt.Println(a.Asked, "questions went out")
}
