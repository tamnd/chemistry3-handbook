---
title: Tám con số
source: content/F5-programming-and-data-for-chemists/07-spectra/01-eight-numbers.md
source_hash: 6da5f9fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thiết bị đọc điện áp tám lần, với bước bằng nhau, và đây là những gì nó viết ra:

$$ \qty{1.5}{} \qquad \qty{0.354}{} \qquad \qty{0}{} \qquad \qty{-0.354}{} \qquad \qty{-1.5}{} \qquad \qty{-0.354}{} \qquad \qty{0}{} \qquad \qty{0.354}{} $$

Có người bảo bạn rằng trong đó giấu hai sóng. Những sóng nào? Nếu vẽ các điểm ra, bạn thấy một thứ đi xuống rồi lại đi lên. Nó không phải là một sóng gọn gàng, vì hai đầu quá nhọn và ở giữa quá phẳng. Nhìn kĩ hơn cũng chẳng ích gì. Ta cần một cách để hỏi.

## Nhân rồi cộng {#sec:fou-multiply-and-add}

Trước hết hãy hỏi: trong đó có sóng nào quay một vòng trong tám số đo không? Viết sóng ấy bên dưới các số đo, nhân từng cặp, rồi cộng tám tích lại. @fig:fou-multiply vẽ ra công việc này.

::: figure fig:fou-multiply {fig=f5-07-multiply-and-add width=1}
Câu hỏi "một vòng?" trong ba hàng. Các số đo, sóng quay một vòng, và các tích. Cả tám tích đều bằng 0 hoặc lớn hơn, và cộng lại được 4.
:::

Tích thứ nhất là $1{,}5 \times 1 = 1{,}5$, tích thứ hai là $0{,}354 \times 0{,}707 = 0{,}25$, và cứ thế. Chỗ nào số đo xuống dưới 0 thì sóng cũng xuống dưới 0, mà âm nhân âm là dương. Không có gì triệt tiêu. Tổng là $1{,}5 + 0{,}25 + 0 + 0{,}25 + 1{,}5 + 0{,}25 + 0 + 0{,}25 = 4$.

Bây giờ hãy hỏi về hai vòng. Sóng quay hai vòng là 1; 0; −1; 0; 1; 0; −1; 0. Chỉ có hai tích khác 0, $1{,}5 \times 1$ và $-1{,}5 \times 1$, và tổng bằng 0. Trong các số đo không có sóng nào như thế.

::: example ex:fou-eight (Tám câu hỏi, tám câu trả lời)
Ta đi tiếp với ba vòng. Sóng là 1; −0,707; 0; 0,707; −1; 0,707; 0; −0,707. Các tích là 1,5; −0,25; 0; −0,25; 1,5; −0,25; 0 và −0,25. Tổng của chúng là 2.

Làm như vậy từ 0 vòng đến 7 vòng, bạn được tám câu trả lời:

| Số vòng trong bản ghi | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| ------ | - | - | - | - | - | - | - | - |
| Tổng | 0 | 4 | 0 | 2 | 0 | 2 | 0 | 4 |

Tổng bằng 4 nghĩa là gì? Hãy lấy một sóng cao 1 và nhân nó với chính nó. Các bình phương có trung bình là một nửa, nên tám cái cộng lại được 4. Với $N$ số đo, một sóng có độ cao $h$ cho $hN/2$. Vậy sóng quay một vòng có độ cao 1, và sóng quay ba vòng có độ cao $2/4 = 0{,}5$.

Hãy thử lại. Ở số đo thứ nhất, cả hai sóng đều đang ở đỉnh, và $1 + 0{,}5 = 1{,}5$. Ở số đo thứ hai chúng là $0{,}707$ và $0{,}5 \times (-0{,}707)$, cộng lại được $0{,}354$. Khớp.
:::

::: figure fig:fou-eight-readings {fig=f5-07-eight-readings width=1}
Các số đo đi vào ở bên trái, và bên phải đi ra một con số cho mỗi câu hỏi. Các câu trả lời 5, 6 và 7 nhắc lại điều mà 3, 2 và 1 đã nói.
:::

Trong @fig:fou-ask-each, bạn còn hỏi được về những số vòng không nguyên, và xem các tích triệt tiêu hay cộng dồn ra sao.

::: figure fig:fou-ask-each {fig=f5-07-ask-each-frequency width=1 interactive=ask-each-frequency}
Câu hỏi "ba vòng?". Có tích nằm trên 0, có tích nằm dưới, và còn dư lại 2. Trên trang web, bạn kéo con trượt từ 0 đến 4 vòng và thấy tổng cho từng số vòng.
:::

