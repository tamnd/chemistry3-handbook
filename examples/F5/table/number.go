package table

import (
	"fmt"
	"math"
	"strconv"
	"strings"
)

// signs has all the signs that a number in a file may have.
const signs = "0123456789+-.eE"

// region number
// number reads one field. An empty field or the word nan is a gap. A gap is NaN, "not a
// number".
func number(field string) (float64, error) {
	if field == "" || strings.ToLower(field) == "nan" {
		return math.NaN(), nil
	}
	x, err := strconv.ParseFloat(field, 64)
	if err != nil || strings.Trim(field, signs) != "" {
		return 0, fmt.Errorf("found %q, and a number was expected%s", field, ask(field))
	}
	return x, nil
}

// endregion

// ask gives a question about a field that is nearly a number, or nothing. It mends nothing.
func ask(field string) string {
	point := strings.Replace(field, ",", ".", 1)
	_, err := strconv.ParseFloat(point, 64)
	switch {
	case point != field && err == nil:
		return "; is this a decimal comma?"
	case strings.Count(field, ".") > 1 && strings.Trim(field, "0123456789.") == "":
		return fmt.Sprintf("; it has %d points, and one is allowed", strings.Count(field, "."))
	}
	return ""
}
