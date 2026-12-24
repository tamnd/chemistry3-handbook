---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/07-spectra/solutions.md
source_hash: e6c5d20c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eight-numbers
1. Hai vòng, với tổng là 8. (Sáu vòng cũng cho 8, vì đó là phía trong gương.) Độ cao là $2 \times 8/8 = 2$.
2. Chỉ có tổng cho 0 vòng là khác 0, và nó bằng 24. Câu hỏi "0 vòng?" hỏi về phần không dao động, và phần ấy bằng tám lần trung bình.
3. $hN/2 = 20$ với $N = 16$, vậy $h = 2{,}5$.
4. `Forward` quay ngược với sóng, nên sóng đứng yên và cộng dồn lại. `Back` bắt đầu từ cái đang đứng yên và cho nó quay trở lại.
:::

::: answer chk:a-mirror-that-moves
1. Bản ghi (a) đi với phổ 3: một sóng không bao giờ yếu đi là một màu. Bản ghi (b) đi với phổ 2: muốn có phách thì cần hai màu gần nhau. Bản ghi (c) đi với phổ 1: một cú vọt rồi lịm đi thì cần nhiều màu.
2. Thay đổi 2 mm, vì ánh sáng vừa đi vừa về. Trong 0,2 cm có $2000 \times 0{,}2 = 400$ dao động.
3. $1/0{,}05 = 20$ cm⁻¹.
4. Hiệu đường đi đứng yên, nên không có sóng nào của ánh sáng đỏ đi qua và không có số đo nào được đọc. Các bước vẫn đều nhau. Nếu dùng đồng hồ, thiết bị đã đọc cùng một số đo rất nhiều lần.
:::

::: answer chk:how-long-and-how-often
1. Vạch đứng gần 950 trong phổ này và gần 2270 trong phổ kia. Vạch thật thì giữ chỗ của mình. Trục thứ nhất kết thúc ở 1975, và $2 \times 1975 - 950 = 3000$. Trục thứ hai kết thúc ở 2634, và $2 \times 2634 - 2268 = 3000$. Cả hai đều nói 3000.
2. Ở 15, ở 15 (chạy lùi), ở 2 (chạy lùi) và ở 2.
3. Với kết thúc gắt, chỗ trũng bắt đầu hiện ra khi khoảng cách nhân với $L$ vào khoảng 0,7, nên $L$ vào khoảng 0,4 cm. Cách ước chừng $1/L$ cho 0,5 cm. Gương đi một nửa quãng ấy, từ 2 đến 2,5 mm.
4. Nửa nhịp đọc tăng từ 7901 lên 15 803 cm⁻¹. Độ rộng của các vạch giữ nguyên, vì $L$ không đổi.
:::

::: answer chk:a-soft-end
1. B là hộp: nó có những chỗ thụt xuống dưới 0. Ở A và C, những chỗ thụt ấy rất nông. C làm từ một nửa bản ghi, vì các vạch của nó rộng gấp đôi các vạch của A. Hãy nhìn vào chân trước, rồi mới nhìn độ rộng.
2. $0{,}5 \times 1{,}000/0{,}603 = 0{,}83$ cm⁻¹.
3. Bản ghi bị cắt với kết thúc gắt. Một cửa sổ nhỏ dần về hai đầu chữa được, và làm các vạch rộng ra. Bản ghi dài hơn thì không chữa được: các chỗ thụt xích lại gần vạch hơn mà vẫn sâu như cũ.
4. Các số 0 đặt nhiều điểm gấp bốn lên cùng một đường cong. Hãy hỏi gương đã đi bao xa.
:::

::: answer chk:noise-and-smoothing
1. A là trung bình của 21 điểm: nó thấp nhất và rộng nhất. B là trung bình của 5 điểm: nó cao và còn gồ ghề. C là parabol qua 21 điểm: nó trơn, cao hơn A, và ở hai bên pic nó thụt xuống dưới nền một chút.
2. Nhiễu phải nhỏ đi 8 lần, và muốn thế cần $8^2 = 64$ lượt quét, tức là 128 s.
3. Trung bình cho $15/5 = 3$. Parabol cho $(-6 + 24 + 119 + 24 - 6)/35 = 4{,}4$.
4. Đồng nghiệp của bạn. Khi đường cong được làm trơn, độ cao giảm đi, còn diện tích thì không.
:::

