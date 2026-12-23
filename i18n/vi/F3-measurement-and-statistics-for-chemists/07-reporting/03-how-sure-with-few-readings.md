---
title: Ít số đọc thì chắc đến đâu?
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/03-how-sure-with-few-readings.md
source_hash: af433072
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở đầu chương, một trăm nhà hoá học mỗi người lấy hai số đọc, và mỗi người viết ra "trung bình ± hai độ không đảm bảo đo chuẩn". Bạn được hỏi bao nhiêu khoảng như thế chứa giá trị thật. Ai nghĩ đến hình chuông thì trả lời 95.

Chúng tôi cho máy tính đóng vai một trăm nhà hoá học. @fig:rep-hundred-intervals xếp các khoảng của họ cạnh nhau, tất cả cho cùng một giá trị thật. Hãy đếm những thanh tô màu: 30 trên 100 thanh trượt. Các ván khác cho 25 hay 36, và qua hàng nghìn ván thì trung bình là 30. Vậy 70 khoảng chứa giá trị thật. Còn xa mới đến 95.

::: figure fig:rep-hundred-intervals {fig=f3-07-hundred-intervals interactive=hundred-intervals width=1}
Một trăm nhà hoá học, mỗi người hai số đọc. Mỗi thanh là khoảng từ hai độ không đảm bảo đo chuẩn dưới trung bình đến hai độ trên trung bình. Đường kẻ là giá trị thật. Các thanh trượt được tô màu. Các thanh dài nhất chạy ra ngoài hình. Số đọc là số mô phỏng, từ một hình chuông, và chúng tôi chọn một ván có số lần trượt bằng trung bình.
:::

Hãy nhìn các thanh trượt. Phần lớn đều ngắn. Rắc rối từ đó mà ra. Với hai số đọc, $s$ là chuyện may rủi. Đôi khi hai số tình cờ nằm sát nhau, cùng một phía của giá trị thật. Khi đó nhà hoá học được một $s$ nhỏ, và kèm theo là một khoảng hẹp đặt sai chỗ. Trung bình không tệ hơn mọi khi, nhưng người ta tin nó quá mức.

## Hai số đọc, chưa cần hình chuông {#sec:rep-two-readings}

Bao nhiêu lần thì hai số đọc kẹp giá trị thật ở giữa? Để biết điều này bạn không cần hình chuông, không cần bảng số hay máy tính.

::: derivation der:rep-two-readings (Khả năng để giá trị thật nằm giữa các số đọc) {lean="none: đếm bốn trường hợp có khả năng như nhau; các luỹ thừa của hai theo sau là toán sơ cấp"}
Lấy những số đọc không phụ thuộc nhau. Mỗi số nằm trên điểm giữa thật với khả năng 1/2 và nằm dưới với khả năng 1/2.

