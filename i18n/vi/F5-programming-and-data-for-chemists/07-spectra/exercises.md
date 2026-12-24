---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/07-spectra/exercises.md
source_hash: 631f4ca4
translator: agent:vi-2026-12
reviewed_by: ""
---

Không bài nào cần mở máy tính, một chiếc máy tính bỏ túi là đủ cho tất cả. Mọi số đo, pic và bản ghi ở đây đều bịa ra hoặc tính ra cho bài tập. Ánh sáng đỏ có bước sóng 632,8 nm, như ở @sec:fou-ruler.

## Những bước đầu tiên

::: exercise exr:fou-four-numbers {level=1 kind=computation}
Bốn số đo là $3$; $1$; $-1$; $1$.

(a) Hãy đặt bốn câu hỏi: 0, 1, 2 và 3 vòng. Các sóng là $1; 1; 1; 1$, rồi $1; 0; -1; 0$, rồi $1; -1; 1; -1$, và với 3 vòng lại là $1; 0; -1; 0$. Vì sao ở đây ta bỏ cái bóng thứ hai được?

(b) Trong các số đo có những sóng nào, và chúng cao bao nhiêu? Với 0 vòng và với $N/2$ vòng, độ cao là tổng chia cho $N$, chứ không phải chia cho $N/2$.

(c) Kiểm tra câu trả lời của bạn: cộng các sóng lại rồi so với các số đo.
:::

::: exercise exr:fou-which-looks-slow {level=1 kind=computation}
Một thiết bị đọc 50 lần trong một giây.

(a) Nửa nhịp đọc là bao nhiêu?

(b) Các sóng 20, 30, 45, 55 và 70 vòng trông như có bao nhiêu vòng trong một giây?

(c) Trong đó, sóng nào trông như chạy lùi?

(d) Trong phổ có một vạch ở 20 vòng. Hãy nêu ba sóng chậm nhất có thể đã làm ra nó.
:::

::: exercise exr:fou-length-for-width {level=1 kind=computation}
Mỗi giây hiệu đường đi tăng thêm 0,5 cm, và mỗi bản ghi đi từ $-L$ đến $L$.

(a) Bạn bằng lòng với những vạch rộng 4 cm⁻¹, với kết thúc gắt. $L$ dài bao nhiêu, và gương đi bao xa về mỗi phía?

(b) Bây giờ bạn muốn cũng độ rộng ấy với cửa sổ Hann. $L$ dài bao nhiêu, và ở một phía có bao nhiêu số đo, nếu mỗi sóng của ánh sáng đỏ cho một số đo?

(c) Với một chất khí, bạn muốn độ rộng 0,1 cm⁻¹ với cửa sổ Hann. Hãy tính $L$, quãng đi của gương và số lượng số đo ở một phía.

(d) Một lượt quét kéo dài bao lâu ở câu (b) và ở câu (c)?
:::

::: exercise exr:fou-which-window {level=1 kind=context views=true}
Hãy dùng bảng ở @ex:fou-windows và @fig:fou-three-windows.

(a) Bạn tìm một vết khí. Vạch của nó chắc chỉ cao 1 phần trăm so với một vạch mạnh, và đứng cách vạch ấy $5/L$. Cửa sổ nào cho thấy được nó?

(b) Hai vạch cao bằng nhau đứng cách nhau $0{,}8/L$. Cửa sổ nào tách được chúng?

(c) Bạn đổi từ hộp sang cửa sổ Hann. Với từng cách nhìn trong @fig:fou-three-views, hãy nói có gì thay đổi: thiết bị trên bàn, các phân tử trong chùm sáng, bản ghi của đầu dò. Sự thay đổi xảy ra ở đâu?
:::

## Thêm một ý nữa

::: exercise exr:fou-why-a-mirror {level=2 kind=derivation}
Trong @fig:fou-mirror-half, nửa bên phải lặp lại nửa bên trái. Hãy tìm lí do.

(a) Đặt $N - j$ vào chỗ của $j$ trong @eq:fou-dft. Phần nào của góc chỉ gồm những vòng đầy?

(b) Vậy $Y_{N-j}$ làm bằng đúng những mũi tên của $Y_j$, chỉ quay theo chiều ngược lại. Hãy chỉ ra rằng hai cái dài bằng nhau, nếu mọi số đo đều là số thường.

(c) 1024 số đo thường cho được nhiều nhất bao nhiêu độ dài khác nhau? Còn 1023 số đo?