## Những bước đầu tiên

::: answer exr:fou-four-numbers
(a) 4; 4; 0; 4. (b) Một phần đứng yên bằng 1, và sóng một vòng cao 2. (c) $1 + 2 = 3$; $1 + 0 = 1$; $1 - 2 = -1$; $1 + 0 = 1$.
:::

::: solution exr:fou-four-numbers
(a) 0 vòng: $3 + 1 - 1 + 1 = 4$. Một vòng: $3 + 0 + 1 + 0 = 4$. Hai vòng: $3 - 1 - 1 - 1 = 0$. Ba vòng: lại là 4. Cái bóng thứ hai của sóng một vòng là $0; 1; 0; -1$, và tổng của nó là $1 - 1 = 0$. Số đo 1 và số đo 3 bằng nhau, nên cái bóng ấy không tìm thấy gì.

(b) Tổng cho 0 vòng chia cho 4 là một phần đứng yên bằng 1. Một vòng có tổng 4, và $h = 4/(N/2) = 2$. Câu trả lời cho ba vòng là bóng trong gương của câu trả lời cho một vòng.

(c) Sóng cao 2 là $2; 0; -2; 0$. Cộng với phần đứng yên 1 thì được $3; 1; -1; 1$.
:::

::: answer exr:fou-which-looks-slow
(a) 25. (b) 20; 20; 5; 5; 20. (c) Sóng 30 và sóng 45. (d) 20, 30 và 70.
:::

::: solution exr:fou-which-looks-slow
(a) Một nửa của 50 là 25 vòng trong một giây.

(b) và (c) Cứ bớt đi 50 cho đến khi con số nằm giữa $-25$ và $25$: 20 giữ nguyên, $30 - 50 = -20$, $45 - 50 = -5$, $55 - 50 = 5$, $70 - 50 = 20$. Dấu trừ nghĩa là chạy lùi.

(d) Chính 20, rồi $50 - 20 = 30$, và $50 + 20 = 70$. Sóng tiếp theo sẽ là 80. Phổ của các số đo thường không phân biệt được chúng.
:::

::: answer exr:fou-length-for-width
(a) 0,151 cm, và gương đi 0,75 mm. (b) 0,25 cm, 3951 số đo. (c) 10 cm, gương đi 5 cm, 158 028 số đo. (d) 1 s và 40 s.
:::

::: solution exr:fou-length-for-width
(a) $L = 0{,}603/4 = \qty{0.151}{cm}$. Ánh sáng vừa đi vừa về, nên gương đi một nửa quãng ấy, 0,075 cm.

(b) $L = 1/4 = \qty{0.25}{cm}$, và $0{,}25/(6{,}328 \times 10^{-5}) = 3951$.

(c) $L = 1/0{,}1 = \qty{10}{cm}$. Gương đi 5 cm về mỗi phía, và có $10/(6{,}328 \times 10^{-5}) = 158\,028$ số đo.

(d) Quãng từ $-L$ đến $L$ dài $2L$. Vậy (b) mất $0{,}5/0{,}5 = \qty{1}{s}$ và (c) mất $20/0{,}5 = \qty{40}{s}$. Vạch sắc nét thì tốn thời gian, chưa kể đến nhiễu.
:::

::: answer exr:fou-which-window
(a) Cửa sổ Hann. Tam giác cũng cho thấy được, nhưng không rõ bằng. (b) Hộp. (c) Không có gì thay đổi ở cả ba cách nhìn. Sự thay đổi xảy ra trong chương trình.
:::

::: solution exr:fou-which-window
(a) Ở $5/L$, hộp vẫn còn những cái chân khoảng 3 phần trăm, cao gấp ba lần vạch của vết khí. Ở đó Hann chỉ để lại khoảng 0,05 phần trăm. Cái chân cao nhất của tam giác là 4,7 phần trăm, nhưng ở $5/L$ các chân của nó đã hạ xuống khoảng 0,5 phần trăm. Vạch của vết khí có nhô lên, nhưng không rõ bằng. Hann là lựa chọn chắc chắn.

