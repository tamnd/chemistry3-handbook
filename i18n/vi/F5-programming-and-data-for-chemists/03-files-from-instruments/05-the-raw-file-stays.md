---
title: Tệp thô giữ nguyên
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/05-the-raw-file-stays.md
source_hash: a6d64c9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta vẫn còn một tệp có 13 thời điểm bị hỏng. Chúng ta biết chúng phải là bao nhiêu. Nhanh nhất là mở tệp ra, dùng tay xoá 13 dấu chấm rồi lưu lại. Chỉ mất ba phút. Vì sao bạn không nên làm như vậy?

## Chỉ đi một chiều {#sec:fil-raw-stays}

Hãy nghĩ xem sau đó bạn có gì. Tệp trông ổn. Không ai thấy được nó từng bị hỏng, và không ai thấy được bạn đã đổi nó. Nếu bạn đoán sai về các dấu chấm, không còn đường quay lại. Nếu ở dòng 137 ngón tay bạn trượt và xoá mất một chữ số, bạn sẽ không bao giờ biết. Trong sổ thí nghiệm, bạn gạch một nét qua con số sai, để vẫn đọc được nó (@sec:nbk-strike). Tệp thì không có nét gạch như thế. Khi bạn lưu, bản cũ đã mất.

::: law law:fil-raw-stays (Tệp thô giữ nguyên) {lean="none: một quy tắc để làm việc tốt, không phải mệnh đề toán học"}
Không bao giờ ghi đè lên dữ liệu thô. Mỗi thay đổi do một chương trình thực hiện: chương trình đọc tệp thô và ghi ra một tệp mới.
:::

::: figure fig:fil-one-way-street {fig=f5-03-one-way-street width=1}
Hai thư mục và một chương trình ở giữa. Mũi tên chỉ đi một chiều. Nếu bạn xoá thư mục sạch, một lệnh sẽ đưa nó trở lại.
:::

Bạn được lợi gì? Chương trình chính là danh sách mọi việc bạn đã làm, viết bằng một ngôn ngữ không có chữ "khoảng" và chữ "như mọi khi". Bạn chạy lại nó được. Khi tìm thấy một lỗi trong đó, bạn sửa chương trình chứ không sửa 133 dòng. Bạn có thể đưa cho bạn bè xem, và người ấy có thể thấy điều bạn không thấy. Còn tệp thô thì vẫn ở đó, y nguyên như lúc nó đến.

Tự tước quyền ghi của chính mình cũng có ích. Máy tính nào cũng cho bạn đánh dấu một tệp hay một thư mục là "chỉ đọc" (read only). Hãy làm việc ấy ngay hôm dữ liệu đến. Các chương trình của chúng ta mở tệp thô bằng `os.Open`, thứ chỉ biết đọc mà thôi.

## Quy tắc cho các dấu chấm {#sec:fil-rule}

Bây giờ hãy viết ra cách sửa. Bằng lời: nếu một thời điểm có hai dấu chấm, giữ dấu thứ nhất và bỏ dấu thứ hai. Bằng Go:

```go file=examples/F5/cmd/03-mend/main.go region=point
// mendTime takes the second point out of a time such as 1.091.667. It says if it did so.
func mendTime(field string) (string, bool) {
    if strings.Count(field, ".") != 2 {
        return field, false
    }
    minutes, rest, _ := strings.Cut(field, ".")
    return minutes + "." + strings.ReplaceAll(rest, ".", ""), true
}
```

`strings.Count` đếm xem một dấu có mặt bao nhiêu lần trong đoạn chữ. `strings.Cut` cắt đoạn chữ ở chỗ đầu tiên có dấu ấy, rồi trả về đoạn trước, đoạn sau, và cho biết có dấu ấy hay không. Chúng ta không cần câu trả lời thứ ba, vì đã đếm rồi, nên nó đi vào `_`, cái tên có nghĩa là "tôi không cần thứ này".

Hàm trả về hai thứ: trường ấy, và nó có bị đổi hay không. Một phép sửa không tự đếm mình là một phép sửa giấu mặt.

Và đây là điều xảy ra với từng dòng của tệp:

```go file=examples/F5/cmd/03-mend/main.go region=line
        switch {
        case !inTable && fields[0] == "min":
            inTable = true
        case !inTable, fields[0] == "final":
            head = append(head, "# raw: "+line)
        case strings.Trim(line, "; ") == "":
            left++
        default:
            time, changed := mendTime(fields[0])
            if changed {
                mended++
            }
            rows = append(rows, time+";"+fields[1])
        }
```

Bạn đã biết `switch` từ @sec:fil-packing. Ở đây mỗi trường hợp có một điều kiện, và trường hợp đúng đầu tiên được chọn. Chỗ nào có hai điều kiện, dấu phẩy giữa chúng nghĩa là "hoặc". Khi chưa gặp dòng có `min`, mọi thứ đều là phần đầu, và phần đầu không bị vứt đi. Từng dòng của nó sang tệp mới, với `# raw:` ở phía trước. Dòng cuối, `final;0,217`, không phải là số đo, nên cũng vào đó. Dòng nào không có số thì được bỏ ra và được đếm. Mọi dòng còn lại là số đo.

## Hãy chứng minh {#sec:fil-mended}

Làm sao biết chúng ta đã đoán đúng về các dấu chấm? Chúng ta đâu có mặt ở đó. Nhưng tệp có một cấu trúc, và một phép sửa sai sẽ làm vỡ cấu trúc ấy. Cứ nửa giây có một số đo. Vậy sau khi sửa, bước nào cũng phải là 0,5 s, từ dòng đầu đến dòng cuối:

