---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/10-random-molecules/solutions.md
source_hash: 8bc28958
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chance-from-a-rule
1. 0, 1, 6. Trước hết $5 \times 3 + 1 = 16$, chia cho 8 thì số dư là 0. Rồi $0 + 1 = 1$, rồi $5 + 1 = 6$.
2. Nhiều nhất là $m$. Hễ có một số đến lần thứ hai thì cả dãy lặp lại.
3. Hai người đã không chạy cùng một chương trình, hoặc không dùng cùng một hạt giống. Nếu cả hai thứ ấy giống nhau thì mọi con số đều giống nhau. Phiên bản của thư viện cũng là một phần của chương trình.
4. Chỉ có chỗ bắt đầu là lấy từ bên ngoài, và nó là một con số. Sau đó số nào cũng suy ra từ quy tắc. Nếu bạn ấy không ghi hạt giống lại thì không ai lặp lại được lượt chạy, kể cả chính bạn ấy.
:::

::: answer chk:thirty-copies
1. Đúng 20 có xác suất 2,8 phần trăm. Với 20 trở lên, hãy cộng các cột từ 20 trở đi: $2{,}8 + 1{,}3 + 0{,}5 + 0{,}2 + 0{,}1 = 4{,}9$ phần trăm.
2. Hai mươi phút là hai chu kì bán huỷ, nên còn lại một phần tư, và bản ấy mất đi với xác suất 0,75. Công thức nhanh cho 1,39, mà không xác suất nào như thế được.
3. Các số đếm đều quá. Độ phân tán đáng lẽ phải là chừng 2,7. Hãy hỏi xúc xắc ở đâu, và có phải mỗi bản tự rút một số của mình không. Có thể chương trình chỉ làm tròn định luật trơn tru.
4. Không. Với 300 bản, phần còn lại có độ phân tán 2,9 phần trăm. Để có 1 phần trăm, bạn cần $(0{,}5/0{,}01)^2 = 2500$ bản.
:::

::: answer chk:the-next-one-goes
1. Ở số 5, vì $14{,}4/5 = 2{,}9$ phút.
2. Hai tế bào có tất cả 60 bản, và bản nào cũng có thể là bản đầu tiên. Khoảng đợi trung bình là $14{,}4/60 = 0{,}24$ phút.
3. Có. Xác suất để không bản nào trong 30 bản mất đi trong 3 phút là $\mathrm{e}^{-3 \times 30 \times 0{,}0693} = 0{,}002$. Trong 500 tế bào mới có một tế bào như thế.
4. Đường cong là trung bình của nhiều tế bào. Khi nó đứng ở 0,94, nhiều tế bào đã trống, còn những tế bào khác vẫn có hai hoặc ba bản. Bản cuối cùng của một tế bào có thể là một trong những bản sống lâu.
:::

::: answer chk:scatter-of-an-answer
1. 1600. Độ xê dịch phải còn một phần tư, nên bạn cần số lần thử gấp 16.
2. Không. Chúng chênh nhau 0,05, và độ xê dịch của chỗ chênh ấy là $\sqrt{0{,}03^2 + 0{,}04^2} = 0{,}05$. Hai chương trình trung thực vẫn hay khác nhau chừng ấy.
3. Thiếu độ xê dịch, số điểm và hạt giống. Với 1600 điểm, ta chỉ biết 3,17 ± 0,04, và năm chữ số 0 kia chẳng nói gì cả.
4. Độ xê dịch bằng một phần mười thì tốn số lần thử gấp một trăm. Đó là 1000 phút, tức là gần 17 tiếng.
:::

::: answer chk:up-and-down-two-levels
1. A và C. Cả hai đi xuống. B và D đi lên, nên cần xúc xắc.
2. Một bước đi lên được giữ với xác suất $\mathrm{e}^{-2} = 0{,}135$. Phần ở mức trên là $1/(1 + \mathrm{e}^{2}) = 0{,}119$.
3. Một nửa. Những bước đi được giữ thì thay phiên nhau: lên, xuống, lên, xuống.
4. Không. Sau nhiều bước đi, quy tắc cho các tỉ lệ đúng, nhưng một bước đi không phải là một khoảng thời gian. Phân tử leo lên nhanh đến đâu là tuỳ ở cái rào và ở các láng giềng của nó, mà trong quy tắc không có gì về những thứ ấy.
:::