(b) Hộp. Vạch của nó rộng $0{,}603/L$, nhỏ hơn khoảng cách. Với Hann, mỗi vạch rộng $1{,}000/L$, lớn hơn khoảng cách, nên hai vạch thành một ngọn đồi.

(c) Thiết bị làm việc như cũ, các phân tử dao động như trước, và đầu dò viết ra đúng những số đo ấy. Cửa sổ là một danh sách trọng số mà chương trình đem nhân vào các số đo sau đó. Vì vậy từ một bản ghi, bạn làm được cả hai phổ, và nhiều năm sau bạn vẫn đổi ý được, nếu bản ghi còn được giữ.
:::

## Thêm một ý nữa

::: answer exr:fou-why-a-mirror
(a) Phần $2\pi Nn/N = 2\pi n$. (b) Xem lời giải. (c) 513 và 512. (d) Không.
:::

::: solution exr:fou-why-a-mirror
(a) Góc là $-2\pi(N - j)n/N = -2\pi n + 2\pi jn/N$. Phần đầu là $n$ vòng đầy và không làm thay đổi gì. Phần còn lại là góc của $Y_j$ với dấu ngược lại.

(b) Vậy trong $Y_{N-j}$, mỗi số đo quay cùng một góc như trong $Y_j$, nhưng ngược chiều kim đồng hồ thay vì theo chiều kim đồng hồ. Nếu các số đo là số thường, cả hình các mũi tên bị lật qua trục như trong gương. Mũi tên trong gương dài đúng như mũi tên thật.

(c) Với $N = 1024$, các cặp là 1 và 1023, 2 và 1022, cho đến 511 và 513. Số 0 và số 512 không có bạn cặp. Vậy có $511 + 2 = 513$. Với $N = 1023$, chỉ có 0 là không có bạn cặp, và có 511 cặp: 512.

(d) Không. Một số đo là mũi tên có thể có góc riêng, và góc ấy không bị lật. Vì thế ở F1 ta nói được một âm quay theo chiều nào, và phổ ở đó có bên trái và bên phải.
:::

::: answer exr:fou-scans-ten-times
(a) 100 lượt quét, 2,5 min. (b) 400 lượt quét, 10 min. (c) Tất cả 10 000 lượt quét, hơn bốn tiếng một chút.
:::

::: solution exr:fou-scans-ten-times
(a) $\sqrt n = 10$, nên $n = 100$, và $100 \times \qty{1.5}{s} = \qty{150}{s}$.

(b) Nhiễu phải bằng một phần năm của 0,5 phần trăm, tức là 0,1 phần trăm. Nó phải nhỏ đi 20 lần, và $20^2 = 400$ lượt quét mất 600 s.

(c) $100^2 = 10\,000$ lượt quét mất 15 000 s, tức là 4,2 tiếng, trong đó bạn đã có 2,5 min. Suốt bốn tiếng, đèn thay đổi, phòng ấm lên, và hơi nước trong thiết bị lúc nhiều lúc ít. Định luật chỉ đúng chừng nào không có gì trôi. Vậy hãy xem nhiễu có còn giảm theo căn bậc hai của số lượt quét không, và dừng lại khi nó thôi giảm như thế.
:::

::: answer exr:fou-mean-by-hand
(a) 4,6; 5,0; 5,0; 5,0; 4,8. (b) 6,7 và 8,1. (c) Không cách nào trong ba cách báo điều đó.
:::

::: solution exr:fou-mean-by-hand
(a) Các tổng là 23, 25, 25, 25 và 24. Chín số đo cho năm con số, vì mỗi đầu rơi mất hai.

(b) $(4 + 12 + 4)/3 = 6{,}7$. Parabol cho $(-3 \times 2 + 12 \times 4 + 17 \times 12 + 12 \times 4 - 3 \times 3)/35 = 285/35 = 8{,}1$.

(c) Với giá trị thật là 4, trung bình của năm điểm ở giữa đáng lẽ là 3,4. Số đo hỏng nâng nó lên 5,0, và lan ra cả năm con số thu được. Kết quả trông như một ngọn đồi rộng và phẳng, mà người ta thì dễ tin một ngọn đồi hơn một cái gai. Parabol để lại một cái gai 8,1. Không cách làm trơn nào đánh dấu số đo hỏng cho bạn. Hãy nhìn các số đo trước, và so hai lượt quét: tia lửa điện chỉ có trong một lượt.
:::