(d) Trong tiếng ngân của ethanol ở F1, mỗi số đo là một mũi tên chứ không phải số thường (@sec:wav-in-and-out). Khi ấy còn gương nữa không?
:::

::: exercise exr:fou-scans-ten-times {level=2 kind=estimation}
Một lượt quét mất 1,5 s. Nhiễu trong phổ của nó bằng 2 phần trăm độ cao của trục, còn vạch bạn tìm cao 0,5 phần trăm.

(a) Cần bao nhiêu lượt quét để nhiễu nhỏ đi mười lần, và mất bao lâu?

(b) Bạn chỉ tin một vạch khi nó cao gấp năm lần nhiễu. Bạn cần bao nhiêu lượt quét?

(c) Bạn đã có kết quả của câu (a) và muốn xuống thêm mười lần nữa. Bây giờ bạn đo bao lâu? Trong thời gian ấy còn chuyện gì khác xảy ra?
:::

::: exercise exr:fou-mean-by-hand {level=2 kind=computation}
Một đầu dò cho các số đo $2; 3; 2; 4; 12; 4; 3; 2; 3$.

(a) Hãy làm trơn chúng bằng trung bình của năm điểm. Ra bao nhiêu con số?

(b) Chỉ làm trơn số đo ở giữa, một lần bằng trung bình của ba điểm và một lần bằng parabol qua năm điểm.

(c) Số đo ở đỉnh là do một tia lửa điện, giá trị thật là 4. Ba cách làm biến số đo hỏng ấy thành gì? Cách nào báo cho bạn rằng có chỗ sai?
:::

::: exercise exr:fou-area-stays {level=2 kind=derivation}
Một hàng số đo có một pic ở giữa, và ở gần hai đầu chỉ có số 0.

(a) Trong trung bình của năm điểm, mỗi số đo được chia cho 5 rồi đem cho năm chỗ. Hãy chỉ ra rằng tổng của mọi con số không đổi.

(b) Hãy chỉ ra điều ấy cho parabol với các trọng số $-3; 12; 17; 12; -3$ chia cho 35. Bạn cần tính chất nào của các trọng số?

(c) Nhiễu sau khi làm trơn bằng nhiễu cũ nhân với căn bậc hai của tổng các bình phương của các trọng số. Hãy tính con số này cho cả hai cách.

(d) Có người đề nghị các trọng số $1; 2; 3; 2; 1$ chia cho 10. Diện tích sẽ ra sao?
:::

::: exercise exr:fou-hum-of-mains {level=2 kind=context}
@fig:fou-problem-hum là bản ghi của một cột sắc kí trong phòng thí nghiệm, đọc 1000 lần trong một giây, suốt 2 s. Có một pic, và trên pic có một gợn rung nhỏ, đều đặn.

(a) Hãy đếm các dao động trong cửa sổ nhỏ. Gợn rung có bao nhiêu vòng trong một giây? Trong phòng thí nghiệm, nó có thể từ đâu đến?

(b) Bạn biến đổi cả 2000 số đo. Theo bạn, gợn rung sẽ hiện ra ở những $j$ nào?

(c) Để đỡ tốn chỗ, một đồng nghiệp chỉ đọc 45 lần trong một giây. Bây giờ gợn rung nằm ở đâu, và vì sao nằm ở đó thì tệ hơn?

(d) Với 1000 số đo trong một giây, hãy lấy trung bình của 20 điểm liền nhau. Gợn rung ra sao? Ở vài nước, điện lưới quay 60 vòng trong một giây. Ở đó phải lấy bao nhiêu điểm?
:::

::: figure fig:fou-problem-hum {fig=f5-07-problem-hum-of-the-mains width=1}
Cho @exr:fou-hum-of-mains. Cả bản ghi, và một đoạn 0,1 s của nó. Tính ra, không phải đo được.
:::

::: exercise exr:fou-one-bad-reading {level=2 kind=data views=true}
Có người đóng sầm cửa, và một trong tám số đo bị hỏng. Mọi số khác đều bằng 0: $0; 0; 0; 8; 0; 0; 0; 0$.

(a) Hãy tính độ dài của cả tám số $Y_j$. Bạn không cần bảng sóng nào.

(b) Bây giờ cũng chỗ hỏng ấy nằm trong các số đo của @ex:fou-eight, ở số đo thứ tư. Trong tám câu hỏi, bao nhiêu câu nhận câu trả lời sai?