## Những cây kim đồng hồ {#sec:fou-clock-hands}

Hai sóng của ta đã tử tế với ta. Cả hai đều bắt đầu ở đỉnh. Nếu một sóng bắt đầu muộn một phần tư vòng thì cách làm của ta sẽ cho tổng 0, dù sóng vẫn ở đó. Muốn bắt được nó, với mỗi số vòng ta cần thêm câu hỏi thứ hai, bằng một sóng bắt đầu ở 0.

Một [[complex-number]] hỏi cả hai câu cùng lúc. Hãy nghĩ đến một mũi tên có độ dài 1 đang quay, như trong @sec:wav-turns-add. Hai cái bóng của nó chính là hai sóng ấy. Vậy ta coi mỗi số đo là độ dài của một mũi tên, quay mũi tên ấy, rồi đặt các mũi tên nối đuôi nhau. @fig:fou-clock làm điều đó với tám số đo của ta.

::: figure fig:fou-clock {fig=f5-07-clock-hands width=1}
Mỗi số đo là một mũi tên. Với câu hỏi "một vòng?", mũi tên thứ hai được quay một phần tám vòng, mũi tên thứ ba hai phần tám, và cứ thế. Số đo nào dưới 0 thì mũi tên chỉ ngược lại. Đặt nối đuôi nhau, tám mũi tên với tới 4. Với câu hỏi "hai vòng?", chúng dẫn trở về chỗ xuất phát.
:::

Ta quay ngược hướng với chính sóng ấy. Sóng quay ngược chiều kim đồng hồ thì phép quay theo chiều kim đồng hồ giữ nó đứng yên, và cái gì đứng yên thì cộng dồn lên. Đó là cái sàng của @sec:wav-mean, lần này với một cái bảng thay cho đường cong.