::: answer exr:fou-area-stays
(a) và (b) Xem lời giải. Các trọng số phải cộng lại bằng 1. (c) 0,447 và 0,697. (d) Nó nhỏ đi một phần mười.
:::

::: solution exr:fou-area-stays
(a) Mỗi số đo $y_n$ có mặt trong năm trung bình, mỗi lần là $y_n/5$. Trong tổng của mọi trung bình, nó hiện ra thành $5 \times y_n/5 = y_n$. Vậy tổng của các trung bình bằng tổng của các số đo. Ở gần hai đầu thì thiếu mất vài chỗ trong năm chỗ, nhưng các số đo ở đó bằng 0.

(b) Cũng theo cách ấy, $y_n$ hiện ra với hệ số $(-3 + 12 + 17 + 12 - 3)/35 = 35/35 = 1$. Điều duy nhất ta đã dùng là các trọng số cộng lại bằng 1.

(c) Với trung bình, $\sqrt{5 \times (1/5)^2} = 1/\sqrt5 = 0{,}447$. Với parabol, $\sqrt{9 + 144 + 289 + 144 + 9}/35 = \sqrt{595}/35 = 0{,}697$.

(d) Các trọng số cộng lại bằng $9/10$. Mọi diện tích đều ra thiếu một phần mười. Nếu bạn chia cho 9 thay vì cho 10 thì đúng.
:::

::: answer exr:fou-hum-of-mains
(a) 50. Đó là tiếng ù của điện lưới. (b) Ở $j = 100$, và ở phía trong gương là 1900. (c) Ở 5 vòng trong một giây, chậm chẳng khác gì một pic thật. (d) Nó biến mất. 50 điểm.
:::

:::: solution exr:fou-hum-of-mains
(a) Năm dao động trong 0,1 s là 50 dao động trong một giây. Ở nhiều nước, điện lưới dao động đúng như thế, và mỗi dây điện trong phòng truyền một chút dao động ấy sang dây của đầu dò.

(b) Bản ghi dài 2 s, nên gợn rung đi được 100 vòng trong đó. @fig:fou-answer-hum cho thấy vạch ấy. Bản thân cái pic thì rộng và chậm, và nó nằm ở vài số $j$ đầu tiên.

(c) $50 - 45 = 5$ vòng trong một giây. Bây giờ một dao động kéo dài 0,2 s, trông như một dãy pic nhỏ. Làm trơn đến mức xoá được nó thì cũng ép luôn cái pic thật xuống. Với 1000 số đo trong một giây, hai thứ ở rất xa nhau.

(d) Hai mươi số đo là 0,02 s, đúng một dao động của tiếng ù. Trên trọn một vòng, trung bình bằng 0, nên không còn lại gì. Đó lại là cái sàng ở @sec:wav-mean. Với 60 vòng trong một giây, một dao động có 16,7 số đo, và không số nguyên nào vừa. Ba dao động có 50 số đo, và thế thì vừa.

::: figure fig:fou-answer-hum {fig=f5-07-answer-hum width=0.9}
Phép biến đổi của bản ghi. Cái pic nằm ở đầu chậm, còn tiếng ù đứng riêng một mình ở 50 vòng trong một giây.
:::
::::

::: answer exr:fou-one-bad-reading
(a) Tất cả đều bằng 8. (b) Cả tám câu. (c) Chỗ sai nằm trong bản ghi, còn bạn thấy nó trong phổ. (d) Ở bản ghi.
:::

::: solution exr:fou-one-bad-reading
(a) Trong mỗi tổng của tám tổng, chỉ có một tích khác 0: $8$ nhân một mũi tên dài 1. Mũi tên thu được dài 8, dù nó chỉ về hướng nào.

(b) Cả tám câu. Một số đo hỏng có phần trong mọi câu hỏi. Một chỗ hỏng trong *phổ* thì chỉ là một chỗ hỏng, còn một chỗ hỏng trong bản ghi thì ở khắp nơi.

