---
title: Những dải dưới một cái gò
source: content/F5-programming-and-data-for-chemists/06-peaks/01-strips-under-a-bump.md
source_hash: 4abffdf7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngọn đèn chiếu qua một cuvet thuỷ tinh mỏng, và một chất lỏng chảy qua cuvet. Chừng nào chất lỏng còn trong, máy dò ở phía sau cho số 0. Rồi có thứ gì đó đi tới và lấy bớt ánh sáng. Tín hiệu leo lên, qua đỉnh rồi hạ xuống. Sau mười hai giây thì hết. Đã có bao nhiêu chất đi qua?

Ở mỗi thời điểm, độ cao của tín hiệu cho biết lúc này trong cuvet có bao nhiêu. Vì thế một tín hiệu cao trong một giây được tính ngang với tín hiệu cao bằng một nửa trong hai giây. Cái cộng dồn lại là độ cao nhân với thời gian, và đó là một diện tích (@sec:are-peak).

## Bảy số đo {#sec:pks-seven}

Máy dò không vẽ đường cong. Cứ hai giây nó viết ra một con số:

| Thời gian, s | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| ---- | -- | -- | -- | -- | -- | -- | -- |
| Signal in mV | 1 | 14 | 61 | 100 | 61 | 14 | 1 |

Hãy nối các điểm bằng đoạn thẳng, rồi từ mỗi số đo kẻ một vạch thẳng xuống đất. Ta có sáu dải, mỗi dải rộng 2 s. Nóc của dải thì nghiêng, nên diện tích của dải là bề rộng nhân với trung bình của hai cạnh bên. Dải đầu có $2 \times (1 + 14)/2 = \qty{15}{mV.s}$. Hãy lấy bút chì và tính năm dải còn lại.

Bạn sẽ được 15, 75, 161, 161, 75 và 15. Tổng của chúng là 502 mV s. Các số đo này lấy từ một đường cong hình chuông (từ đây ta gọi tắt là *chuông*) có $h$ = 100 mV và $\sigma$ = 2 s, làm tròn đến số nguyên, và diện tích chính xác của chuông ấy là 501,3 mV s. Chỉ sáu dải mà tổng đúng đến một phần 700. Các dải không đáng được tốt đến thế, và @sec:pks-step cho thấy vận may dừng ở đâu.

::: figure fig:pks-strips {fig=f5-06-strips width=1}
Mười hai dải dưới cùng cái chuông ấy, lần này mỗi giây một số đo. Con số trong mỗi dải là diện tích của nó, tính bằng mV s.
:::

::: algorithm alg:pks-trapezoid (Diện tích của một pic)
1. Chọn hai giới hạn, một thời điểm đầu và một thời điểm cuối.
2. Chọn nền: một độ cao cho mỗi thời điểm nằm giữa hai giới hạn.
3. Với mỗi dải nằm giữa hai giới hạn, lấy độ cao so với nền ở cạnh trái và ở cạnh phải.
4. Dải ấy có diện tích bằng bề rộng nhân với trung bình của hai độ cao.
5. Cộng các dải lại. Chỗ nào tín hiệu nằm dưới nền thì độ cao là số âm, và cứ cộng nó như thế.
:::

Bước 3 đến bước 5 là việc của máy. Bước 1 và bước 2 là việc của bạn. Cả hai bước ấy đều có chữ "chọn".

## Chín dòng {#sec:pks-nine-lines}

Trước hết chương trình cần biết nền là gì. Nó phải hỏi được: vào lúc này nền cao bao nhiêu? Đó là một câu hỏi có câu trả lời là một con số, vậy nền là một hàm. Ta đặt tên riêng cho loại hàm này, và viết hai loại nền mà lúc nào cũng cần đến.

```go file=examples/F5/peaks/peaks.go region=floor
// Floor gives the height of the floor at the time x.
type Floor func(x float64) float64

// Level is a floor with the same height at all times.
func Level(height float64) Floor {
    return func(x float64) float64 { return height }
}

// Line is a straight floor through two points.
func Line(x1, y1, x2, y2 float64) Floor {
    slope := (y2 - y1) / (x2 - x1)
    return func(x float64) float64 { return y1 + slope*(x-x1) }
}
```

