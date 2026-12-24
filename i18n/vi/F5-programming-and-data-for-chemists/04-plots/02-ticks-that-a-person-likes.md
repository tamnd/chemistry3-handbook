---
title: Những vạch chia dễ đọc
source: content/F5-programming-and-data-for-chemists/04-plots/02-ticks-that-a-person-likes.md
source_hash: ed721b40
translator: agent:vi-2026-12
reviewed_by: ""
---

Giờ bạn đặt được một điểm vào chỗ của nó. Nhưng người xem đồ thị thì đi đường ngược lại. Họ thấy một điểm và muốn biết con số. Các *vạch chia* là chiếc thang cho họ: những gạch nhỏ trên trục, mỗi gạch có một con số. Chúng nên nằm ở đâu?

## Hai trục cho một đường cong {#sec:plt-ticks-two}

Một chương trình vụng về chia trục thành những phần bằng nhau rồi ghi ra bất cứ số nào hiện lên. Bên trái của @fig:plt-good-ticks được làm như thế, với bước 7,3 s. Không có gì sai ở đó. Số nào cũng nằm đúng chỗ. Bây giờ hãy thử đọc thời điểm của điểm màu xanh.

::: figure fig:plt-good-ticks {fig=f5-04-good-ticks width=1}
Cùng những số đo ấy, với vạch chia cách nhau 7,3 s và cách nhau 10 s. Số đo màu xanh được lấy lúc nào?
:::

Bên phải, bạn thấy ngay: nằm giữa 30 và 40, vậy là 35 s. Bên trái, điểm nằm trước 36,5 một chút. Có lẽ hai phần mười của một bước 7,3? Bạn với tay lấy máy tính. Một vạch chia tốt là vạch mà bạn tính nhẩm được từ đó: một nửa của nó, một phần năm của nó, vạch kế tiếp, vạch sau nữa.

Người ta thích những bước nào? Hãy nhìn cái thước kẻ, những tờ tiền trong ví, các quả cân của một chiếc cân cũ. Bạn thấy 1, 2 và 5, rồi 10, 20 và 50.

::: figure fig:plt-ladder {fig=f5-04-one-two-five width=1}
Chiếc thang của các bước. Nó kéo dài mãi về cả hai phía, và nấc nào cũng gấp 2 hoặc 2,5 lần nấc trước.
:::

Vì sao lại là những số ấy? Giữa hai vạch chia bạn thường cần một giá trị ở quãng giữa, và bạn cần đếm dọc theo trục mà không phải nghĩ. Với bước 2 bạn đếm 2, 4, 6, 8, 10. Với bước 5 bạn đếm 5, 10, 15, 20. Với bước 3 bạn không bao giờ gặp 10 hay 100. Các số 1, 2 và 5 chia hết 10, vì thế bạn luôn gặp các số chục.

## Cách chọn {#sec:plt-ticks-rule}

Chiếc thang có một nấc cho mọi khoảng số. Làm sao tìm ra nấc đúng? Nhiều vạch quá thì chúng dính vào nhau, ít quá thì bạn lạc giữa hai vạch. Vậy ta nói trước mình muốn nhiều nhất bao nhiêu vạch, rồi lấy bước nhỏ nhất còn giữ được giới hạn ấy.

::: algorithm alg:plt-ticks (Chọn vạch chia)
1. Nói xem có nhiều nhất bao nhiêu vạch, gọi là $n$. Với một hình trong sách, 5 đến 8 là vừa.
2. Chia khoảng số cho $n$, rồi đi xuống luỹ thừa của mười gần nhất.
3. Từ đó đi lên chiếc thang, 1, 2, 5, 10, 20 lần con số này, và đếm số vạch cho từng bước.
4. Lấy bước đầu tiên không cần quá $n$ vạch.
5. Các vạch chia là các bội số của bước nằm trong khoảng số.
:::

Hãy để ý bước 5. Các vạch bắt đầu ở một *bội số của bước*, chứ không ở đầu trục. Trục có thể bắt đầu ở chỗ mà dữ liệu cần, nhưng các vạch chia vẫn nằm ở số tròn.

::: example ex:plt-ticks (Hai khoảng số, làm bằng tay)
*Độ hấp thụ.* Khoảng số đi từ 0,0835 đến 0,2217, và ta muốn nhiều nhất 8 vạch. $(0{,}2217 - 0{,}0835)/8 = 0{,}0173$, và luỹ thừa của mười ngay bên dưới là 0,01. Bước 0,01 cho các vạch 0,09; 0,10 và cứ thế đến 0,22, tất cả là 14 vạch. Nhiều quá. Bước 0,02 cho 0,10; 0,12; 0,14; 0,16; 0,18; 0,20; 0,22. Có 7 vạch, và ta dừng.

