// Unpack the packed lines of the chapter: first a short one, piece by piece, and then a whole spectrum.
//
//	go run ./F5/cmd/03-unpack
package main

import (
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

// standard is a spectrum. The numbers and the packed line are the test example in the description of
// JCAMP-DX (McDonald and Wilks 1988, Table VI). The title, the owner and the unit of x are ours.
// region standard
const standard = `##TITLE= the test example of the standard
##JCAMP-DX= 4.24
##DATA TYPE= INFRARED SPECTRUM
##ORIGIN= R. S. McDonald and P. A. Wilks, 1988
##OWNER= JCAMP
##XUNITS= 1/CM
##YUNITS= ABSORBANCE
##FIRSTX= 599.860
##LASTX= 700.158
##NPOINTS= 53
##FIRSTY= 0
##XFACTOR= 1.0
##YFACTOR= 0.001
##XYDATA= (X++(Y..Y))
599.860@VKT%TLkj%J%KLJ%njKjL%kL%jJULJ%kLK1%lLMNPNPRLJ0QTOJ1P
700.158A28
##END=
`

// endregion

func main() {
	line := "A02K5J2%j1TL"
	fmt.Println(line)
	pieces, err := table.Pieces(line)
	stopIf(err)
	for i := range pieces {
		text := ""
		for _, p := range pieces[:i+1] {
			text = text + p.Text
		}
		values, err := table.Unpack(text)
		stopIf(err)
		fmt.Printf("%-4s %-6s %4d   %v\n", pieces[i].Text, pieces[i].Kind, pieces[i].Number, values)
	}

	// region run
	t, err := table.Read(strings.NewReader(standard))
	stopIf(err)
	x, err := t.Column("x")
	stopIf(err)
	y, err := t.Column("y")
	stopIf(err)
	last := len(y) - 1
	fmt.Println(len(y), "values")
	fmt.Printf("the first: x = %.3f, y = %.3f\n", x[0], y[0])
	fmt.Printf("the last:  x = %.3f, y = %.3f\n", x[last], y[last])
	// endregion

	broken := strings.Replace(standard, "LK1%", "LK%", 1) // one sign is lost
	_, err = table.Read(strings.NewReader(broken))
	fmt.Println(err)
}

func stopIf(err error) {
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
}
