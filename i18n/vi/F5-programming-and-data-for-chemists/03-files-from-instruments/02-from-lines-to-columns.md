---
title: Từ dòng đến cột
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/02-from-lines-to-columns.md
source_hash: cdaa048a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã nhìn, và bạn biết tệp này. Bây giờ phải có một chương trình đọc nó, vì không ai chép tay 133 con số, và vì sẽ còn tệp sau, rồi tệp sau nữa. Chúng ta chỉ cần ít quy tắc. Nhưng quy tắc nào cũng có một cái bẫy, và phần lớn các bẫy sinh ra từ sự quá dễ dãi.

## Một trường kết thúc ở đâu {#sec:fil-separator}

Đây là một dòng: `0,5 1,25`. Nó là bảng có hai con số? Hay bốn? Điều đó tuỳ bạn coi dấu nào là *dấu phân cách*, dấu đứng giữa hai trường.

::: figure fig:fil-separators {fig=f5-03-one-line-many-readings width=1}
Một dòng chữ, cắt theo ba cách. Không cách nào phạm quy tắc. Chỉ một cách cho đúng điều người viết muốn nói.
:::

Có bốn dấu phân cách thường gặp: dấu chấm phẩy, dấu phẩy, tab và dấu cách. Tab chỉ là một dấu duy nhất, mà trên màn hình trông như một khoảng gồm nhiều dấu cách. Cái bẫy nằm ở đó. Một tab và tám dấu cách trông y như nhau, còn với chương trình thì chúng là hai thứ khác hẳn.

Dấu cách có cái bẫy riêng. Trong một bảng dùng dấu cách, khoảng trống không phải là một trường. Nếu thiếu một số đo, các trường phía sau dồn sang trái một chỗ, và chẳng có dấu nào để lộ chuyện đó. Với dấu chấm phẩy thì chỗ ấy vẫn còn: trong `3;;7` bạn thấy trường thứ hai trống.

::: figure fig:fil-comma-or-point {fig=f5-03-comma-or-point width=1}
Một con số, viết theo thói quen của nhiều nước. Bên cạnh là điều một chương trình làm khi nó tính đến thói quen kia.
:::

Rồi còn dấu phẩy thập phân. Ở nhiều nước châu Âu, ở Việt Nam và phần lớn Nam Mĩ, người ta viết 3,14, còn ở những nước khác viết `3.14`. Cả hai đều ổn. Rắc rối bắt đầu khi tệp của nước này gặp chương trình của nước kia.

::: example ex:fil-comma (Hai con số hay bốn)
Một tệp có dòng tên `t,A` và dòng `0,5,1,25`. Tác giả của nó dùng dấu phẩy thập phân *và* cũng lấy dấu phẩy làm dấu phân cách.

Chương trình đọc nào cắt ở dấu phẩy thì thấy bốn trường: 0, 5, 1 và 25. Mà chỉ có hai tên. Nếu nghiêm ngặt, nó dừng lại ở đây. Nếu nó lấy hai trường đầu và quên phần còn lại, nó đọc ra thời gian 0 và độ hấp thụ 5, và không nói gì.

Có cứu được dòng ấy không? Với một dòng thì bạn không thể chắc. `0,5,1,25` có thể là 0,5 và 1,25. Nó cũng có thể là 0, 5,1 và 25. Với mười dòng, và thời gian tăng từng bước đều nhau, thì được. Nhưng cách đàng hoàng là xin lại tệp ấy, với dấu chấm phẩy.
:::

## Dừng ở dòng đầu tiên mà bạn không hiểu {#sec:fil-stop}

Khi gặp một dòng lạ, chương trình đọc nên cư xử thế nào? Bạn đã biết câu trả lời từ @alg:hlo-error. Nó dừng lại, nói dòng nào và cột nào, nói đã thấy gì và đúng ra phải thấy gì, và không đưa ra bảng nào cả.

::: figure fig:fil-reader-stops {fig=f5-03-reader-stops width=1}
Một chương trình đọc nghiêm ngặt. Mỗi dòng phải trả lời hai câu hỏi, và chữ "không" đầu tiên kết thúc việc đọc bằng một câu dành cho con người.
:::

Thế có quá nghiêm không? Một dòng hỏng trong cả nghìn dòng, mà bạn chẳng nhận được gì? Hãy nghĩ đến cách kia. Chương trình đọc dễ dãi bỏ qua những gì nó không hiểu. Với tệp của chúng ta, nó sẽ bỏ 13 số đo cuối. Bạn nhận được một bảng 120 hàng và một đường cong đẹp mắt, và không ai nói với bạn rằng đoạn cuối đã mất. Chương trình đọc biết dừng thì tốn của bạn một phút. Chương trình đọc im lặng thì có thể làm bạn mất cả kết quả.

Chuyện gì xảy ra khi một chương trình đoán, mà lại đoán trong im lặng, thì ngành sinh học đã biết. Một số gen có tên ngắn, như SEPT2 và MARCH1. Một chương trình bảng tính đọc chúng thành ngày tháng: 2 tháng 9 (September) và 1 tháng 3 (March).