*Một nhiệt độ.* Khoảng số đi từ 273 K đến 314 K, nhiều nhất 6 vạch. $41/6 = 6{,}8$, nên ta bắt đầu với 1 và thấy 42 vạch. Bước 2 cho 21, bước 5 cho 8. Bước 10 cho 280, 290, 300 và 310. Bốn vạch, và ta dừng.
:::

Nếu bạn cho phép 8 vạch cho nhiệt độ thì bạn được bước 5. Không có một đáp án đúng duy nhất, và một người có thể chọn khác. Quy tắc chỉ bảo đảm rằng dù ra kết quả nào thì người ta cũng đọc được.

## Quy tắc trong Go, và một vạch chia bị mất {#sec:plt-ticks-go}

```go file=examples/F5/plot/scale.go region=ticks
// Ticks gives the round numbers from lo to hi. It takes the smallest step
// of 1, 2, 5, 10, 20, 50 and so on that needs no more than n of them.
func Ticks(lo, hi float64, n int) []float64 {
    ticks := []float64{}
    if !(lo < hi) || n < 2 {
        return ticks
    }
    unit := math.Pow(10, math.Floor(math.Log10((hi-lo)/float64(n))))
    for _, k := range []float64{1, 2, 5, 10, 20} {
        step := k * unit
        first := math.Ceil(lo/step-1e-9) + 0 // + 0 makes 0 of -0
        last := math.Floor(hi/step + 1e-9)
        if last-first+1 <= float64(n) {
            for i := first; i <= last; i++ {
                ticks = append(ticks, i*step)
            }
            return ticks
        }
    }
    return ticks
}
```

Hãy đi qua đoạn mã với @alg:plt-ticks đặt bên cạnh. `math.Log10` là logarit cơ số mười. `math.Floor` đi xuống số nguyên gần nhất, còn `math.Ceil` đi lên. Vậy `unit` là luỹ thừa của mười trong bước 2. Rồi `first` và `last` cho biết những bội số nào của bước nằm trong khoảng số. Các vạch được đếm trước khi có vạch nào được làm ra. Ta in hai khoảng số của ví dụ:

```go file=examples/F5/cmd/04-ticks/main.go region=ranges
fmt.Printf("%.2f\n", plot.Ticks(0.0835, 0.2217, 8))
fmt.Printf("%.0f\n", plot.Ticks(273, 314, 6))
```

```text
[0.10 0.12 0.14 0.16 0.18 0.20 0.22]
[280 290 300 310]
```

Có hai chi tiết nhỏ trong đoạn mã trông lạ mắt, và chi tiết nào cũng có chuyện của nó. Chi tiết thứ nhất là `1e-9`. Hãy lấy một trục từ 0 đến 0,3 với bước 0,1. Vạch cuối phải là vạch số $0{,}3/0{,}1 = 3$. Ta hỏi máy:

```go file=examples/F5/cmd/04-ticks/main.go region=lost
hi, step := 0.3, 0.1
fmt.Println(hi/step, math.Floor(hi/step), math.Floor(hi/step+1e-9))
```

```text
2.9999999999999996 2 3
```

Đây là sai số làm tròn của @sec:tst-equal, ở một chỗ mới. Thương số nhỏ hơn 3 một sợi tóc, `math.Floor` đi xuống 2, và vạch ở 0,3 biến mất. Trục kết thúc mà không có con số nào ở cuối, và không có thông báo nào. Cộng thêm một phần tỉ của một bước thì vạch chia ấy trở lại, mà lượng thêm vào vẫn quá nhỏ để kéo theo một vạch không thuộc về chỗ đó.

Chi tiết thứ hai là `+ 0`. Khi chúng tôi vẽ hình đầu tiên bằng chương trình này, nó ghi `-0` ở đầu cả hai trục. Lúc ấy mọi bài kiểm thử đều xanh. Máy có hai số không, trong đó một số mang dấu trừ, và `math.Ceil` đã trả về nhầm số ấy. Hai số này *bằng nhau*, nên bài kiểm thử so sánh các con số không phân biệt được chúng. Chúng tôi tìm ra nhờ nhìn vào hình. Sau đó chúng tôi viết bài kiểm thử đáng lẽ đã thấy được lỗi ấy, như @alg:tst-choose yêu cầu. Bài kiểm thử thấy thứ mà nó so sánh, con mắt thấy thứ khác. Hãy dùng cả hai.