::: definition def:fou-dft (Biến đổi Fourier rời rạc) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Biến đổi Fourier rời rạc** của $N$ số đo $y_0, y_1, \dots, y_{N-1}$ là danh sách gồm $N$ số
$$ Y_j = \sum_{n=0}^{N-1} y_n\,\mathrm{e}^{-\mathrm{i}2\pi jn/N}, \qquad j = 0, 1, \dots, N-1. $$ {#eq:fou-dft}
Số $Y_j$ thuộc về sóng quay trọn $j$ vòng trong cả bản ghi. Độ dài $|Y_j|$ cho biết trong đó có bao nhiêu phần của sóng này, còn góc của nó cho biết sóng bắt đầu ở đâu.
:::

Đó là [[fourier-transform]] cho người có một cái bảng mà không có đường cong. Có sách đặt trước tổng một thừa số như $1/N$. Khi ấy mọi con số đều nhỏ đi, ngoài ra không có gì khác. Trước khi so hai độ cao, hãy tra xem chương trình của bạn dùng cách nào.

## Phép cộng bằng Go {#sec:fou-forward}

Trong Go, số phức có một kiểu riêng, `complex128`. Nó chứa hai số `float64`, và `complex(3, 4)` đặt chúng vào. Bạn cũng có thể viết `3 + 4i`. Phép cộng và phép nhân chạy đúng như bạn nghĩ, `real(z)` và `imag(z)` cho hai phần, và `cmplx.Abs(z)` trong hộp `math/cmplx` cho độ dài, ở đây là 5.

Trước hết là mũi tên. Nó có độ dài 1, và chỉ vào chỗ cây kim đứng sau `n` bước, khi một vòng đầy có `all` bước.

```go file=examples/F5/transform/transform.go region=hand
// hand gives the arrow of length 1 after n steps against the clock.
// One full turn has as many steps as all says.
func hand(n, all int) complex128 {
    angle := 2 * math.Pi * float64(n%all) / float64(all)
    return complex(math.Cos(angle), math.Sin(angle))
}
```

Dấu `%` cho phần dư của một phép chia. Sau 11 bước trên vòng 8 bước, cây kim đứng đúng chỗ nó đã đứng sau 3 bước, và `11%8` là 3.

Và bây giờ là @eq:fou-dft. Hai vòng lặp làm việc này: vòng lặp ngoài đi qua các câu hỏi, vòng lặp trong đi qua các số đo.

```go file=examples/F5/transform/transform.go region=forward
// Forward gives one number for each frequency: 0 turns, 1 turn, 2 turns
// and so on, in the time of the whole record.
func Forward(y []complex128) []complex128 {
    result := []complex128{}
    for j := range y { // j turns in the whole record
        sum := 0 + 0i
        for n, reading := range y {
            sum += reading * hand(-j*n, len(y))
        }
        result = append(result, sum)
    }
    return result
}
```

Hãy theo dõi ví dụ với một vòng, tức là `j` bằng 1. Khi `n` bằng 1, số đo là 0,354, và `hand(-1, 8)` là mũi tên đi một bước theo chiều kim đồng hồ, $0{,}707 - 0{,}707\,\mathrm{i}$. Tích của chúng, $0{,}25 - 0{,}25\,\mathrm{i}$, đi vào tổng. Khi `n` bằng 7, tích là $0{,}25 + 0{,}25\,\mathrm{i}$. Hai phần có $\mathrm{i}$ triệt tiêu, và còn lại 0,5, như trên giấy. Dấu `+=` có nghĩa là: cộng cái đứng bên phải vào cái hộp bên trái.

Cả chương trình nằm trong thư mục `examples/F5/transform` của kho mã của sách này. Một chương trình nhỏ gọi nó với tám số đo của ta:

```go file=examples/F5/cmd/07-eight/main.go region=main
func main() {
    y := []complex128{1.5, 0.354, 0, -0.354, -1.5, -0.354, 0, 0.354}
    numbers := transform.Forward(y)
    readings := transform.Back(numbers)
    for j := range numbers {
        fmt.Printf("%d %6.2f %7.3f\n", j, real(numbers[j]), real(readings[j]))
    }
}
```

```text
$ go run ./F5/cmd/07-eight
0   0.00   1.500
1   4.00   0.354
2  -0.00  -0.000
3   2.00  -0.354
4   0.00  -1.500
5   2.00  -0.354
6   0.00  -0.000
7   4.00   0.354
```

Cột thứ nhất ghi câu hỏi, cột thứ hai ghi tám câu trả lời của ta. Dấu trừ đứng trước số 0 là chút dư rất nhỏ của phép làm tròn, và không có nghĩa gì. Còn cột thứ ba là gì?

## Đi rồi về {#sec:fou-there-and-back}

Hàm `Back` làm gần như hệt `Forward`. Nó quay theo hướng kia, ngược chiều kim đồng hồ, và cuối cùng chia cho $N$. Thế là các số đo trở lại, đủ cả tám.

::: law law:fou-there-and-back (Đi rồi về) {lean="none: một tổng hữu hạn của các mũi tên quay; thư viện Mathlib có sẵn cho dạng biến đổi của riêng nó"}
Từ các số $Y_j$, ta tính lại được các số đo mà không mất gì:
$$ y_n = \frac{1}{N}\sum_{j=0}^{N-1} Y_j\,\mathrm{e}^{\mathrm{i}2\pi jn/N}. $$ {#eq:fou-back}
Điều này đúng cho $N$ số đo bất kì, nếu giữ lại đủ cả $N$ con số.
:::

::: figure fig:fou-there-and-back {fig=f5-07-there-and-back width=1}
Tám số đo, tám con số, tám số đo. Lượt đi không mất gì, nên lượt về không thiếu gì.
:::

Vì sao lại được như vậy? Hãy thay @eq:fou-dft vào @eq:fou-back và hỏi xem số đo $y_m$ gửi đến chỗ $n$ bao nhiêu phần của mình. Đó là trung bình của $N$ mũi tên, mũi tên sau quay thêm $(n-m)/N$ vòng so với mũi tên trước. Nếu $m = n$, tất cả chỉ về một hướng, và trung bình bằng 1. Nếu không, chúng rải đều trên những vòng đầy, và trung bình bằng 0. Vậy số đo nào cũng về đến nhà, và không số đo nào khác đi lạc theo.

Điều này gỡ một mối ngờ mà nhiều người có. Phép biến đổi không thêm gì vào số liệu, và cũng không giấu gì. Tám con số đi vào, và cùng những hiểu biết ấy đi ra theo một thứ tự khác. Một phổ thiếu điều gì, thì hoặc điều ấy vốn không có trong bản ghi, hoặc ai đó đã bỏ nó đi ở một bước khác.

Trong cái bảng còn một thứ trông như thừa. Các câu trả lời 5, 6 và 7 lại là các câu trả lời 3, 2 và 1. @fig:fou-mirror-half cho thấy điều này với một bản ghi dài hơn.

::: figure fig:fou-mirror-half {fig=f5-07-mirror-half width=0.9}
Các độ dài $|Y_j|$ cho 32 số đo của hai sóng (bịa ra). Nửa bên phải là ảnh trong gương của nửa bên trái. Các chương trình chỉ vẽ nửa bên trái.
:::

Bảy vòng theo chiều kim đồng hồ trông như một vòng ngược chiều, nếu bạn chỉ thấy tám vị trí. Với những số đo thường, không có phần ảo, thì cả hai đều có mặt và chia đều nhau. Vậy 1024 số đo cho 513 câu trả lời khác nhau, từ 0 đến 512 vòng, và chương trình vẽ những câu trả lời ấy. Nhưng mỗi câu trả lời là một mũi tên mang hai con số, nên đếm lại thì vẫn đủ.

## Cách nhanh {#sec:fou-fast-way}

Phải làm bao nhiêu việc? Mỗi câu hỏi trong $N$ câu cần $N$ tích. Đó là 64 với tám số đo, và là $1024 \times 1024$, khoảng một triệu, với bản ghi của máy đo phổ của ta. Máy tính của bạn làm một triệu phép nhân nhanh hơn một cái chớp mắt. Nhưng có những bản ghi một triệu số đo, và khi ấy là một triệu triệu.

Có một đường ngắn hơn, và ta thấy được nó trên giấy. Hãy tách các số đo ra thành những số ở chỗ chẵn (0, 2, 4, 6) và những số ở chỗ lẻ (1, 3, 5, 7), như trong @fig:fou-by-halves. Làm một phép biến đổi bốn con số cho mỗi nửa. Rồi ghép lại: con số cho $j$ là con số chẵn, cộng với con số lẻ đã quay $j$ bước trên vòng tám bước.

::: figure fig:fou-by-halves {fig=f5-07-fast-by-halves width=1}
Tám con số thành hai lần bốn, rồi bốn lần hai. Mỗi tầng ghép cần tám tích.
:::

::: example ex:fou-fast-way (Hai nửa làm nên tất cả)
Các số đo chẵn là 1,5; 0; −1,5; 0. Biến đổi của chúng là 0; 3; 0; 3. Các số đo lẻ là 0,354; −0,354; −0,354; 0,354, và với $j = 1$, biến đổi của chúng là $0{,}707 + 0{,}707\,\mathrm{i}$. Quay một bước theo chiều kim đồng hồ thì mũi tên này nằm lên trục, và thành 1. Vậy $Y_1 = 3 + 1 = 4$. Với $j = 3$, mũi tên lẻ quay đến $-1$, và $Y_3 = 3 - 1 = 2$. Cả hai khớp với @ex:fou-eight.

Lợi ở đâu? Bốn con số lại tách được thành hai lần hai, rồi thành từng con số một. Với $N = 8$ có ba tầng, vì $2 \times 2 \times 2 = 8$, và mỗi tầng cần 8 tích. Thế là 24 thay cho 64. Với $N = 1024$ có mười tầng, tức là $10 \times 1024 = 10\,240$ thay cho 1 048 576. Ít đi một trăm lần.
:::

::: figure fig:fou-work {fig=f5-07-work-against-size width=0.85}
Số tích phải làm theo cách thường và theo cách nhanh. Cả hai thang đều đi theo luỹ thừa của mười. Với một triệu số đo, cách nhanh cần 20 triệu tích, còn cách thường cần một triệu triệu.
:::

Cách này có tên là [biến đổi Fourier nhanh]{.idx}. James Cooley và John Tukey công bố nó năm 1965, và một phần lí do là người ta muốn tìm ra dấu vết các vụ thử bom hạt nhân trong bản ghi của những cảm biến đặt ở xa. Carl Friedrich Gauss đã có ý này từ năm 1805, khi tính đường đi của hai hành tinh nhỏ, và không bao giờ đem in [@wikipediafastfourier2026]. Cách nhanh cho cùng những con số như cách chậm. Nó không phải là phép tính gần đúng. Trong chương này ta giữ cách chậm, vì bạn đọc được nó, và một nghìn số đo thì không nhiều.

::: figure fig:fou-check-eight {fig=f5-07-check-eight width=1}
Dùng cho phần tự kiểm tra: tám số đo của một bản ghi khác. Các chấm là số đo, còn các nét mảnh chỉ để dẫn mắt.
:::

::: check chk:eight-numbers
1. Các số đo trong @fig:fou-check-eight là 2; 0; −2; 0; 2; 0; −2; 0. Số vòng nào cho một tổng khác 0, và tổng ấy lớn bao nhiêu? Sóng cao bao nhiêu?
2. Cả tám số đo đều là 3. Tổng nào trong tám tổng khác 0, và câu hỏi "0 vòng?" hỏi điều gì?
3. Một người bạn được $|Y_3| = 20$ từ 16 số đo. Sóng này có độ cao nào?
4. Vì sao `Forward` quay theo chiều kim đồng hồ còn `Back` quay ngược chiều?
:::

Tám số đo của một điện áp chỉ là trò chơi. Trong một máy đo phổ, sóng ở đâu ra, mà lại đủ chậm để đọc được từng số một?