::: figure fig:fil-date-from-a-name {fig=f5-03-date-from-a-name width=1}
Lời đoán trong im lặng. Bên trái là điều người ta đã gõ, bên phải là điều chương trình giữ lại. Tên các gen đã biến mất khỏi tệp.
:::

::: misconception mis:fil-spreadsheet-shows (Bảng tính chỉ cho tôi xem dữ liệu của mình)
*Người ta nghĩ:* tôi mở tệp trong chương trình bảng tính để xem qua. Xem thì có làm gì thay đổi đâu.

*Thật ra:* một chương trình như thế đọc từng trường và quyết định xem nó là gì. Nếu nó tưởng một cái tên là ngày tháng, nó giữ ngày tháng và quên cái tên, và khi bạn lưu lại thì tệp đã khác. Ziemann và hai đồng nghiệp đã xem các danh sách gen công bố trong 3597 bài báo. Ở 704 bài, khoảng một phần năm, họ thấy có những cái tên đã biến thành ngày tháng hoặc thành số khác [@ziemann2016]. Các tác giả không sai gì về sinh học. Họ chỉ mở một tệp ra. Muốn xem thì hãy dùng trình soạn thảo văn bản thuần, hoặc một chương trình như ở @sec:fil-six-questions.
:::

## Trống không phải là số không {#sec:fil-empty}

Có người đo năm dung dịch. Cốc thứ ba bị đổ, nên không có số đo. Trong tệp ghi `3;`, sau dấu chấm phẩy không có gì. Chương trình nên đặt gì vào đó?

::: example ex:fil-empty (Năm dung dịch và một chỗ trống)
Các số đo là 0,42; 0,48; không có gì; 0,52 và 0,58.

Nếu bỏ qua chỗ trống, trung bình là $(0{,}42 + 0{,}48 + 0{,}52 + 0{,}58)/4 = 2{,}00/4 = 0{,}50$. Nếu đọc chỗ trống thành số không, nó là $2{,}00/5 = 0{,}40$. Cả bốn số đo đều nằm trên 0,40. Một trung bình nhỏ hơn mọi thứ đã đo thì không thể đúng, thế mà chương trình nào làm như vậy cũng chẳng cảnh báo gì.
:::

::: figure fig:fil-empty-not-zero {fig=f5-03-empty-is-not-zero width=1}
Bốn số đo và một chỗ trống. Đường màu xanh là trung bình của những gì đã đo, đường màu cam là trung bình khi đặt số không vào chỗ trống. Các con số này được bịa ra.
:::

Số không là một phép đo: có người đã nhìn, và không có gì ở đó (@sec:nbk-zero). Trường trống nói rằng chưa ai nhìn. Go có một giá trị riêng cho việc này, `NaN`, nghĩa là "không phải số" (not a number). Bạn cộng gì với nó thì kết quả vẫn là `NaN`. Vì thế chỗ trống bị bỏ quên không ẩn được trong tổng. Nó nuốt luôn cái tổng, và bạn thấy ngay.

```go file=examples/F5/table/number.go region=number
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
```

`strconv.ParseFloat` biến một đoạn chữ thành số, hoặc báo lỗi. Chúng ta nghiêm hơn hàm này một chút, vì nó còn đọc được cả những chữ như `Inf`. Vì vậy câu hỏi thứ hai xem trường ấy có dấu nào khác ngoài các dấu của một con số không. Hàm `ask` viết thêm câu hỏi ở cuối thông báo, nếu có câu nào đáng hỏi.

## Một bảng có tên trên mỗi cột {#sec:fil-columns}

Trong tệp, các con số của một *hàng* đứng cạnh nhau. Khi tính toán, gần như lúc nào bạn cũng cần một *cột*: mọi thời điểm, hoặc mọi số đo. Vì thế chương trình đọc xoay cái bảng lại.

::: figure fig:fil-columns {fig=f5-03-columns-in-memory width=1}
Trong tệp là hàng, trong chương trình là cột. Cột nào cũng có tên, và chỗ trống giữ nguyên chỗ của nó.
:::

```go file=examples/F5/table/table.go region=table
// Table is a table in memory: what stood above it, the names, and the numbers.
type Table struct {
    Head    []string             // the lines before the names, as they are
    Names   []string             // the names of the columns, from the left
    Columns map[string][]float64 // the numbers of each column, from the top
}

// Column gives the numbers of the column with this name.
func (t Table) Column(name string) ([]float64, error) {
    numbers, found := t.Columns[name]
    if !found {
        return nil, fmt.Errorf("there is no column %q; the names are %q", name, t.Names)
    }
    return numbers, nil
}
```

Hàm thứ hai có một thứ mới đứng trước tên: `(t Table)`. Nó là một *phương thức*, tức là hàm thuộc về một kiểu giá trị. Bạn gọi nó bằng dấu chấm, `t.Column("absorbance")`, như khi nói "cột độ hấp thụ *của* bảng t". Nếu không có tên ấy, bạn nhận được một lỗi kèm những tên có thật. Còn map thì sẽ cho một slice trống mà không nói một lời (@sec:hlo-pile-in-go).