(c) Đầu dò đã viết chỗ sai vào bản ghi. Các phân tử không dính dáng gì, và thiết bị thì đóng kín nên không ai thấy gì cả. Trong bản ghi, nó là một điểm giữa hàng nghìn điểm và rất dễ bị bỏ qua. Trong phổ, nó là một sóng trên khắp trục. Số đo hỏng nằm càng xa cú vọt thì gợn sóng càng mau.

(d) Ở bản ghi, vì ở đó nó chỉ là một con số. Hãy so các lượt quét với nhau: ở một chỗ, có một lượt lệch hẳn khỏi mọi lượt khác. Hãy bỏ lượt quét ấy ra, và ghi lại rằng bạn đã bỏ.
:::

::: answer exr:fou-read-program
(a) $-40$; $-10$; 30; 50. (b) Sóng trông như chạy lùi. (c) Nó để nguyên $-70$. (d) Tất cả đều bằng 0.
:::

::: solution exr:fou-read-program
(a) 60 lớn hơn 50, nên thành $-40$. 90 thành $-10$. 130 thành 30. 250 thành 150 rồi thành 50, mà 50 không lớn hơn 50, nên vòng lặp dừng.

(b) Từ số đo này đến số đo sau, mũi tên quay lùi chưa đến nửa vòng.

(c) $-70$ không lớn hơn 50, nên không có gì xảy ra. Đáng lẽ nó phải thành 30. Thiếu một vòng lặp thứ hai: chừng nào `turns` còn nhỏ hơn $-50$ thì cộng thêm `rate`.

(d) Giữa hai số đo, sóng đi được nửa vòng, và nó bắt đầu từ 0. Vậy số đo nào cũng rơi vào một chỗ sóng bằng 0: $0; 0; 0; \dots$ Nếu sóng bắt đầu ở đỉnh, các số đo là $1; -1; 1; -1$ và mọi chuyện đều ổn. Đúng tại nửa nhịp đọc, độ lớn còn tuỳ sóng bắt đầu ở đâu. Vì thế định luật nói "chậm hơn nửa nhịp đọc".
:::

::: answer exr:fou-ethanol-hum
(a) 3,408 s và 0,293 vòng trong một giây. (b) 7,1 vòng trong một giây, khoảng 24 bước. (c) Khoảng 680. 400 số đo đầu tiên thì quá ít. (d) 268 triệu và 229 376.
:::

::: solution exr:fou-ethanol-hum
(a) $16\,384 \times \qty{208.0}{µs} = \qty{3.408}{s}$. Một vòng trong bản ghi là $1/3{,}408 = 0{,}293$ vòng trong một giây.

(b) Từ vạch thứ nhất đến vạch thứ tư có khoảng 21 vòng trong một giây, nên từ vạch này sang vạch sau là 7,1. Đó là $7{,}1/0{,}293 = 24$ bước của $j$.

(c) Hai vạch cạnh nhau lại cùng nhịp sau $1/7{,}1 = \qty{0.141}{s}$, tức là $0{,}141/(208{,}0 \times 10^{-6}) = 677$ số đo. 400 số đo đầu tiên kéo dài 0,083 s, hơn một nửa quãng ấy một chút. Vì vậy các vòng rỗng chỉ làm thành một ngọn đồi.

(d) $16\,384^2 = 268\,435\,456$. Cách nhanh có 14 tầng, mỗi tầng 16 384 tích, tất cả 229 376. Ít hơn 1170 lần.
:::

## Xa hơn một bước

::: hint exr:fou-hard-end
Với (b), hãy nhân tổng với $1 - \mathrm{e}^{\mathrm{i}\alpha}$ và xem những gì triệt tiêu nhau. Với (d), hãy xét câu hỏi đứng gần $p$ nhất trong trường hợp xấu nhất. Nó cách bao xa, và khi thêm số 0 thì cách bao xa?
:::

::: answer exr:fou-hard-end
(a) và (b) Xem gợi ý. (c) $N$ ở $j = p$ và 0 ở mọi chỗ khác. Với $p = 4{,}5$: 10,2; 10,2; 3,4 và 1,0. (d) 36 phần trăm, và 10 phần trăm khi có thêm số 0.
:::

