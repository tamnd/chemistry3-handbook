---
title: Ba con số từ năm quy tắc
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/07-dipole-by-three.md
source_hash: "484e3283"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã làm mọi bước của bài thực hành này. Chưa có người nào làm chúng bằng máy tính bỏ túi cho cuốn sách.

## Câu hỏi

Bạn cần các điện tích cho hai việc. Việc thứ nhất là một trường lực cho nước. Việc thứ hai là một câu trong một buổi nói chuyện, về chỗ mà các electron nghiêng tới. Bạn lấy quy tắc nào trong năm quy tắc cho mỗi việc? Hãy viết lựa chọn của bạn ra ngay bây giờ. Bạn sẽ thử nó bằng một con số mà tự nhiên biết.

::: lab lab:chg-dipole-by-three (Moment lưỡng cực từ các điện tích) {kind=data data=Q2/charges-3}

Số liệu nằm trong `data/Q2/charges-3`, từ các lần chạy của chính chúng tôi với B3LYP. Bạn cần các bảng `places.csv`, `charges.csv` và `dipoles.csv`. Với $\ce{H2O}$ thì mọi thứ đã ở đây, nên một máy tính bỏ túi là đủ. Dọc theo trục giữa của phân tử, cả hai nguyên tử hydrogen cách nguyên tử oxygen 59,73 pm. Bảng cho điện tích của *một nguyên tử hydrogen* theo đơn vị $e$.

| Bộ hàm | Mulliken | Löwdin | nội tại | Hirshfeld | trường | đám mây, D |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| STO-3G | 0,1785 | 0,1235 | 0,2323 | 0,1137 | 0,2922 | 1,66 |
| 6-31G* | 0,3971 | 0,3080 | 0,3386 | 0,1717 | 0,3749 | 2,09 |

1. Đặt gốc toạ độ ở nguyên tử oxygen. Khi ấy chỉ hai nguyên tử hydrogen được tính. Cả hai nằm ở cùng độ cao dọc theo trục giữa. Vậy moment lưỡng cực bằng hai lần điện tích của một nguyên tử hydrogen nhân với độ cao này. Với độ cao tính bằng pm và điện tích tính bằng $e$, hãy nhân với 0,04803 để được D.
2. Làm việc này cho mỗi quy tắc trong năm quy tắc và cả hai bộ hàm, tổng cộng mười phép tính.
3. Vẽ mười điểm lên tờ giấy của @fig:chg-lab-dipole: theo chiều ngang là moment lưỡng cực của đám mây, theo chiều dọc là moment từ các điện tích. Trên nét đứt, hai bên bằng nhau.
4. Với mỗi quy tắc, tính hai độ lệch, điện tích trừ đám mây, và trung bình của hai độ lệch ấy khi bỏ dấu đi.
5. Tính độ lệch của hai đám mây so với giá trị đo được, 1,86 D.
6. *Để chương trình kiểm tra bạn.* Trong thư mục `examples`, chạy `go run ./Q2/cmd/11-water-from-three ../data/Q2`. Nó in ra moment lưỡng cực theo mỗi quy tắc cho mọi lần chạy có trong thư mục. Bảy phân tử nữa và hai bộ lớn hơn còn chưa đến.

:::

::: figure fig:chg-lab-dipole {fig=q2-11-lab-dipole-by-three width=1}
Tờ giấy cho đồ thị. Điểm đặc: giá trị đo được của nước [@cccbdbdipoles2022], vẽ ở phía trên giá trị từ đám mây của mỗi lần chạy. Một điểm đứng cách nét đứt bao xa, đó là sai số của đám mây.
:::

```go file=examples/Q2/poles/poles.go region=dipole
// Dipole adds up charge times place. The charges are in e, the places in pm, and the
// result is in D.
func Dipole(q []float64, at [][3]float64) (d [3]float64) {
    for i := range q {
        for c := range d {
            d[c] += Debye * q[i] * at[i][c]
        }
    }
    return d
}
```

## Bạn sẽ thấy gì {#sec:chg-lab-dipole-found}

Hãy tự làm các phép tính của bạn trước. Đây là kết quả của chúng tôi, tính bằng D:

| Bộ hàm | đám mây | Mulliken | Löwdin | nội tại | Hirshfeld | trường |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| STO-3G | 1,66 | 1,02 | 0,71 | 1,33 | 0,65 | 1,68 |
| 6-31G* | 2,09 | 2,28 | 1,77 | 1,94 | 0,99 | 2,15 |
| độ lệch trung bình | | 0,42 | 0,64 | 0,24 | 1,06 | 0,04 |

Các điện tích từ trường ở gần đường thẳng trong cả hai bộ. Chúng được làm ra cho việc này: điện thế bên ngoài phân tử đã chứa moment lưỡng cực ở trong. Các điện tích của quy tắc Hirshfeld lần nào cũng thiếu hơn một nửa. Quy tắc Mulliken nằm thấp hơn hẳn đường thẳng trong một bộ và cao hơn đường thẳng trong bộ kia.

Vậy cho trường lực, hãy lấy các điện tích từ trường. Cho câu trong buổi nói chuyện, đừng lấy điện tích nào cả. Hãy nói rằng moment lưỡng cực bằng 1,86 D và chỉ về phía các nguyên tử hydrogen.

*Hai độ lệch khác nhau.* Các điểm so với *đám mây* thì thử quy tắc. Đám mây so với *phép đo* thì thử phương pháp và bộ hàm. Một quy tắc có thể đúng mà đám mây sai, và khi ấy hai độ lệch có thể triệt tiêu nhau. Trong bảng của chúng tôi, quy tắc Löwdin trong 6-31G* cho 1,77 D, chỉ cách giá trị đo được 0,09 D. Trông nó tốt, mà đó là một đám mây nghiêng quá nhiều, bị cắt bằng một quy tắc cho quá ít. Nếu bạn so các điện tích với phép đo chỉ trong một bước, bạn không bao giờ biết được điều đó.

## Thay đổi một điều

- Dời gốc toạ độ của nước đi 100 pm. Không có gì được thay đổi. Nếu có gì thay đổi, hãy xem lại tổng của ba điện tích của bạn.
- Mỗi nguyên tử hydrogen cần điện tích nào để tạo ra đúng moment lưỡng cực của đám mây? Hãy tính cho cả hai bộ, và so với cột của trường.
- Hãy lấy hình dạng đo được của @ex:chg-water-from-three thay cho hình dạng của chúng tôi. Mười con số dời đi bao nhiêu?