## Những bước đầu tiên

::: answer exr:rnd-eight-numbers
(a) 1, 12, 3, 6, 5, 0, 7, 10. (b) 0,0625; 0,75; 0,1875; 0,375; 0,3125; 0; 0,4375; 0,625. (c) Đó vẫn là dãy ấy, tính từ số thứ hai trở đi.
:::

::: solution exr:rnd-eight-numbers
(a) $5 \times 2 + 7 = 17$ còn dư 1. $5 + 7 = 12$. $60 + 7 = 67$ còn dư 3. $15 + 7 = 22$ còn dư 6. $37$ còn dư 5. $32$ còn dư 0. $0 + 7 = 7$. $35 + 7 = 42$ còn dư 10.

(b) Hãy chia mỗi số cho 16.

(c) Quy tắc chỉ biết con số vừa có. Dãy của bạn đi qua 12, và từ đó cả hai đi cùng một lối: 3, 6, 5, 0 và cứ thế. Trên một bánh xe như thế này chỉ có một dãy. Hạt giống chọn chỗ bạn bước vào.
:::

::: answer exr:rnd-read-the-bars
(a) 14,4 phần trăm. (b) Chừng 41,5 phần trăm. (c) 10 phần trăm. Đó là khi còn lại nhiều hơn 18 bản.
:::

::: solution exr:rnd-read-the-bars
(b) $13{,}5 + 14{,}4 + 13{,}5$ là 41,4 nếu lấy các cột đã làm tròn, và là 41,5 nếu lấy nhiều chữ số hơn.

(c) Sau một chu kì bán huỷ, một bản còn lại hay mất đi với xác suất như nhau. Vậy "còn lại ít hơn 12" và "mất đi ít hơn 12" có cùng xác suất, mà mất đi ít hơn 12 nghĩa là còn lại nhiều hơn 18. Các cột từ 19 đến 24 có vẽ trong hình, và cộng lại được $5{,}1 + 2{,}8 + 1{,}3 + 0{,}5 + 0{,}2 + 0{,}1 = 10{,}0$ phần trăm.
:::

::: answer exr:rnd-twelve-left
(a) 1,2 phút. (b) 4,8 phút. (c) 1,1 phút.
:::

::: solution exr:rnd-twelve-left
(a) $14{,}4/12 = 1{,}20$ min.

(b) $14{,}4/3 = 4{,}81$ min. Số bản còn một phần tư, khoảng đợi dài gấp bốn.

(c) $-\ln(1 - 0{,}60) = 0{,}916$, và $0{,}916 \times \qty{1.20}{min} = \qty{1.10}{min}$. Khoảng đợi này ngắn hơn khoảng đợi trung bình một chút.
:::

::: answer exr:rnd-read-a-run
(a) 13, 8, 7, 1, 0, 1. (b) Các chấm: 30, 17, 9. (c) Với 12 thì y như cũ, với 13 là một câu chuyện khác. (d) Đường cong là trung bình của nhiều tế bào, và một tế bào có thể lệch khỏi nó vài bản.
:::

::: solution exr:rnd-read-a-run
(a) $30 - 17 = 13$, $17 - 9 = 8$, $9 - 2 = 7$, $2 - 1 = 1$, rồi 0 và 1. Cộng lại được 30.

(b) Bậc thang đi 30, 17, 9, còn đường cong đi 30, 15, 7,5. Cả các chấm, bậc thang và đường cong đều bắt đầu ở 30.

(c) Hạt giống 12 cho lại đúng kết quả này, từng dòng một. Hạt giống 13 là một trong năm bậc thang ở @fig:rnd-stairs, và nó có 13 bản sau 10 phút.

(d) Sau một chu kì bán huỷ, độ phân tán là 2,7 bản. Chênh 2 bản thì còn ít hơn thế. Đường cong chỉ gặp rắc rối nếu *trung bình của một nghìn tế bào* là 17.
:::