(c) Trong một phổ thật, một số đo hỏng như thế làm ra một gợn sóng nhỏ và đều trên khắp trục. Một người phân tích tưởng đó là nhiều vạch nhỏ của một chất khí. Hãy xem ba cách nhìn trong @fig:fou-three-views: chỗ sai nằm ở cách nhìn nào, và bạn thấy nó ở cách nhìn nào?

(d) Sửa ở đâu thì tốt nhất: ở bản ghi hay ở phổ? Bạn tìm ra chỗ hỏng bằng cách nào?
:::

::: exercise exr:fou-read-program {level=2 kind=computation}
Hãy đọc chương trình này.

```go file=examples/F5/cmd/07-fold/main.go region=main
func main() {
    rate := 100.0
    for _, turns := range []float64{60, 90, 130, 250} {
        for turns > rate/2 {
            turns = turns - rate
        }
        fmt.Println(turns)
    }
}
```

(a) Nó in ra gì? Hãy đi từng dòng bằng tay.

(b) Một dấu trừ trong kết quả in ra có nghĩa gì với mắt?

(c) Nếu bạn cho $-70$ vào danh sách, chương trình xử lí sai sóng chậm nào? Hãy thêm phần còn thiếu.

(d) Con số cuối cùng nó in ra chính là nửa nhịp đọc. Hãy lấy một sóng 50 vòng bắt đầu từ 0, và đọc nó 100 lần trong một giây. Các số đo trông thế nào? Điều này nói gì về @law:fou-half-the-rate?
:::

::: exercise exr:fou-ethanol-hum {level=2 kind=data}
Ở F1, bạn đã gặp tiếng ngân của ethanol, 16 384 số đo, cứ 208,0 µs một số (@ex:wav-record). Mỗi số đo là một mũi tên. @fig:fou-problem-ethanol vẽ một phần phép biến đổi của nó, một lần từ mọi số đo và một lần từ 400 số đo đầu tiên.

(a) Bản ghi dài bao lâu? Giữa hai số $j$ và $j + 1$ liền nhau là bao nhiêu vòng trong một giây?

(b) Đọc trên hình xem bốn vạch cách nhau bao xa. Đó là bao nhiêu bước của $j$?

(c) Cần khoảng bao nhiêu số đo để bốn vạch tách ra được? Hãy so với 400.

(d) Với cả bản ghi, cách thường cần bao nhiêu tích, và cách nhanh cần bao nhiêu? Lưu ý rằng $2^{14} = 16\,384$.
:::

::: figure fig:fou-problem-ethanol {fig=f5-07-problem-ethanol-hum width=1}
Cho @exr:fou-ethanol-hum. Nhóm bốn vạch trong phép biến đổi của tiếng ngân do máy tính tính ra. Các chấm đặc thuộc về cả 16 384 số đo, các vòng rỗng thuộc về 400 số đo đầu tiên.
:::

## Xa hơn một bước

::: exercise exr:fou-hard-end {level=3 kind=derivation}
Chuyện gì xảy ra với một sóng đi được 4,5 vòng trong bản ghi, tức là rơi vào giữa hai câu hỏi? Hãy lấy các số đo là mũi tên, $y_n = \mathrm{e}^{\mathrm{i}2\pi pn/N}$, trong đó $p$ là số vòng và không nhất thiết là số nguyên.

(a) Hãy chỉ ra rằng $Y_j$ là một tổng mà mỗi mũi tên chính là mũi tên trước nó quay thêm cùng một góc $\alpha = 2\pi(p - j)/N$.

(b) Một tổng như thế có độ dài $|\sin(N\alpha/2)/\sin(\alpha/2)|$. Hãy chứng minh, hoặc thử với $N = 2$.

(c) Bạn được gì nếu $p$ là số nguyên? Còn với $N = 16$ và $p = 4{,}5$, tại $j = 4$, $5$, $6$ và $12$?

(d) Với $N$ lớn, con số cao nhất bị thấp đi bao nhiêu phần trăm? Còn nếu trước đó bạn thêm số 0, nhiều bằng các số đo?
:::

::: exercise exr:fou-four-hours {level=3 kind=estimation}
Một mẫu cho một vạch yếu, và một lượt quét 10 s thì quá nhiều nhiễu. Có ba lời mời. *A:* thiết bị trong phòng bạn, dùng bốn tiếng. *B:* một thiết bị có đầu dò chỉ ồn bằng một nửa, dùng một tiếng. *C:* thiết bị của bạn, dùng bốn tiếng, nhưng bản ghi chỉ dài một nửa, nên một lượt quét mất 5 s.