Cả `Level` lẫn `Line` đều là hàm trả lại một hàm, như thang đo của đồ thị ở Chương 4. `Level(0)` là mặt đất trong phép tính bằng bút chì. Bây giờ đến chính diện tích:

```go file=examples/F5/peaks/peaks.go region=area
// Area adds the strips between the signal and the floor, from one limit to the other.
func Area(x, y []float64, from, to float64, floor Floor) (float64, error) {
    if err := check(x, y, from, to, floor); err != nil {
        return 0, err
    }
    sum := 0.0
    for i := 1; i < len(x); i++ {
        middle := (x[i-1] + x[i]) / 2
        if middle < from || middle > to {
            continue // this strip lies outside the limits
        }
        left := y[i-1] - floor(x[i-1])
        right := y[i] - floor(x[i])
        sum = sum + (x[i]-x[i-1])*(left+right)/2
    }
    return sum, nil
}
```

Vòng lặp bắt đầu với `i := 1`, vì một dải cần cả số đo đứng trước nó. Bảy số đo cho sáu dải. Với dải thứ ba, `i` là 3, `x[2]` là 4 và `x[3]` là 6. Hai độ cao là 61 và 100, và 161 được cộng vào tổng. `continue` chuyển ngay sang dải tiếp theo. Một dải thuộc về pic khi *điểm giữa* của nó nằm giữa hai giới hạn. Như vậy mỗi dải hoặc ở hẳn trong, hoặc ở hẳn ngoài, và không dải nào bị tính cho cả hai pic cạnh nhau.

::: figure fig:pks-strip-code {fig=f5-06-strip-code width=1}
Những dòng làm phép cộng của chương trình, và mỗi dòng làm gì với dải thứ ba.
:::

Toàn bộ chương trình nằm trong thư mục `examples/F5/peaks` ở kho mã của cuốn sách này. Bây giờ hãy chạy nó với bảy số đo.

```go file=examples/F5/cmd/06-strips/main.go region=strips
time := []float64{0, 2, 4, 6, 8, 10, 12}       // s
signal := []float64{1, 14, 61, 100, 61, 14, 1} // mV
area, err := peaks.Area(time, signal, 0, 12, peaks.Level(0))
if err != nil {
    fmt.Println(err)
    return
}
fmt.Printf("area %.1f mV s\n", area)
```

```text
$ go run ./F5/cmd/06-strips
area 502.0 mV s
found the limits 0 and 15, and the record goes from 0 to 12
reading 4: found time 3 after 4, and the times must grow
```

Dòng đầu là kết quả tính bằng bút chì. Hai dòng kia có được khi ta cố làm hỏng nó. Ta đòi diện tích đến 15 s, mà ở đó không có số đo nào. Rồi ta đặt một thời điểm sai vào bảng. Trong cả hai trường hợp, một chương trình không có hàm `check` vẫn sẽ in ra một diện tích, và trông nó chẳng khác gì mọi diện tích khác. Ở trường hợp thứ hai, nó sẽ cộng một dải có bề rộng âm mà không nói gì.

## Nó dừng ở đâu? {#sec:pks-limits}

Một cái chuông không bao giờ chạm đến 0. Nó cứ thấp dần ở cả hai bên, mãi mãi. Đặt giới hạn ở đâu thì cũng cắt mất một thứ gì đó. Bao nhiêu?

::: example ex:pks-limits (Hai giới hạn giữ được bao nhiêu)
Một cái chuông bị cắt ở hai bên, cách đỉnh như nhau. Bao nhiêu phần diện tích nằm giữa hai nhát cắt? Chương trình tính điều đó bằng các dải mỏng, rộng 0,01 $\sigma$, với cái chuông cao 1 và rộng 1.