1. Hai số đọc có thể rơi theo bốn cách: cả hai ở trên, cả hai ở dưới, số thứ nhất ở trên và số thứ hai ở dưới, hoặc ngược lại. Bốn cách có khả năng như nhau.
2. Trong hai trường hợp đầu, giá trị thật ở ngoài. Trong hai trường hợp kia, nó nằm giữa hai số đọc (@fig:rep-two-readings). Vậy khả năng để kẹp được nó là 1/2.
3. Bây giờ lấy $N$ số đọc. Khả năng để tất cả nằm trên là $1/2$ nhân với chính nó $N$ lần, tức $2^{-N}$. Để tất cả nằm dưới thì cũng vậy.
4. Trong mọi trường hợp khác, giá trị thật nằm giữa số đọc nhỏ nhất và số đọc lớn nhất. Khả năng ấy là
$$ 1 - 2 \times 2^{-N} = 1 - 2^{1-N}. $$ {#eq:rep-bracket}
:::

::: figure fig:rep-two-readings {fig=f3-07-two-readings width=0.85}
Hai số đọc và giá trị thật, là đường kẻ ở giữa. Bốn trường hợp có khả năng như nhau. Trong hai trường hợp, hai số đọc kẹp giá trị thật ở giữa.
:::

Vậy với hai số đọc, bạn kẹp được nó trong một nửa số trường hợp, còn với năm số đọc là 94 trên 100. @fig:rep-chance-to-bracket có các con số cho đến tám. Nếu không biết gì khác về phương pháp của mình, bạn vẫn luôn cho được khoảng này. Một báo cáo có thể viết: "Cả năm số đọc nằm giữa 4,1 và 4,4. Điểm giữa thật cũng nằm ở đó, trừ khi chúng tôi gặp vận rủi một phần mười sáu." Nó chỉ đòi hỏi hai điều. Các số đọc không được phụ thuộc nhau, và khả năng cao quá phải bằng khả năng thấp quá.

::: figure fig:rep-chance-to-bracket {fig=f3-07-chance-to-bracket width=0.8}
Trong 100 trường hợp, bao nhiêu trường hợp điểm giữa thật nằm giữa số nhỏ nhất và số lớn nhất của $N$ số đọc.
:::

Với hai số đọc, giờ ta kiểm tra được máy tính. Nếu chúng cách nhau $d$ thì mỗi số cách trung bình của chúng $d/2$. Khi đó $s = d/\sqrt{2}$, và $u = s/\sqrt{2}$ cũng bằng $d/2$. Vậy "trung bình ± $u$" kéo từ số đọc này đến số đọc kia và chứa giá trị thật trong 50 trên 100 trường hợp, trong khi hình chuông hứa 68. Khoảng của một trăm nhà hoá học rộng gấp đôi, và nó đưa họ từ 50 lên 70.

## Một hệ số rộng hơn {#sec:rep-wider-factor}

Một nhà hoá học đã giải bài toán này. William Gosset học hoá học và toán, và từ năm 1899 làm việc trong một nhà máy bia ở Dublin [@oconnorgosset]. Năm 1908 ông công bố lời giải trên một tạp chí, dưới cái tên "Student". Ông viết ở đó rằng có những thí nghiệm không lặp lại được nhiều lần, và ta phải phán đoán từ một mẫu nhỏ. Lúc đầu ông tìm lời giải bằng những tấm bìa. Ông ghi chiều cao và độ dài ngón tay của 3000 người đàn ông lên 3000 mảnh bìa cứng, xáo trộn, rút lần lượt từng mảnh, và lấy cứ bốn mảnh liền nhau làm một mẫu. Ông được 750 mẫu bốn mảnh [@student1908, Section VI].

Với mỗi mẫu, ông chia sai số của trung bình cho độ phân tán mà chính mẫu ấy cho thấy. Các thương không theo hình chuông (@fig:rep-fat-tails). Những mẫu nhỏ tình cờ có $s$ nhỏ cho thương rất lớn, nên đường cong có hai đuôi dày hơn. Sau đó ông tìm ra công thức của nó, và các mảnh bìa khớp với công thức.

::: figure fig:rep-fat-tails {fig=f3-07-fat-tails width=0.85}
Sai số của một trung bình, tính theo đơn vị $u$ của chính nó. Đường mảnh là hình chuông, cho $u$ đã biết. Đường đậm là đường cong Student cho bốn số đọc. Ngoài ± 2, hình chuông có 5 phần trăm diện tích của nó, còn đường cong Student có 14 phần trăm.
:::

Phần bạn cần từ công trình của ông nằm gọn trong một bảng. Nó cho hệ số đưa lời hứa trở về 95 trên 100, và @fig:rep-factor-of-student cho thấy hệ số này giảm nhanh đến đâu. Nó tuỳ theo số khoảng cách tự do, $N - 1$, mà bạn đã biết từ @sec:sca-one-less. Người làm thống kê gọi số này là [bậc tự do]{.idx}.

::: law law:rep-few-readings (Khoảng cho trung bình của ít số đọc) {evidence=xp:rep-rod-in-pairs lean="none: một bảng số cho các số đọc theo hình chuông; công thức của đường cong không được dùng"}
Lấy $N$ số đọc không phụ thuộc nhau và theo hình chuông. Khoảng
$$ \bar{x} \pm t_{95}\,\frac{s}{\sqrt{N}} $$ {#eq:rep-few-readings}
chứa trung bình thật trong 95 trên 100 trường hợp. Khoảng như vậy là một **khoảng tin cậy**. Hệ số $t_{95}$ tuỳ thuộc vào số lượng số đọc [@jcgm2008, Table G.2]:

| $N$ | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 101 | vô hạn |
|---|---|---|---|---|---|---|---|---|---|---|
| $N - 1$ | 1 | 2 | 3 | 4 | 5 | 7 | 9 | 19 | 100 | |
| $t_{95}$ | 12,71 | 4,30 | 3,18 | 2,78 | 2,57 | 2,36 | 2,26 | 2,09 | 1,98 | 1,96 |
:::

::: figure fig:rep-factor-of-student {fig=f3-07-factor-of-student width=0.85}
Hệ số cho 95 trên 100 theo số lượng số đọc. Nó giảm xuống 1,96, là giá trị ứng với $u$ đã biết. Từ mười số đọc trở lên, số 2 đủ tốt cho phần lớn mục đích.
:::

Bạn tìm được cùng những con số ấy trong bảng tính, ở một hàm có tên như `T.INV.2T`. Hãy cho nó 0,05 và $N - 1$.

::: example ex:rep-rayleigh (Nhà hoá học thứ ba)
Bốn lần cân của Rayleigh có trung bình 2,30008 g và $s = 0{,}00182$ g. Hãy cho một khoảng chứa trung bình của vô số lần cân trong 95 trên 100 trường hợp như vậy.

1. Độ không đảm bảo đo chuẩn của trung bình là $u = 0{,}00182/\sqrt{4} = 0{,}00091$ g.
2. Bốn số đọc để lại ba khoảng cách tự do. Bảng cho $t_{95} = 3{,}18$.
3. Nửa bề rộng là $3{,}18 \times 0{,}00091 = 0{,}0029$ g.

Khoảng cần tìm là 2,3001 ± 0,0029 g, tức từ 2,2972 đến 2,3030 g. Với hệ số 2, nó sẽ là ± 0,0018 g, và lời hứa sẽ là 86 trên 100 chứ không phải 95.
:::

Nhân tiện, ± 0,0018 g cũng là con số nhà hoá học thứ nhất đã viết. Với bốn số đọc, $2\,s/\sqrt{4}$ đúng bằng $s$. Hai thứ ấy không liên quan gì với nhau, và chỉ những chữ đứng cạnh dấu ± mới phân biệt được chúng.

Cách này có đúng với số đọc thực, không phải do máy tính tạo ra không?

::: experiment xp:rep-rod-in-pairs (Thanh hợp kim, từng cặp một)
Thanh hợp kim magnesium của Youden được phân tích hai lần ở mỗi điểm trong 50 điểm [@youden1984, Table 6]. Trung bình của cả 100 kết quả là 0,06776 phần trăm, và ta coi đó là giá trị thật. Hãy coi mỗi cặp là một nhà hoá học có hai số đọc. Khoảng "trung bình ± $2u$" chứa giá trị ấy ở 40 trên 50 cặp. Với $t_{95} = 12{,}71$ thì được 46 cặp, trong khi dự báo là 47 hoặc 48.
:::

Bốn cặp vẫn trượt dù hệ số đã rộng. Đó là bốn cặp ở @sec:how-well-do-you-know-s có hai kết quả giống nhau đến chữ số cuối. Chúng có $s$ bằng không, nên không hệ số nào nới được khoảng của chúng. Các số đọc đi theo từng bước 0,001 phần trăm, mà định luật thì không biết gì về bước. Đây là lời cảnh báo cho mỗi ngày trong phòng thí nghiệm: khi số hiện cho hai lần cùng một số, độ không đảm bảo là của số hiện chứ không bằng không.

## Dừng sớm thì mất gì {#sec:rep-stop-early}

Hệ số 12,71 trông như một hình phạt. Còn chính các khoảng thì rộng bao nhiêu? @fig:rep-width-of-the-range so sánh chúng theo đơn vị $s$. Với hai số đọc, nửa bề rộng là $12{,}71/\sqrt{2} = 9{,}0\,s$. Số đọc thứ ba đưa nó về $2{,}5\,s$, số thứ tư về $1{,}6\,s$, và số thứ năm về $1{,}2\,s$. Với mười số đọc thì còn $0{,}7\,s$.

::: figure fig:rep-width-of-the-range {fig=f3-07-width-of-the-range width=0.85}
Nửa khoảng 95 phần trăm của một trung bình, tính theo đơn vị độ lệch chuẩn. Số đọc thứ ba đáng giá hơn tất cả những số đến sau.
:::

Đi từ hai lên ba số đọc làm khoảng hẹp lại gần bốn lần. Không số đọc nào khác trong đời bạn làm được nhiều đến thế. Đó là lí do tốt cho thói quen cũ, việc gì cũng làm ba lần. Đó cũng là lí do để đừng tin rằng ba lần là dư dả: thêm hai lần nữa thì khoảng lại hẹp đi một nửa.

Còn một lối ra thứ hai. Nếu bạn biết độ phân tán của phương pháp từ nhiều số đọc cũ, như ở @sec:sca-borrow, hãy dùng $s$ ấy với số khoảng cách tự do của chính nó. Khi đó hai số đọc mới là đủ để có hệ số gần 2.

## Con số 95 phần trăm hứa điều gì {#sec:rep-what-95-promises}

Số 95 thuộc về công thức làm khoảng. Nếu bạn dùng cách làm ấy suốt đời, chừng 95 trên 100 khoảng của bạn sẽ chứa giá trị thật, miễn là các số đọc thoả các điều kiện. Bạn sẽ không biết đó là những khoảng nào.

Người ta thường đọc thêm hai điều khác vào con số này. Điều thứ nhất: lần cân tới sẽ nằm trong khoảng với khả năng 95 phần trăm. Không phải thế. Khoảng của Rayleigh rộng ± 0,0029 g là cho *trung bình*. Các lần cân riêng lẻ phân tán 0,0018 g quanh một điểm giữa mà chính nó cũng không được biết rõ, và bình phương của hai độ không đảm bảo ấy cộng lại. Khoảng cho lần cân tới phải là $\pm\, 3{,}18\,\sqrt{0{,}00182^2 + 0{,}00091^2} = 0{,}0065$ g. Một bài nghiên cứu về những cách hiểu sai như thế nêu một trường hợp khác: trung bình của loạt đo thứ hai có cùng số lần đo rơi vào khoảng thứ nhất trong 83 trên 100 trường hợp, nếu $u$ đã biết [@greenland2016, misinterpretation 22].

Điều thứ hai: khoảng bảo vệ bạn trước một phương pháp sai. Tất cả những gì nó biết là độ phân tán của các số đọc. Nếu lần nạp nào của Rayleigh cũng có cùng một tạp chất, bốn khối lượng vẫn hợp nhau như bây giờ, và khoảng sẽ nằm gọn gàng quanh một giá trị sai. Chương 4 nói về trường hợp ấy. Chương 8 cho thấy Rayleigh đã thật sự lo về nó. @fig:rep-three-views-interval ghép các phần của kết quả lại với nhau.

::: figure fig:rep-three-views-interval {fig=f3-07-three-views-interval width=1}
Một kết quả theo ba cách nhìn. Điều bạn thấy: một quả cầu được nạp khí bốn lần, và ở bên kia cán cân là một quả cầu giả, như ở Chương 4. Điều đám đông làm: trung bình của nhiều bộ bốn lần như thế, với bộ này được đánh dấu. Điều các kí hiệu nói: trung bình, hệ số và khoảng.
:::

::: check chk:few-readings
1. Ba lần chuẩn độ cần 20,85; 20,90 và 20,80 mL. Cho biết trung bình và khoảng cho 95 trên 100 trường hợp.
2. Trong 100 trường hợp, bao nhiêu trường hợp sáu số đọc kẹp điểm giữa thật giữa số nhỏ nhất và số lớn nhất?
3. Một báo cáo có $\bar{x} = 7{,}42$, $s = 0{,}12$ và $N = 5$, tất cả tính bằng mmol/L. $u$ và khoảng 95 phần trăm là bao nhiêu?
4. Hai số đọc của một máy đo pH đều là 7,00. Cách làm trên cho khoảng 7,00 ± 0. Bạn nói gì về nó?
:::

Giờ ta có số chữ số, nghĩa của dấu ± và một khoảng giữ lời. Nhưng tất cả những thứ này đến ở cuối phép tính, mà hư hại có thể đã xảy ra từ trước đó lâu rồi.