## Thêm một ý nữa

::: answer exr:rnd-five-minutes
(a) 0,293 và 0,347. (b) $0{,}707^2 = 0{,}500$. (c) 0,427.
:::

::: solution exr:rnd-five-minutes
(a) $k\,\Delta t = 0{,}0693 \times 5 = 0{,}347$. Xác suất đúng là $1 - \mathrm{e}^{-0{,}347} = 0{,}293$. Hoặc không cần đến $k$: năm phút là nửa chu kì bán huỷ, nên phần còn lại là $1/\sqrt2 = 0{,}707$.

(b) Sau hai bước, phần còn lại là $0{,}707 \times 0{,}707 = 0{,}500$. Viết bằng chữ thì $\mathrm{e}^{-k\Delta t} \times \mathrm{e}^{-k\Delta t} = \mathrm{e}^{-2k\Delta t}$. Vì thế, với xác suất đúng, bạn cắt thời gian ra sao cũng được.

(c) $(1 - 0{,}347)^2 = 0{,}427$. Chương trình sẽ làm mất quá nhiều.
:::

::: answer exr:rnd-three-digits
(a) 2,7 triệu. (b) 31 ngày, không ngủ. (c) Sáu.
:::

::: solution exr:rnd-three-digits
(a) $n = (1{,}64/0{,}001)^2 = 2{,}7 \times 10^6$.

(b) $2{,}7 \times 10^6\ \mathrm{s}$ chia cho 86 400 s của một ngày thì được 31 ngày.

(c) Một ngày có $50 \times 10^6 \times 86\,400 = 4{,}3 \times 10^{12}$ điểm. Độ xê dịch là $1{,}64/\sqrt{4{,}3 \times 10^{12}} = 8 \times 10^{-7}$. Vậy sáu chữ số thập phân là khá chắc. Một người có bút chì và một công thức tốt thì tìm ra chúng trong một tiếng. Tốc độ 50 triệu là chúng tôi đoán cho một máy tính, và với tốc độ gấp mười bạn cũng chỉ được thêm nửa chữ số thập phân.
:::

::: answer exr:rnd-one-third
(a) Một phần ba; trung bình còn 20 con, với độ phân tán 2,6. (b) 1,7 lần gieo. (c) Không, nhưng chuyện đó hiếm.
:::

::: solution exr:rnd-one-third
(a) Hai trong sáu mặt là 1/3. Vậy $30 \times 2/3 = 20$ con ở lại, và độ phân tán là $\sqrt{30 \times 1/3 \times 2/3} = 2{,}6$.

(b) Sau $s$ lần gieo, phần còn lại là $(2/3)^s$. Nó bằng một nửa khi $s = \ln 2/\ln 1{,}5 = 1{,}71$. Không có lần gieo nào mang số 1,71. Con số ấy nói rằng sau hai lần gieo thì còn lại ít hơn một nửa một chút.

(c) 25 nhiều hơn dự đoán 5 con, tức là 1,9 lần độ phân tán. Trong mọi lần gieo thứ nhất, chừng 3,5 phần trăm để lại từng ấy con hoặc nhiều hơn. Trong một lớp có 30 bàn, chuyện đó sẽ đến ở một bàn. Hãy gieo lại trước khi đổ lỗi cho xúc xắc.
:::

::: answer exr:rnd-boxes
(a) 11 ô trống, 11 ô có một phân tử, và 4 phân tử trong ô đầy nhất. (b) 10,8. (c) Đó là một tinh thể, không phải hình của sự ngẫu nhiên.
:::

:::: solution exr:rnd-boxes
(a) Tám ô còn lại có hai, ba hoặc bốn phân tử: $11 \times 1 + 6 \times 2 + 1 \times 3 + 1 \times 4 = 30$.

(b) $(29/30)^{30} = 0{,}3617$, và 30 lần số này là 10,85. Một số đếm không thể gần nó hơn 11 ô trống này được.