Bây giờ đến việc đọc. Các dòng có `#` ở đầu là phần đầu, dòng tiếp theo chứa các tên, và mọi dòng còn lại là hàng. Chính dòng tên cũng cho biết phải dùng dấu phân cách nào:

```go file=examples/F5/table/table.go region=cut
// separator looks for the sign that stands between the names of the columns.
func separator(names string) string {
    for _, sign := range []string{";", "\t", ","} {
        if strings.Contains(names, sign) {
            return sign
        }
    }
    return " " // one blank or many
}

// cut gives the fields of a line.
func cut(line, between string) []string {
    if between == " " {
        return strings.Fields(line)
    }
    fields := strings.Split(line, between)
    for i := range fields {
        fields[i] = strings.TrimSpace(fields[i])
    }
    return fields
}
```

`strings.Contains` hỏi xem trong một đoạn chữ có chứa đoạn kia không, `strings.Split` cắt đoạn chữ ở mỗi dấu phân cách, `strings.Fields` cắt ở dấu cách và coi nhiều dấu cách liền nhau là một, còn `strings.TrimSpace` bỏ các dấu cách ở hai đầu. Dòng `for i := range fields` đếm qua các vị trí của slice, nhờ vậy mỗi trường được đặt lại đúng chỗ của nó.

Và đây là đoạn giữ lời hứa ở @sec:fil-stop. Hàng nào cũng phải có số trường bằng số tên, và trường nào cũng phải là một con số hoặc một chỗ trống:

```go file=examples/F5/table/table.go region=row
// addRow adds the fields of line n to the columns.
func (t Table) addRow(n int, fields []string, between string) error {
    if len(fields) != len(t.Names) {
        return fmt.Errorf("line %d: found %d fields, and there are %d names%s",
            n, len(fields), len(t.Names), whyFields(fields, len(t.Names), between))
    }
    for i, field := range fields {
        x, err := number(field)
        if err != nil {
            return fmt.Errorf("line %d, column %d: %v", n, i+1, err)
        }
        name := t.Names[i]
        t.Columns[name] = append(t.Columns[name], x)
    }
    return nil
}
```

Từ đây trở đi chúng ta cũng viết `n++` thay cho `n = n + 1`, như mọi người vẫn viết trong Go. Thông báo nói "line" (dòng) và "column" (cột), cả hai đếm từ 1. Toàn bộ gói nằm trong `examples/F5/table`.

Hãy thử nó trên bốn tệp, mỗi tệp có một rắc rối. Dòng đầu là cốc nước của chúng ta ở @fig:fil-check-odd:

```text
03-ten-lines.csv cannot be read: line 8, column 2: found "42,9", and a number was expected; is this a decimal comma?
03-gap.csv absorbance: 5 rows, 1 gaps, mean 0.5000
03-comma.csv cannot be read: line 3, column 1: found "0,0", and a number was expected; is this a decimal comma?
03-blanks.txt cannot be read: line 4: found 2 fields, and there are 3 names
```

Nó tìm ra một trong ba lỗi của cốc nước. Hai lỗi kia, 49,4 thay cho 44,9 và thời điểm 7 ghi hai lần, là những con số lành lặn ở đúng chỗ. Với chương trình đọc thì chúng chẳng sao cả. Bạn tìm ra chúng bằng cách nhìn, và vì thế bạn nhìn *trước*.

Đây là cách tính trung bình đi vòng qua chỗ trống. Phải có câu hỏi `math.IsNaN(x)`, vì `NaN` không bằng bất cứ thứ gì, kể cả chính nó.

```go file=examples/F5/table/table.go region=mean
// Mean gives the mean of the numbers that are there, and how many are missing.
func Mean(numbers []float64) (float64, int) {
    sum := 0.0
    gaps := 0
    for _, x := range numbers {
        if math.IsNaN(x) {
            gaps++
            continue
        }
        sum = sum + x
    }
    return sum / float64(len(numbers)-gaps), gaps
}
```

Hàm này trả về trung bình *và* số chỗ trống. Một trung bình giấu đi số lần đo của mình mới chỉ là nửa kết quả.

::: figure fig:fil-check-separator {fig=f5-03-check-separator width=1}
Dùng cho phần tự kiểm tra: bốn mẩu tệp. Mũi tên thay cho tab, chấm nhỏ thay cho dấu cách.
:::

::: check chk:from-lines-to-columns
1. Trong mỗi mẩu ở @fig:fil-check-separator, dấu nào là dấu phân cách, và dấu nào là dấu thập phân?
2. Ở hàng cuối của C và hàng cuối của D thiếu một số đo. Trong hai mẩu, ở mẩu nào chương trình vẫn biết được thiếu số nào? Bạn sẽ viết hàng của D ra sao với dấu chấm phẩy?
3. Chương trình đọc của một đồng nghiệp đặt 0 vào mỗi trường trống, "để chương trình khỏi dừng". Với cột nào trong sổ thí nghiệm thì việc ấy gây hại nhiều nhất?
4. Chương trình đọc của chúng ta nói không đọc được một tệp, mà đó là tệp của một người bạn. Hãy viết hai câu bạn sẽ gửi cho người ấy.
:::