(a) Hãy tính nhiễu cho A và cho B, theo phần của nhiễu của một lượt quét trong phòng bạn.

(b) Hãy tính cho C. Khi nào C tốt hơn A, và nó mất gì?

(c) Mỗi tiếng, đèn yếu đi 1 phần trăm. Với lời mời nào điều này đáng ngại nhất, và bạn làm gì được?

(d) Bạn chọn cái nào, và dưới phổ phải ghi những gì?
:::

::: exercise exr:fou-one-wavenumber-apart {level=3 kind=computation}
Hai vạch cao bằng nhau đứng ở 1600 và 1601 cm⁻¹.

(a) Đến hiệu đường đi nào thì hai sóng lại cùng nhịp lần đầu tiên? Vì sao một bản ghi dừng ở nửa quãng ấy thì quá ngắn?

(b) Với hộp, hai vạch bằng nhau cách nhau $d$ cho thấy một chỗ trũng rõ ràng nếu $d \cdot L$ ít nhất là 0,74, còn với cửa sổ Hann thì ít nhất là 1,16. (Rõ ràng nghĩa là: chỗ ở giữa cao bằng 80 phần trăm hai đỉnh.) Hãy tính $L$ và số lượng số đo ở một phía cho cả hai, với một số đo cho mỗi sóng của ánh sáng đỏ.

(c) Để đỡ việc, có người cứ năm sóng của ánh sáng đỏ mới đọc một lần. Hai vạch hiện ra ở đâu?

(d) Có người có một bản ghi với $L = \qty{0.4}{cm}$, thêm số 0 cho đến 4 cm và thấy một ngọn đồi trơn với rất nhiều điểm. Người ấy viết: "Có một vạch ở 1600,5." Bạn viết lại gì?
:::

::: exercise exr:fou-published-peak {level=3 kind=data}
Một bài báo (bịa ra) viết: "Mỗi giây một số đo. Đường cong đã được làm trơn bằng trung bình của 11 điểm." Trong hình có hai pic. Pic thứ nhất cao 38,0 và rộng 12,7 s ở nửa độ cao. Pic thứ hai cao 46,4 và rộng 20,4 s. Bảng này cho biết trung bình của 11 điểm làm gì với một cái chuông cao 1:

| Độ rộng lúc trước, điểm | Độ cao lúc sau | Độ rộng lúc sau, điểm |
| --: | --: | --: |
| 7,1 | 0,639 | 11,5 |
| 9,4 | 0,758 | 12,7 |
| 11,8 | 0,831 | 14,3 |
| 14,1 | 0,877 | 16,2 |
| 18,8 | 0,927 | 20,4 |

(a) Hãy tìm độ rộng và độ cao của mỗi pic lúc trước.

(b) Trong hình, pic thứ hai cao gấp 1,22 lần pic thứ nhất. Lúc trước thì gấp bao nhiêu lần?

(c) Hãy so các diện tích trong hình với lúc trước. Diện tích của một cái chuông bằng $1{,}064$ nhân độ cao nhân độ rộng.

(d) Giả sử bài báo thiếu câu nói về việc làm trơn. Khi ấy người đọc sẽ rút ra điều gì từ hình? Hãy viết câu mà một bài báo tốt cần có.
:::

::: exercise exr:fou-fast-four {level=3 kind=derivation}
Hãy làm lại các số đo của @exr:fou-four-numbers theo cách nhanh.

(a) Chia $3; 1; -1; 1$ thành các vị trí chẵn và các vị trí lẻ, rồi biến đổi từng cặp. Với hai số $a$ và $b$, phép biến đổi cho $a + b$ và $a - b$.

(b) Ghép chúng lại. Ứng với $j$, con số của phần lẻ được quay $j$ phần tư vòng theo chiều kim đồng hồ, tức là nhân với $1$; $-\mathrm{i}$; $-1$ và $\mathrm{i}$. Với $j = 2$ và $3$, bạn dùng lại các cặp từ đầu. Vì sao làm thế được?

(c) Hãy đếm số tích của cách thường và của cách nhanh, mỗi mũi tên được quay hay được giữ nguyên đều tính là một tích.

(d) Với những số lượng số đo nào thì chia mãi được xuống đến từng số một? Với 1000 số đo, chương trình làm gì được?
:::