(c) Chất khí có chỗ thưa và chỗ đông. Cả 30 ô mỗi ô một phân tử thì cũng có thể, nhưng chuyện đó đến ít hơn một lần trong $10^{11}$ lần ném. @fig:rnd-answer-boxes cho thấy chuyện gì thật sự đến.

::: figure fig:rnd-answer-boxes {fig=f5-10-answer-boxes width=1}
Xác suất của mỗi số ô trống, với 30 phân tử trong 30 ô. Trong 86 trên 100 lần ném, có từ 9 đến 13 ô trống.
:::
::::

::: answer exr:rnd-fewer-than-ten
(a) Chừng hai. (b) 11,5 phần trăm. (c) Một thì bình thường. Mười thì không.
:::

::: solution exr:rnd-fewer-than-ten
(a) $100 \times 0{,}0214 = 2{,}1$.

(b) Mỗi tế bào không thuộc loại này với xác suất 0,9786. Với cả một trăm tế bào, xác suất là $0{,}9786^{100} = 0{,}115$.

(c) Trong một trăm tế bào khoẻ mạnh, bạn dự đoán có hai tế bào trông như thế này. Ai nhìn hết mọi tế bào rồi mới chỉ vào tế bào thấp nhất thì lúc nào cũng tìm được một thứ gì đó. Còn mười tế bào như thế thì trong 10 000 bức ảnh, sự ngẫu nhiên làm ra chưa đến một bức. Lúc ấy mới nên hỏi các tế bào này có gì chung.
:::

::: answer exr:rnd-heads-in-a-story
(a) Một nửa. (b) Ở chừng sáu trong mười phim. (c) Hãy nhìn những đoạn dài nhất, và đếm xem mặt đổi bao nhiêu lần.
:::

::: solution exr:rnd-heads-in-a-story
(a) Đồng xu không có trí nhớ. Nếu có gì để nói thì năm mặt ngửa là một lí do nhỏ để hỏi xem đồng xu có cân đối không, và lí do ấy lại nghiêng về mặt ngửa.

(b) $10 \times 0{,}626 = 6{,}3$.

(c) Trong mọi dãy 30 lần tung với đồng xu cân đối, 90 phần trăm có một đoạn từ bốn mặt giống nhau trở lên. Hàng do người bịa ra không có đoạn nào dài hơn hai. Cách thử thứ hai: đồng xu cân đối đổi mặt ở chừng một nửa của 29 chỗ nằm giữa hai lần tung. Hàng do người bịa ra đổi 21 lần, bánh xe đổi ở cả 29 chỗ, và bộ xúc xắc tốt đổi 12 lần.
:::

::: answer exr:rnd-two-temperatures
(a) 0,269. (b) 0,378 ở 600 K, và 0,119 ở 150 K. (c) Xem lời giải.
:::

::: solution exr:rnd-two-temperatures
(a) Khoảng cách bằng một $k_\mathrm{B}T$, nên $q = 1/(1 + \mathrm{e}) = 0{,}269$.

(b) Ở 600 K, khoảng cách chỉ còn bằng $0{,}5\,k_\mathrm{B}T$, và $q = 1/(1 + \mathrm{e}^{0{,}5}) = 0{,}378$. Ở 150 K, nó bằng 2, và $q = 1/(1 + \mathrm{e}^{2}) = 0{,}119$.

(c) Khoảng cách là số dương, nên $\Delta E/k_\mathrm{B}T$ dương ở mọi nhiệt độ, và $\mathrm{e}^{\Delta E/k_\mathrm{B}T}$ lớn hơn 1. Vậy $q$ nhỏ hơn $1/(1 + 1)$. Nói bằng lời: tốt nhất thì mọi cú đẩy lên đều thành công, và khi ấy lên với xuống như nhau.
:::

## Xa hơn một bước

::: hint exr:rnd-time-of-the-last
(a) Hãy cắt thời gian thành các khoảng đợi. Trong mỗi khoảng còn lại bao nhiêu bản? (d) Logarit của một tích là tổng của các logarit, và $\ln 10 = 2{,}303$.
:::

