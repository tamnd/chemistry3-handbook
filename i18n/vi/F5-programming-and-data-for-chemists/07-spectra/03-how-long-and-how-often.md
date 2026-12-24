---
title: Dài bao nhiêu, dày bao nhiêu
source: content/F5-programming-and-data-for-chemists/07-spectra/03-how-long-and-how-often.md
source_hash: eb70dd25
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người đo cùng một chất khí bằng cùng một thiết bị. Một người thấy một ngọn đồi trơn, người kia thấy ba mươi vạch sắc nét ở đúng chỗ ấy trên trục. Không ai làm sai. Một người cho gương đi hai milimét, người kia cho nó đi hai xentimét.

## Độ dài tách các vạch {#sec:fou-length}

@fig:fou-cut-shorter cho thấy họ đã làm gì. Đó là một bản ghi, dùng ba lần. Lần đầu ta lấy tất cả, rồi một phần tư, rồi một phần mười hai.

::: figure fig:fou-cut-shorter {fig=f5-07-cut-shorter width=1}
Một bản ghi do máy tính tính ra, có bảy vạch cách nhau 4 cm⁻¹. Trái: ta giữ lại bao nhiêu phần của nó. Phải: phổ. Với $L$ = 1,2 cm có bảy vạch sắc nét, với 0,3 cm có bảy ngọn đồi chạm nhau, và với 0,1 cm chỉ còn một ngọn đồi rộng.
:::

Bạn đã biết lí do từ @sec:fou-beat. Hai màu xuất phát cùng nhịp tại 0. Nếu chúng khác nhau 4 cm⁻¹, thì chúng ngược nhịp ở $1/8$ xentimét và lại cùng nhịp ở $1/4$. Một bản ghi dừng trước đó khá xa chỉ thấy một sóng nhỏ dần, chứ không thấy phách nào. Chỗ khác nhau giữa hai màu chưa hề được ghi lại, và không chương trình nào đem nó về được.

Một vạch rộng bao nhiêu? Ta tính được.

