---
title: Săn tám lỗi
source: content/F5-programming-and-data-for-chemists/02-tests/06-hunt-eight-bugs.md
source_hash: 09618505
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến lượt bạn. Tám bản sao ở đầu chương nằm trong kho mã, mang các chữ từ a đến h. Bạn biết tám lỗi, nhưng không biết chữ nào mang lỗi nào.

## Cuộc săn {#sec:tst-hunt}

**Chưa có người nào làm thử.** Một chương trình đã làm các bước trên máy tính, từng dòng một, và bảng ở cuối là những gì nó in ra. Chưa có ai chơi thử cuộc săn này cho chúng tôi, dù với máy tính hay trên giấy.

**Câu hỏi.** Bạn cần bao nhiêu bài kiểm thử để cả tám đèn đều đỏ mà bản đúng vẫn xanh?

Hãy viết dự đoán của bạn trước khi bắt đầu: ______ bài.

:::: lab lab:tst-hunt-eight-bugs (Tám bản sao, tám lỗi) {kind=data data="examples/F5/hunt, làm riêng cho cuốn sách này"}

Dữ liệu ở đây là tám chương trình, và bạn tìm xem chúng sai ở đâu. Có hai cách làm.

**Với máy tính.** Các bài kiểm thử là hai danh sách trong tệp `examples/F5/hunt/hunt.go`:

```go file=examples/F5/hunt/hunt.go region=lists
// Case is one test: a formula, and its atoms as a person counted them.
type Case struct {
    Text string
    Want map[string]int
}

// Good has the formulas that each copy must read. Write your own below the first one.
var Good = []Case{
    {"H2O", map[string]int{"H": 2, "O": 1}},
}

// Bad has the texts that each copy must refuse.
var Bad = []string{}
```

1. Đừng mở các thư mục từ `a` đến `h`. Mở ra thì mất vui.
2. Chọn một công thức theo @alg:tst-choose. Đếm các nguyên tử của nó bằng bút chì.
3. Viết nó thành một dòng mới trong danh sách `Good`. Dòng chữ phải bị từ chối thì ghi vào `Bad`, giữa hai dấu ngoặc nhọn và trong dấu ngoặc kép.
4. Chạy chương trình từ thư mục `examples`: `go run ./F5/cmd/02-hunt`.
5. Điền một hàng của bảng. Đọc những gì các đèn đỏ nói, và đoán xem mỗi bản mang lỗi nào.
6. Làm tiếp cho đến khi cả tám đều đỏ. Nếu bản tên `right` (bản đúng) có đèn đỏ, hãy đếm lại các nguyên tử của bạn.

**Trên giấy, với một người bạn.** Người bạn đóng vai bản sao. Bạn ấy bí mật chọn một trong tám lỗi ở @sec:tst-table và viết số của nó lên một mẩu giấy. Bạn nêu một công thức, hoặc một dòng chữ không phải là công thức. Người bạn trả lời bằng danh sách nguyên tử, hoặc bằng chữ "lỗi", đúng như bản sao ấy sẽ trả lời. Bạn tìm ra con số với càng ít câu hỏi càng tốt. Sau đó hai người đổi vai.

::::

::: figure fig:tst-lab-table {fig=f5-02-lab-hunt-table width=1}
Bảng cho cuộc săn, hàng đầu đã điền sẵn. Hãy chép lại nó, và chừa chỗ cho mười bài kiểm thử.
:::

Đây là đèn đỏ đầu tiên của một người bắt đầu bằng muối ăn:

::: figure fig:tst-lab-red {fig=f5-02-lab-one-red-lamp width=1}
Câu trả lời của chương trình sau khi thêm dòng cho `NaCl`. Mọi bản khác vẫn xanh.
:::

Hãy đọc chậm một dòng như thế. Sodium chloride (natri clorua) đã thành carbon và nitrogen (nitơ), và khối lượng là khối lượng của một nhóm CN. Quy tắc nào biến Cl thành C và Na thành N?

**Bạn nên tìm thấy gì.** Với chín đầu vào của @fig:tst-against, bạn cần sáu. Đây là danh tính của từng bản:

| Bản | Lỗi của nó | Bài ngắn làm lộ lỗi | Nó nói gì |
| -- | ---------------- | ---------- | ---------------- |
| a | 5, lần thứ hai thay lần đầu | `CH3COOH` | C 1, H 1, O 1 |
| b | 7, bỏ qua thứ không biết | `Water` | danh sách trống, 0,000 g/mol |
| c | 3, bỏ qua số sau dấu ngoặc | `Ca(OH)2` | Ca 1, O 1, H 1 |
| d | 1, chỉ chữ cái đầu | `NaCl` | N 1, C 1 |
| e | 8, dấu ngoặc còn mở | `Ca(OH2` | Ca 1, 40,078 g/mol |
| f | 6, bỏ qua số trước nước | `CuSO4·5H2O` | Cu 1, S 1, O 5, H 2 |
| g | 2, chỉ chữ số cuối | `C12H22O11` | C 2, H 2, O 1 |
| h | 4, chỉ nguyên tử cuối | `Ca(OH)2` | Ca 1, O 1, H 2 |

Trên giấy có một mẹo. Một công thức dài có thể làm lộ nhiều lỗi cùng lúc, và mỗi lỗi cho một danh sách khác. Chơi xong, bạn hãy xem @exr:tst-smallest-set.

**Không thành công?** Nếu sau mười bài mà vẫn có bản xanh, hãy xem các bài của bạn giống nhau ở điểm nào. Trong đó có dòng chữ nào phải bị từ chối không? Nếu chương trình hoàn toàn không chạy, hãy đọc thông báo của trình biên dịch. Dòng đầu của nó chỉ nêu tên thư mục. Dòng thứ hai nêu tệp và số dòng, rồi nói một câu kiểu như `possibly missing comma` (có lẽ thiếu dấu phẩy). Khi ấy hãy nhìn vào cuối dòng mới của bạn.

**Thay đổi một điều.** Có một thư mục thứ chín, `mine` (của tôi). Bộ phân tích cú pháp trong đó đúng. Hãy cài vào đó một lỗi của riêng bạn, chỉ một dấu thôi, rồi để một người bạn đi săn. Lỗi hay là lỗi khó tìm và dễ giải thích. Khi biết người bạn đã cần bài kiểm thử nào, hãy đưa bài ấy vào danh sách của mình. (Nghĩ ra một lỗi có khó không? Hãy xem danh sách 24 thay đổi trong `examples/F5/cmd/02-plant/main.go`.)

## Cuộc săn dạy điều gì {#sec:tst-hunt-teaches}

Ở đây bạn vừa làm một việc hiếm có. Bạn biết rằng *có* tám lỗi. Với chương trình của chính mình, bạn không biết điều đó. Bạn thấy đèn xanh, bạn vui, và không ai bảo bạn đi tiếp.

Vậy hãy mang theo con số cuối cùng: bạn đã viết bao nhiêu bài kiểm thử trước khi có đèn đỏ đầu tiên? Chừng ấy bài là khoảng thời gian mà một chương trình sai trông vẫn đúng trong mắt bạn.