::: answer exr:rnd-time-of-the-last
(a) Xem lời giải. (b) $2{,}083/k$, tức là 3,0 chu kì bán huỷ. (c) $\ln(2n) - \ln n = \ln 2$. (d) Sau chừng 80 chu kì bán huỷ.
:::

::: solution exr:rnd-time-of-the-last
(a) Khi còn $j$ bản, khoảng đợi trung bình là $1/(jk)$. Bản cuối cùng mất đi sau tất cả các khoảng đợi ấy, khoảng này nối tiếp khoảng kia, với $j = n$, $n - 1$, xuống đến 1. Trung bình của một tổng là tổng của các trung bình.

(b) $1/4 + 1/3 + 1/2 + 1 = 25/12 = 2{,}083$. Tính bằng phút, bốn khoảng đợi là 3,6; 4,8; 7,2 và 14,4. Đoạn cuối dài gần bằng một nửa của đường thẳng.

(c) Với $\ln n + 0{,}577$ cho $n$ bản và $\ln(2n) + 0{,}577$ cho số bản gấp đôi, chỗ chênh nhau là $\ln 2$. Nói bằng lời: tế bào lớn cần một chu kì bán huỷ để nhỏ bằng tế bào nhỏ.

(d) $\ln(6{,}0 \times 10^{23}) + 0{,}577 = 55{,}3$, và $55{,}3/\ln 2 = 80$ chu kì bán huỷ. Một chất có chu kì bán huỷ 10 phút sẽ mất đến phân tử cuối cùng sau chừng 13 tiếng.
:::

::: hint exr:rnd-a-rule-that-sticks
(a) Hãy thay 15 vào quy tắc rồi chia cho 16. (b) Chia $16x$ cho 16 thì còn dư bao nhiêu? (c) Hãy bắt đầu ở 0 và viết dãy ra cho đến khi có một số trở lại.
:::

::: answer exr:rnd-a-rule-that-sticks
(a) $4 \times 15 + 3 = 63 = 3 \times 16 + 15$. (b) Hai bước cho $16x + 15$, và số dư là 15 với mọi $x$. (c) 1, 5, 9 và 13. Số nào cũng bằng một bội của 4 cộng một.
:::

::: solution exr:rnd-a-rule-that-sticks
(b) $4(4x + 3) + 3 = 16x + 12 + 3 = 16x + 15$. Phần $16x$ là những vòng trọn của bánh xe nên biến mất. Bắt đầu ở đâu, quy tắc đã quên rồi. Số nhân nào có ước chung với cỡ của bánh xe thì lúc nào cũng vứt đi một điều gì đó về chỗ bắt đầu.

(c) Với số nhân 1, bánh xe đi 0, 3, 6, 9, 12, 15, 2 và cứ thế qua mọi chỗ. Dãy ấy đầy đủ, mà chẳng ai gọi nó là ngẫu nhiên. Vậy đi đủ một vòng là điều cần, nhưng chưa phải là đủ. Bốn số nhân là 1, 5, 9 và 13. Với bánh xe có 16 chỗ và số cộng vào là số lẻ, số nhân phải bằng một bội của 4 cộng một.
:::

::: hint exr:rnd-forty-marked
(b) Độ phân tán là $\sqrt{N \times 0{,}5 \times 0{,}5}$. (c) Trong các phân tử đếm được ở giờ thứ 3, bao nhiêu phân tử đã được đếm ở giờ thứ 2? (d) Hãy chia độ phân tán cho số đếm.
:::

::: answer exr:rnd-forty-marked
(a) Giữa 3 và 4 giờ. (b) 20, với độ phân tán 3,2. Số đếm 22 khớp. (c) Các số đếm về sau đến từ cùng những phân tử ấy. (d) Với 10 000.
:::

::: solution exr:rnd-forty-marked
(a) Sau 3 giờ còn 22 và sau 4 giờ còn 19, mà một nửa là 20. Từ hàng này, bạn sẽ đoán chừng 3,7 giờ, còn giá trị đúng là 3,00. Với 40 phân tử, bạn có thể lệch chừng ấy.