::: derivation der:fou-length-and-line (Độ rộng mà độ dài cho phép) {lean="none: tích phân của một cosin, và một phương trình giải bằng cách thử các con số"}
Một màu duy nhất với số sóng $\tilde\nu_0$ được ghi từ $-L$ đến $L$. Ta hỏi bằng một sóng sai đi $\delta$. Như ở @sec:fou-multiply-and-add, ta nhân rồi lấy trung bình. Tích của hai sóng có một phần chậm, $\cos(2\pi\delta x)$, và một phần nhanh tự triệt tiêu. Trung bình của phần chậm từ $-L$ đến $L$ là
$$ \frac{1}{2L}\int_{-L}^{L}\cos(2\pi\delta x)\,\mathrm{d}x = \frac{\sin(2\pi\delta L)}{2\pi\delta L}. $$ {#eq:fou-line-shape}
Khi $\delta = 0$ nó bằng 1, ở đỉnh của vạch. Nó bằng 0 lần đầu tiên khi góc $2\pi\delta L$ bằng $\pi$, tức là khi $\delta = 1/(2L)$.

Ở đâu thì nó bằng một nửa? Hãy thử vài góc $u$ trong $\sin u/u$: với 1,8 được 0,541, với 1,9 được 0,498, và với 1,895 được 0,500. Vậy $\delta = 1{,}895/(2\pi L) = 0{,}302/L$. Vạch cũng lan sang phía kia chừng ấy, và độ rộng đầy đủ ở nửa độ cao là
$$ \text{width} = \frac{\qty{0.603}{}}{L}. $$ {#eq:fou-width}
:::

Dài gấp đôi thì hẹp đi một nửa. Bản thân màu ấy chẳng có bề rộng nào cả. Cái bạn thấy là hình dạng mà bản ghi đem cho mọi vạch, và bạn không bao giờ thấy một vạch hẹp hơn thế. Rộng hơn thì có thể, nếu các phân tử làm cho nó rộng.

::: figure fig:fou-two-lines {fig=f5-07-two-lines-part width=1}
Hai vạch cao bằng nhau, cách nhau 1 cm⁻¹, với bốn độ dài của bản ghi. Ở $L$ = 0,4 cm và ở 0,6 cm, chúng là một ngọn đồi. Ở 0,8 cm có một chỗ trũng ở giữa, và ở 1,2 cm chúng tách hẳn ra.
:::

Để ước chừng, người ta lấy $1/L$ làm độ phân giải của thiết bị: hiệu đường đi 0,25 cm cho 4 cm⁻¹, và 2 cm cho 0,5 cm⁻¹. Những thiết bị dài nhất đi 10 m để được 0,001 cm⁻¹ [@wikipediaftir2026]. Còn tấm gương thì chỉ đi một nửa quãng ấy.

## Bước đo định ra sóng nhanh nhất {#sec:fou-step}

Bây giờ đến lựa chọn kia. Phải đọc dày đến đâu? Ở phần mở đầu, bạn đã viết ra chuyện gì xảy ra với một sóng 90 vòng trong một giây khi nó được đọc 100 lần.

::: example ex:fou-looks-slow (Sóng nhanh trông như chậm)
Từ số đo này đến số đo sau, sóng 90 vòng đi được $90/100$ vòng. Một mũi tên quay tới 0,9 vòng dừng ở đúng chỗ của một mũi tên quay lùi 0,1 vòng. Vậy các điểm nằm trên một sóng 10 vòng, và sóng ấy chạy lùi.

Một sóng 60 vòng tiến 0,6 hay lùi 0,4 cũng như nhau, nên nó trông như 40. Một sóng 130 vòng tiến 1,3. Vòng đầy không để lại dấu vết, và nó trông như 30.

Cách làm: cứ bớt đi 100, tức là cả nhịp đọc, cho đến khi phần còn lại nằm giữa $-50$ và $+50$.
:::

::: figure fig:fou-slow-that-is-fast {fig=f5-07-slow-that-is-fast width=1}
Một sóng 90 vòng trong một giây (màu nhạt) và 100 số đo trong một giây, ở đây chỉ vẽ một phần năm đầu tiên. Đường nối các điểm quay 10 vòng trong một giây.
:::

Nếu lúc đầu bạn viết 10 thì giỏi lắm. Phép biến đổi có rơi vào cùng cái bẫy ấy không? Ta cho bốn sóng đi qua nó, và in ra câu hỏi nào được câu trả lời lớn nhất.

```go file=examples/F5/cmd/07-slow/main.go region=main
func main() {
    for _, turns := range []float64{30, 60, 90, 130} {
        y := []complex128{}
        for n := 0; n < 100; n++ { // 100 readings in one second
            t := float64(n) / 100
            y = append(y, complex(math.Cos(2*math.Pi*turns*t), 0))
        }
        numbers := transform.Forward(y)
        best := 0
        for j := 0; j <= 50; j++ { // the second half is a mirror
            if cmplx.Abs(numbers[j]) > cmplx.Abs(numbers[best]) {
                best = j
            }
        }
        fmt.Println(turns, "turns per second look like", best)
    }
}
```

```text
$ go run ./F5/cmd/07-slow
30 turns per second look like 30
60 turns per second look like 40
90 turns per second look like 10
130 turns per second look like 30
```

Sóng thứ nhất đủ chậm nên giữ được tên của mình. Ba sóng kia nhận một tên sai. Để hiểu vòng lặp theo `j`, hãy nghĩ đến một ban giám khảo nhớ người cao nhất từ đầu đến giờ và so từng người mới với người ấy. Không có thông báo nào hiện ra, và cũng không thể có, vì chương trình chỉ thấy 100 con số. Với 90 vòng và với 10 vòng, các con số ấy như nhau.

::: law law:fou-half-the-rate (Nửa nhịp đọc) {lean="none: một vòng đầy để mũi tên nguyên như cũ, chỉ là một dòng trong thư viện Mathlib"}
Một sóng chỉ giữ đúng chỗ của mình trong phổ khi nó chậm hơn nửa nhịp đọc. Sóng nhanh hơn thì hiện ra ở một chỗ chậm hơn, và các số đo không cho thấy chuyện ấy đã xảy ra. Với bước $\Delta x$ giữa các số đo, nửa nhịp đọc là $1/(2\Delta x)$.
:::

Hiện tượng hiện ra sai chỗ này gọi là **sự chồng phổ**. Tiếng Anh gọi là *aliasing*, từ chữ *alias*, một tên khác. Nửa nhịp đọc mang tên Harry Nyquist, như bạn đã biết từ @sec:wav-points.

::: figure fig:fou-read-too-seldom {fig=f5-07-read-too-seldom width=1 interactive=read-too-seldom}
Một sóng 9 vòng trong một giây, đọc 10 lần trong một giây. Đường nối các điểm quay một vòng, và quay lùi. Trên trang web, bạn đổi nhịp đọc từ 4 đến 40 lần trong một giây và xem sóng dừng lại ở đâu.
:::

Trong một phổ thì chuyện gì xảy ra? Trục của nó kết thúc ở nửa nhịp đọc. Một vạch nằm quá chỗ ấy không rơi ra khỏi trang giấy. Trang giấy gập lại ở đó, và đáng lẽ vạch đứng bên ngoài nếp gấp bao xa thì nay nó đứng bên trong bấy xa. @fig:fou-folded vẽ một vạch như thế.

::: figure fig:fou-folded {fig=f5-07-folded-line width=1}
Trục gập lại ở nửa nhịp đọc, 1975 cm⁻¹, vì bản ghi này cứ bốn sóng của ánh sáng đỏ mới đọc một lần. Vạch ở 2350 hiện ra ở 1601, và người đọc bất cẩn sẽ đi tìm một chất khác ở đó.
:::

Làm gì để tránh? Phải lo cho ánh sáng trước khi đọc nó. Trong máy đo phổ, một bộ lọc ánh sáng đặt trước đầu dò, hoặc một bộ lọc điện tử đặt sau, bỏ các màu nhanh đi [@herres1984]. Đọc xong rồi thì đã muộn. Nhưng bạn vẫn tìm ra được một vạch có phải là giả hay không: hãy đọc lại với một bước khác. Vạch thật ở yên một chỗ, còn vạch giả nhảy đi.

## Lên kế hoạch cho một bản ghi {#sec:fou-plan}

Có hai quy tắc ấy, bạn lên kế hoạch được cho một phép đo trước khi chạm vào thiết bị.

::: example ex:fou-mirror (Từ điều mong muốn đến số lượng số đo)
*Bước đo.* Mỗi sóng của ánh sáng đỏ một số đo nghĩa là $\Delta x = \qty{632.8}{nm} = \qty{6.328e-5}{cm}$. Nửa nhịp đọc là $1/(2 \times (6{,}328 \times 10^{-5})) = \qty{7901}{cm^{-1}}$. Dao động dãn của các liên kết với hydrogen nằm dưới 4000, nên chỗ còn rộng.

*Độ dài.* Bạn muốn các vạch rộng 2 cm⁻¹. Ở phần sau, ta sẽ chọn cho bản ghi một kết thúc êm, và khi ấy một vạch có độ rộng $1/L$. Vậy $L = 1/2 = \qty{0.5}{cm}$. Gương đi 2,5 mm.

*Số lượng.* Ở một phía của cú vọt có $0{,}5/(6{,}328 \times 10^{-5}) = 7901$ số đo. Trong bảng có thêm hai điều mong muốn nữa.

| Độ rộng của vạch, cm⁻¹ | $L$, cm | Quãng gương đi, mm | Số đo ở một phía |
| --- | --- | --- | --- |
| 2 | 0,5 | 2,5 | 7901 |
| 0,5 | 2 | 10 | 31 606 |
| 0,25 | 4 | 20 | 63 211 |

Muốn vạch hẹp đi một nửa thì mỗi lần phải trả gấp đôi quãng đường, gấp đôi số đo, và gấp đôi thời gian cho một lượt quét.
:::

Hãy để ý ai quyết định điều gì. Độ dài không có tiếng nói nào về sóng nhanh nhất, và bước đo không có tiếng nói nào về độ rộng của vạch. Người ta lẫn hai thứ này suốt. Nếu hai vạch không chịu tách ra, đọc dày hơn trên cùng một độ dài chẳng giúp được gì. Nếu một vạch đứng sai chỗ, một bản ghi dài hơn chỉ làm nó thành một vạch giả sắc nét hơn.

::: figure fig:fou-check-alias {fig=f5-07-check-alias width=1}
Dùng cho phần tự kiểm tra: hai phổ của cùng một cái đèn. Chúng được đọc với hai bước khác nhau, và trục của mỗi phổ kết thúc ở nửa nhịp đọc của nó.
:::

::: check chk:how-long-and-how-often
1. Trong @fig:fou-check-alias có một vạch không thật. Vạch nào? Chỗ đúng của nó ở đâu?
2. Bạn đọc 40 lần trong một giây. Các sóng 15, 25, 38 và 42 vòng trong một giây hiện ra ở đâu?
3. Hai vạch cách nhau 2 cm⁻¹. $L$ phải dài khoảng bao nhiêu để bạn thấy được hai vạch? Gương đi quãng nào?
4. Một bản ghi có 4000 số đo ở mỗi phía, mỗi sóng của ánh sáng đỏ một số đo. Một người bạn đề nghị đọc dày gấp đôi trên cùng quãng ấy. Cái gì tốt lên, và cái gì giữ nguyên?
:::

Trong các hình của ta, vạch nào cũng có hình gọn gàng. Hãy cắt một bản ghi thật ở $L$, và dưới chân mỗi vạch sẽ mọc ra một thứ xấu xí.