| Giới hạn | bên trong |
| ---- | ------ |
| ±1 $\sigma$ | 68,3 % |
| ±1,5 $\sigma$ | 86,6 % |
| ±2 $\sigma$ | 95,4 % |
| ±2,5 $\sigma$ | 98,8 % |
| ±3 $\sigma$ | 99,7 % |

Bạn không cần biết trước $\sigma$ là mấy giây. Hãy đo độ rộng của pic ở nửa độ cao rồi chia cho 2,355 (@sec:are-gauss). Với bảy số đo trên, độ rộng ấy khoảng 4,7 s, nên $\sigma$ là 2 s. Muốn mất ít hơn 1 phần trăm thì giới hạn phải cách đỉnh 2,6 $\sigma$, ở đây là 5,2 s về mỗi bên.
:::

::: figure fig:pks-share-inside {fig=f5-06-share-inside width=1}
Bốn cặp giới hạn, phần chúng giữ được và phần chúng bỏ lại bên ngoài.
:::

Một pic trông như đã hết ở ±2 $\sigma$ thì thật ra chưa hết. Ở đó tín hiệu vẫn còn 13,5 phần trăm độ cao, và 4,6 phần trăm diện tích nằm bên ngoài. Ở ±3 $\sigma$, nó còn 1,1 phần trăm độ cao. Trên một màn hình vẽ trọn cả pic, bạn khó mà thấy được.

::: figure fig:pks-move-the-limits {fig=f5-06-move-the-limits width=1 interactive=move-the-limits}
Một cái chuông với hai giới hạn ở −1,5 và +2,5 $\sigma$. Giữa chúng là 92,7 phần trăm diện tích. Trên trang web, bạn dời từng giới hạn và đọc tỉ lệ này.
:::

Vậy có nên đặt giới hạn xa hết mức không? Không. Ra ngoài pic thì chẳng được thêm gì, mà các số đo ở đó có nhiễu, và một cái nền hơi sai thì sai trong thời gian dài hơn. @sec:pks-strip-noise sẽ tính điều này thành số. Với một cái chuông, 3 $\sigma$ về mỗi bên là chỗ tốt, còn một pic có đuôi thì cần thêm chỗ ở phía sau (@sec:pks-tail-limits).

::: misconception mis:pks-area-measured (Thiết bị đã đo diện tích)
*Ý nghĩ:* diện tích nằm trong bản báo cáo của thiết bị, có năm chữ số. Vậy là nó đã được đo, giống như nhiệt độ.

*Sự thật:* thứ được đo là các số đo. Diện tích thì tính ra từ các số đo, hai giới hạn và một cái nền, và ba thứ sau là do một người hoặc một bộ quy tắc chọn. Với pic này, việc chọn giới hạn có thể lấy mất 0,3 hoặc 4,6 phần trăm (@sec:pks-limits), và phần sau cho thấy nền có thể lấy mất hơn một nửa. Chúng tôi đã tìm một nghiên cứu xem người học có hay nghĩ như vậy không, và không thấy nghiên cứu nào.
:::

::: figure fig:pks-area-is-given {fig=f5-06-error-area-is-given width=1}
Ý nghĩ sai và con đường đúng. Giữa các số đo và con số cuối cùng có hai lần chọn, và bản báo cáo nên ghi rõ chúng.
:::

::: figure fig:pks-check-limits {fig=f5-06-check-limits width=1}
Dùng cho phần tự kiểm tra: một cái chuông và ba cặp giới hạn.
:::

::: check chk:strips-under-a-bump
1. Trong @fig:pks-check-limits, cặp giới hạn nào làm mất ít hơn 1 phần trăm diện tích?
2. Một bản ghi có 40 số đo. Nó có bao nhiêu dải?
3. Một pic rộng 9,4 s ở nửa độ cao, và đỉnh của nó ở 200 s. Bạn đặt hai giới hạn ở đâu, nếu được phép mất 0,3 phần trăm?
4. Trong `Area`, điều gì sẽ xảy ra nếu vòng lặp bắt đầu với `i := 0`?
:::