## Khi các con số trải qua nhiều luỹ thừa của mười {#sec:plt-ticks-log}

Bốn dung dịch trên bàn của bạn có nồng độ 0,001; 0,01; 0,1 và 1 mol/L. Trên một trục bình thường từ 0 đến 1, trong khung rộng 400 điểm ảnh, ba dung dịch đầu nằm cách đầu trục 0,4; 4 và 40 điểm ảnh. Hai dung dịch đầu dính thành một chấm. Với một bộ số như thế, bạn dùng một trục mà trên đó mỗi *lần nhân mười* có cùng chiều dài (@fig:plt-log). Bạn đã gặp nó dưới dạng cái thước thứ hai cho pH (@sec:lgs-second-ruler), và giấy kẻ sẵn cho nó đã được in từ lâu trước khi có màn hình (@sec:lgs-paper).

::: figure fig:plt-log {fig=f5-04-log-axis-ticks width=1}
Trục logarit từ 0,001 đến 1 mol/L. Các vạch chia giữa hai luỹ thừa của mười nằm ở 2 lần và 5 lần luỹ thừa ấy.
:::

Chương trình của ta không cần sửa gì cho việc này. Bạn đưa cho thang đo logarit của các con số, và hai đầu mút là −3 và 0. Có hai điều nên biết. Các vạch ở 2 và 5 không cách đều nhau: 0,002 nằm ở 0,30 quãng đường từ 0,001 đến 0,01, còn 0,005 nằm ở 0,70. Người không nhận ra rằng trục là logarit sẽ đọc điểm chính giữa là 0,0055, trong khi nó là 0,0032. Vậy hãy ghi các vạch ở giữa, hoặc nói rõ trong chú thích. Và trên trục này không có số 0. Một số đo bằng 0 không có chỗ, và chương trình nào bỏ nó ra mà không nói một lời thì đã làm mất của bạn một mẫu.

## Con số cần đơn vị của nó {#sec:plt-unit}

Một vạch chia ghi "2" chẳng nói lên điều gì chừng nào chưa ai nói hai cái gì. @fig:plt-unit có bốn cách ghi chữ ở trục, và hai cách trong đó là cái bẫy.

::: figure fig:plt-unit {fig=f5-04-unit-on-the-axis width=1}
Bốn nhãn cho cùng một trục. Nhãn thứ hai có thể đọc theo hai cách, và hai cách đọc ấy khác nhau một triệu lần.
:::

Hãy nhìn dòng thứ hai. "$c \times 10^3$ (mol/L)" có nghĩa là các con số *đã được* nhân với một nghìn? Khi đó số 2 là 0,002 mol/L. Hay người ta bảo bạn bây giờ hãy nhân lên? Khi đó nó là 2000 mol/L. Cả hai cách đều có người dùng, và không ai nhìn ra tác giả nghĩ đến cách nào. Hãy lấy một đơn vị khiến luỹ thừa của mười trở nên thừa: mmol/L.

Nhãn thứ tư, $c$ / (mmol/L), là một phép chia. Nồng độ chia cho đơn vị của nó là một con số thuần tuý, và chính con số ấy đứng ở vạch chia (@sec:rep-table). Cách này chính xác, và tập sách về đo lường dùng nó trong các bảng. Với người không biết quy tắc ấy, "$c$ theo mmol/L" nói cùng điều đó bằng lời thường. Trong cuốn sách này chúng tôi viết như vậy.

::: figure fig:plt-check-ticks {fig=f5-04-check-ticks width=1}
Dùng cho phần tự kiểm tra: ba bộ vạch chia cho cùng một khoảng số, từ 0,4 đến 9,7.
:::

::: check chk:ticks-that-a-person-likes
1. Khoảng số trong @fig:plt-check-ticks đi từ 0,4 đến 9,7, và có thể có nhiều nhất 6 vạch chia. @alg:plt-ticks chọn bộ nào trong ba bộ? Hai bộ kia có gì không ổn?
2. Những nấc nào của chiếc thang nằm giữa 0,03 và 3?
3. Trục của một đồ thị bắt đầu ở 0,4. Có bắt buộc phải có vạch chia ở 0,4 không? Vì sao?
4. Trên một trục có nhãn "$m \times 10^{-3}$ (g)", và một điểm nằm ở 5. Hãy nêu hai khối lượng mà điều này có thể chỉ, rồi viết một nhãn chỉ có một nghĩa.
:::