(b) $\sqrt{40 \times 0{,}5 \times 0{,}5} = 3{,}2$. Số đếm cao hơn 2, và thế là chưa đến một lần độ phân tán. Trong chừng một phần ba số thí nghiệm như thế, còn lại từ 22 phân tử trở lên.

(c) Nếu ở giờ thứ 2 đã thừa ra hai phân tử thì đến giờ thứ 3 chúng không biến mất. Tế bào nào đã chậm thì còn chậm một thời gian. Các số đếm ở giờ 3, 4, 5 và 6 phần lớn chỉ lặp lại cùng một chút may rủi. Muốn có năm lí do riêng rẽ, bạn cần năm nhóm phân tử riêng rẽ.

(d) Sau một chu kì bán huỷ, độ phân tán là $0{,}5\sqrt N$ và số đếm là $0{,}5\,N$. Lấy số này chia cho số kia được $1/\sqrt N$, và nó bằng 0,01 khi $N = 10\,000$.
:::

::: hint exr:rnd-three-levels
(a) Bước đi bị từ chối để phân tử ở nguyên chỗ cũ, và chỗ ấy được đếm thêm một lần. Bước xuống không cần con số thứ hai. (c) Hãy cho mức 0 trọng số 1, mức 1 trọng số 0,368, rồi tìm trọng số của mức 2.
:::

::: answer exr:rnd-three-levels
(a) 1, 1, 0, 1, 2, 1, 1, 0. (b) 0,25; 0,625; 0,125. (c) 0,665; 0,245; 0,090.
:::

::: solution exr:rnd-three-levels
(a) Lên với 0,21 thì được giữ: 1. Lên với 0,77 thì bị từ chối: lại 1. Xuống: 0. Lên với 0,05: 1. Lên với 0,30: 2. Xuống: 1. Lên với 0,52 thì bị từ chối: 1. Xuống: 0.

(b) Trong tám lần đếm, mức 0 có hai, mức 1 có năm, và mức 2 có một.

(c) Ba mức so với nhau như $1 : \mathrm{e}^{-1} : \mathrm{e}^{-2}$, tức là $1 : 0{,}368 : 0{,}135$. Tổng là 1,503, và từ đó có 0,665; 0,245 và 0,090. Tám bước đi là ít, và trong một chuyến đi những chỗ liền nhau thì giống nhau. Đồng xu lại nói "lên" năm lần trong tám. Ở mức 0, bước "xuống" bị từ chối và mức 0 được đếm thêm một lần. Trong tám bước đi này, chuyện đó không đến lần nào, còn trong một chuyến đi dài thì nó đến luôn.
:::

::: hint exr:rnd-refused-move
(b) Hãy viết chỗ bắt đầu vào trước dãy. Rồi so mỗi số với số đứng trước nó, và gạch nó đi nếu hai số giống nhau. (c) Khi không còn bước đi nào bị từ chối, sau chỗ này có thể đến chỗ nào?
:::

::: answer exr:rnd-refused-move
(a) 3 trong 20, tức là 0,15. (b) 3 trong 6, tức là 0,5. (c) Không. Bước đi bị từ chối là thời gian phân tử ở lại chỗ của nó.
:::

::: solution exr:rnd-refused-move
(a) Trong dãy có ba số 1. Lượt chạy dài cho 0,269. Hai mươi bước đi thì xê dịch nhiều.

(b) Phân tử bắt đầu ở 0, nên bước đi thứ nhất, kết thúc ở 0, đã bị từ chối. Các bước đi có thay đổi gì đó kết thúc ở 1, 0, 1, 0, 1, 0. Trên và dưới thay phiên nhau, nên phần ở trên là một nửa.

(c) Với khoảng cách lớn hơn, các bước đi được giữ vẫn thay phiên nhau, và câu trả lời vẫn là một nửa. Khoảng cách lớn hơn thì giữa hai lần lên mức trên có những hàng số 0 dài hơn. Những số 0 ấy chính là các bước đi bị từ chối. Gạch chúng đi là bạn gạch luôn cả khoảng cách.
:::