::: hint exr:fou-four-hours
Mỗi lời mời có số lượt quét $n$ của nó và nhiễu của một lượt quét. Với C, hãy đếm cả các số đo có nhiễu: một lượt quét chỉ còn một nửa số đo thì chỉ đem $1/\sqrt2$ nhiễu vào phổ. Sau đó hãy hỏi vạch cao bao nhiêu, nếu thiết bị làm nó rộng hơn bề rộng của chính nó.
:::

::: answer exr:fou-four-hours
(a) Cả hai đều 0,026, tức là 1/38. (b) 0,013, bằng một nửa của A: số lượt quét gấp đôi cho $1/\sqrt2$, và trong mỗi lượt, số lượng số đo có nhiễu còn một nửa lại cho $1/\sqrt2$ nữa. Một vạch rộng hơn $1/L$ nhiều thì giữ được độ cao, nên C tốt gấp đôi. Một vạch hẹp hơn $1/L$ mất khoảng một nửa độ cao, nên để tìm ra nó thì C chỉ tốt bằng A. Nhưng C vẽ nó rộng gấp đôi, và hai vạch gần nhau sẽ nhập làm một. (c) Với các lời mời kéo dài: trong lúc đo, hãy ghi thường xuyên chùm sáng không có mẫu. (d) B, nếu đèn trôi hoặc mẫu thay đổi. Phải ghi số lượt quét, độ dài của bản ghi, cửa sổ và cách làm trơn.
:::

::: hint exr:fou-one-wavenumber-apart
Ở câu (c), trục gập lại ở nửa nhịp đọc mới. Đáng lẽ vạch đứng bên ngoài nếp gấp bao xa thì nay nó đứng bên trong bấy xa.
:::

::: answer exr:fou-one-wavenumber-apart
(a) Sau 1 cm. Ở 0,5 cm, lần đầu tiên hai sóng ngược nhịp, và cho đến lúc ấy thì một sóng yếu dần trông cũng y như vậy. (b) 0,74 cm và 11 694 số đo; 1,16 cm và 18 331 số đo. (c) Ở 1560,6 và 1559,6, theo thứ tự ngược lại. (d) Rằng với độ dài này, một vạch và hai vạch cho ra cùng một ngọn đồi, nên câu ấy phải là "một vạch, hoặc vài vạch đứng gần nhau hơn khoảng 2 cm⁻¹".
:::

::: hint exr:fou-published-peak
Độ rộng sau khi làm trơn cho bạn biết phải xem hàng nào của bảng. Độ cao trong bảng là cái còn lại của một độ cao bằng 1.
:::

::: answer exr:fou-published-peak
(a) 9,4 s và 50,1. 18,8 s và 50,1. (b) 1,00: hai pic cao bằng nhau. (c) Khoảng 513 và 501 cho pic thứ nhất, 1007 và 1001 cho pic thứ hai. Trong phạm vi làm tròn, chúng không thay đổi. (d) Rằng theo độ cao thì chất thứ hai có nhiều hơn, và cả hai pic rộng hơn bề rộng thật. Ví dụ: "Mỗi giây một số đo, trung bình của 11 điểm; độ cao đọc trên bản ghi chưa làm trơn."
:::

::: hint exr:fou-fast-four
Phép biến đổi của hai số chỉ biết hai câu hỏi, "0 vòng?" và "1 vòng?". Một mũi tên quay được hai vòng trong cả hai số đo ấy thì làm gì, trong lúc bạn đi từ số đo này sang số đo kia?
:::

::: answer exr:fou-fast-four
(a) Chẵn: $3; -1$ cho 2 và 4. Lẻ: $1; 1$ cho 2 và 0. (b) $Y_0 = 2 + 2 = 4$, $Y_1 = 4 - 0\,\mathrm{i} = 4$, $Y_2 = 2 - 2 = 0$, $Y_3 = 4 + 0\,\mathrm{i} = 4$. Với hai số đo, hai câu hỏi tiếp theo lặp lại hai câu đầu. (c) 16 và 8. (d) Với 2, 4, 8, 16 và cứ thế. Với 1000 số đo, chương trình có thể thêm 24 số 0, hoặc chia cả cho 5 nữa, vì $1000 = 2 \times 2 \times 2 \times 5 \times 5 \times 5$.
:::