```go file=examples/F5/cmd/03-mend/main.go region=steps
    for i := 1; i < len(minutes); i++ {
        step := 60 * (minutes[i] - minutes[i-1])
        if step < 0.4999 || step > 0.5001 {
            return "", fmt.Errorf("row %d: the step is %.4f s, and 0.5 s was expected",
                i+1, step)
        }
    }
    return fmt.Sprintf("# checked: %d rows, and each step is 0.5 s", len(minutes)), nil
```

Chỉ cần một bước không khớp, chương trình không ghi ra bảng nào cả. Trong điều kiện có hai giới hạn chứ không phải `step != 0.5`, vì thời gian trong tệp được làm tròn đến sáu chữ số thập phân, và một số như 0,008333 phút không đúng bằng nửa giây.

Hãy chạy nó và đưa kết quả vào một tệp mới. Dấu `>` làm việc đó. Nó nghĩa là "ghi vào tệp này, và tạo tệp mới từ đầu":

```text
$ go run ./F5/cmd/03-mend ../data/F5/frere-raw/raw/vo201.csv > vo201-clean.csv
```

Hãy cẩn thận với dấu này. Nếu tên đứng sau nó là tên của tệp thô, tệp thô sẽ trống rỗng trước khi chương trình đọc được dòng nào. Lại thêm một lí do để đặt thư mục dữ liệu thô ở chế độ chỉ đọc. Tệp mới bắt đầu như sau:

```text
# made by 03-mend from vo201.csv
# raw: Title;pvo201
# raw: Operator;
# raw: Ordinate ;min
# raw: Abscissa ;A
# raw: Date;08-12-20 18:27
# raw:  ;
# raw: Sample;Start
# raw: Sample 1;0.000000
# raw:  ;
# raw: final;0,217
# renamed: min is now time_min, Sample 1 is now absorbance
# mended: the second point was taken out of the times, and there were 13 of them
# left out: lines without a number: 1
# checked: 133 rows, and each step is 0.5 s
time_min;absorbance
0.000000;0.0534
0.008333;0.0547
```

Mười lăm dòng nói cho người lạ biết mọi điều: các con số từ đâu đến, tệp cũ đã nói gì, đã đổi gì và bao nhiêu lần, và đã kiểm tra những gì. Ngày vẫn là `08-12-20`. Chúng ta không biết thứ tự của nó, nên không động vào.

::: figure fig:fil-mended-list {fig=f5-03-mended-list width=1}
Ba tệp thô và những gì chương trình đã làm với từng tệp. Mỗi tệp kết thúc ở một thời điểm khác nhau, và trong tệp nào mọi bước cũng dài nửa giây.
:::

Cả ba tệp có 76 thời điểm bị hỏng trong tổng số 436. Ở tệp nào chúng cũng bắt đầu từ thời điểm đầu tiên không dưới một phút, và trước đó không có cái nào. Đó là dấu hiệu thứ hai cho thấy lời đoán đúng. Một cú trượt tay thì đâu biết khi nào đã hết một phút.

Bây giờ `table.Read` nhận tệp sạch, và phép tính đầu tiên của chính chúng ta với nó là trung bình của độ hấp thụ, 0,1134 trên 133 hàng. Chương 5 sẽ làm tiếp.

::: misconception mis:fil-small-repair (Sửa chút xíu thế này thì cần gì chương trình)
*Người ta nghĩ:* thừa mỗi một dấu chấm. Viết chương trình cho một dấu chấm thì ngớ ngẩn.

*Thật ra:* với một dấu chấm trong một tệp thì có thể lâu hơn thật, và bạn được phép làm bằng tay, nếu bạn làm trong một *bản sao* và ghi vào phần đầu của nó rằng bạn đã làm gì. Nhưng những chỗ phải sửa thường đi cả họ. Lần này chúng đến trong ba tệp, với 13, 40 và 23 thời điểm. Đến tệp thứ ba thì tay đã mỏi, còn chương trình thì không (@sec:fil-mended).
:::

Và có khi không được phép sửa gì cả. Khi một giá trị trông sai mà trong tệp không có gì nói nó phải là bao nhiêu, nó ở nguyên như vậy, và bạn viết một lời ghi chú bên cạnh. Cấu trúc của tệp đã nói cho chúng ta biết dấu chấm thuộc về đâu. Nó không thể nói rằng số đo 0,0972 đáng ra là 0,0927. "Để thế thì nằm đẹp hơn trên đường cong" không phải là một lí do. Xử lí một điểm như vậy ra sao là câu chuyện của @sec:fil-odd-one và của cả một chương thống kê sau này.

::: figure fig:fil-check-raw {fig=f5-03-check-raw width=1}
Dùng cho phần tự kiểm tra: bốn bước trên đường từ tệp thô đến kết quả. Một bước phạm quy tắc.
:::

::: check chk:the-raw-file-stays
1. Bước nào ở @fig:fil-check-raw phạm @law:fil-raw-stays? Vì nó mà sau này có thể hỏng chuyện gì?
2. Chương trình của chúng ta sẽ làm gì với thời điểm `12.091.667`? Còn với thời điểm `1.091.667.5`?
3. Vì sao chương trình đếm những gì nó bỏ ra, dù chỉ là một dòng trống?
4. Một người bạn xoá thư mục chứa các tệp sạch của bạn. Hôm nay có phải là một ngày tồi tệ không?
:::
