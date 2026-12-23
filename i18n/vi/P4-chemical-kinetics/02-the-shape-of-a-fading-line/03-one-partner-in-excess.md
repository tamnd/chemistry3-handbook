---
title: Lấy dư một chất
source: content/P4-chemical-kinetics/02-the-shape-of-a-fading-line/03-one-partner-in-excess.md
source_hash: 762bf377
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba em nhỏ tìm bạn nhảy trong một hội trường có ba trăm người nhảy. Em nào tìm được bạn thì đi ra ngoài cùng bạn ấy. Một lúc sau cả ba em đều đi rồi. Bây giờ trong hội trường còn bao nhiêu người nhảy? Hai trăm chín mươi bảy. Với các em, lúc cuối hội trường cũng đông như lúc đầu.

Động hoá học sống nhờ mẹo này. Lấy phản ứng $\ce{A + B -> P}$ với $r = k[\ce{A}][\ce{B}]$. Cho vào lượng B gấp một trăm lần A. Trong khi A đi từ tất cả đến không còn gì, B đi từ 100 đến 99. Vậy $[\ce{B}]$ gần như là một hằng số, và bạn được phép gộp nó với $k$.

::: definition def:fad-isolation (Phương pháp cô lập) {lean="none: một phương pháp, không phải một định lí"}
Trong **phương pháp cô lập**, mọi chất tham gia trừ một chất đều được lấy dư nhiều, để trong một lần chạy chỉ có một nồng độ thay đổi. Với $r = k[\ce{A}][\ce{B}]^m$, chất ít là A khi đó tuân theo
$$ r = k'\,[\ce{A}], \qquad k' = k\,[\ce{B}]_0^{\,m}. $$ {#eq:fad-k-prime}
Hằng số $k'$ thuộc về hỗn hợp này. Hằng số $k$ thuộc về phản ứng.
:::

Người ta gọi đây là *giả bậc một*. Đường cong giảm dần thì trung thực. Chỉ có hằng số là một hỗn hợp của hai thứ.

::: figure fig:fad-lonely-among-many {fig=p4-02-lonely-among-many width=1}
Bốn A giữa bốn mươi B, lúc đầu và lúc cuối. Các A đã hết. Các B hầu như không nhận ra điều gì. Hình vẽ.
:::

Mẹo này cũ bằng chính môn động hoá học. Năm 1850, Wilhelmy theo dõi đường mía tách ra trong nước có một acid (@sec:req-wilhelmy). Nước là một chất tham gia trong phản ứng ấy, và nó nhiều đến mức lượng của nó không thay đổi. Acid cũng có mặt trong phương trình tốc độ, nhưng vì một lí do khác: nó hoàn toàn không bị dùng hết. Cả hai nằm yên trong hằng số của ông, và ông tìm được một bậc một rõ ràng cho đường.

## Dư bao nhiêu thì đủ? {#sec:fad-how-large}

Có một quy tắc nói "mười lần là đủ". Đủ cho việc gì? Ta đừng tin nó mà hãy tính.

Giả sử lúc đầu B nhiều gấp $m$ lần A. Khi A đã hết, B giảm từ $m$ xuống $m - 1$. Trên đường đi, trung bình nó gần bằng $m - \tfrac{1}{2}$. Vậy hằng số mà bạn đọc được quá nhỏ, vào khoảng một nửa so với $m$:
$$ \frac{k'_\mathrm{read}}{k\,[\ce{B}]_0} \approx 1 - \frac{1}{2m}. $$ {#eq:fad-excess-error}
Ở đây $k'_\mathrm{read}$ là hằng số đọc được từ đường thẳng.

::: example ex:fad-excess (Giá phải trả khi dư ít)
Chúng tôi cho máy tính tạo ra những lần chạy hoàn hảo với $r = k[\ce{A}][\ce{B}]$. Rồi chúng tôi làm điều mà ai cũng làm: lấy logarit của A, kẻ một đường thẳng, lấy độ dốc của nó.

| B chia cho A, $m$ | $k'$ từ đường thẳng, chia cho $k[\ce{B}]_0$ | $1 - 1/(2m)$ |
| --- | --- | --- |
| 5 | 0,903 | 0,900 |
| 10 | 0,952 | 0,950 |
| 20 | 0,976 | 0,975 |
| 50 | 0,990 | 0,990 |
| 100 | 0,995 | 0,995 |

Ở đây lần chạy nào cũng kéo dài đến khi 75 phần trăm A đã hết. Nếu bạn theo dõi đến 90 phần trăm thì số thứ nhất là 0,870, còn nếu dừng ở 50 phần trăm thì là 0,942. Vậy "mười lần" làm bạn mất 5 phần trăm. Nếu các điểm của bạn đúng đến 1 phần trăm, hãy lấy năm mươi lần.
:::

Sai số này không tự lộ ra. Với B nhiều gấp mười lần, đường của logarit trông vẫn thẳng, và hằng số quá nhỏ 5 phần trăm. Chạy lâu hơn không giúp được gì, và một lần chạy thứ hai với cùng hỗn hợp cho cùng con số sai ấy.

Nhưng bạn biết độ lớn của sai số, nên hãy lấy nó đi. Đừng chia cho $[\ce{B}]$ lúc đầu. Hãy chia cho giá trị ở giữa lần chạy, $[\ce{B}]_0 - \tfrac{1}{2}[\ce{A}]_0$. Đó cũng là mẹo với cát tuyến ở Chương 1 (@sec:rat-chord): một giá trị trung bình thuộc về chỗ chính giữa. Với $m = 5$, cách này để lại sai số 0,3 phần trăm, ở nơi trước đó bạn có mười.

::: figure fig:fad-excess-is-enough {fig=p4-02-excess-is-enough width=1}
Bên trái là logarit của A với ba mức dư, với đơn vị thời gian $1/(k[\ce{B}]_0)$. Bên phải là hằng số quá nhỏ bao nhiêu, theo mức dư. Các chấm lấy từ những lần chạy tính bằng máy, và đường là @eq:fad-excess-error.
:::

::: figure fig:fad-excess-slider {fig=p4-02-excess-slider width=1 interactive=excess-slider}
Hãy chọn có bao nhiêu B cho mỗi A. Đường cong đậm là A, và đường mảnh là một phản ứng bậc một thật. Thanh cho thấy lúc cuối còn lại bao nhiêu B.
:::

## Gỡ nó ra {#sec:fad-undo}

Nhiều báo cáo dừng lại ở $k'$. Thật đáng tiếc, vì $k'$ chỉ là con đường đến thứ bạn muốn. Hãy làm lại lần chạy ấy với những lượng B *khác*, rồi vẽ $k'$ theo $[\ce{B}]_0$. Bạn có thể thấy gì?

- **Một đường thẳng qua gốc toạ độ.** Khi đó $k' = k[\ce{B}]_0$. Bậc theo B là một, và độ dốc là $k$ thật.
- **Một đường thẳng không qua gốc toạ độ.** Khi không có B vẫn còn một tốc độ. Vậy A có một lối ra thứ hai không cần B.
- **Một đường cong.** Khi đó bậc theo B không phải là một. Hãy vẽ logarit của cả hai, và độ dốc là bậc (@sec:fas-order-is-a-slope).

::: figure fig:fad-k-prime-against-b {fig=p4-02-k-prime-against-b width=1}
Ba câu trả lời cho cùng một câu hỏi. Bên trái, một đường thẳng qua gốc toạ độ. Ở giữa, một đường thẳng có tung độ gốc khác 0: một lối thứ hai không cần B. Bên phải, một đường cong nằm ngang dần: có một loại chỗ đang đầy lên. Tính với các số tự đặt ra.
:::

::: example ex:fad-undo (Từ ba hằng số đến hằng số thật)
Ba lần chạy với ít A cho kết quả này.

| $[\ce{B}]_0$, mol/L | 0,100 | 0,200 | 0,300 |
| --- | --- | --- | --- |
| $k'$, 1/s | 0,0120 | 0,0240 | 0,0360 |

B gấp đôi thì $k'$ gấp đôi, và gấp ba thì gấp ba. Đường thẳng đi qua gốc toạ độ, nên $k = 0{,}0120/0{,}100 = 0{,}120$ L/(mol s). Hãy nhìn đơn vị. $k'$ có 1/s, còn $k$ có đơn vị của bậc hai. Bậc toàn phần là hai, và không lần nào trong ba lần chạy cho bạn biết điều đó. Mỗi lần đều là một bậc một hoàn hảo.
:::

## Phần dư che giấu điều gì {#sec:fad-excess-hides}

Một thứ đứng yên thì không thể thấy được trong một lần chạy. Vì vậy chất dư che giấu toàn bộ vai trò của B. Nếu chỉ chạy một lần, bạn không biết gì về bậc theo B. Một đường thẳng của logarit nói "bậc một theo A, trong hỗn hợp này", và không thêm một chữ nào.

Lượng B lớn còn có thể tự gây ra những chuyện khác. Nếu B là một muối, nó làm thay đổi nước ở quanh các phân tử, và ở Chương 12 bạn sẽ thấy điều này làm một tốc độ dời đi như thế nào. Nếu trong B có 0,1 phần trăm một chất nào đó phản ứng nhanh hơn B, thì khi B nhiều gấp nghìn lần A, chất bẩn ấy cũng nhiều bằng A. Và $k'$ khi dư nhiều có thể lớn đến mức cảm biến của bạn quá chậm đối với nó (@sec:rat-late-sensor).

::: pitfall pit:fad-order-one-is-not-the-order (Đường thẳng khi có chất dư không phải là bậc của phản ứng)
"Logarit giảm theo một đường thẳng, nên phản ứng có bậc một." Khi B dư, logarit giảm theo một đường thẳng với *mọi* bậc theo B. Thứ bạn tìm được là bậc theo A. Bậc của phản ứng là tổng, và muốn có nó thì bạn phải thay đổi B từ lần chạy này sang lần chạy khác.
:::

::: check chk:one-partner-in-excess
1. A bắt đầu ở 0,002 mol/L và B ở 0,050 mol/L. B dư gấp bao nhiêu lần, và $k'/[\ce{B}]_0$ quá nhỏ bao nhiêu?
2. $k'$ là 0,030 1/s ở 0,10 mol/L của B và 0,042 1/s ở 0,20 mol/L. Điều này nói gì, nếu mọi điểm nằm trên một đường thẳng?
3. Trong @fig:fad-check-undo-the-excess, phản ứng nào trong ba phản ứng hoàn toàn không cần B?
4. Trong nước, nước có nồng độ 55 mol/L. Có lần chạy nào trong nước cho thấy được bậc theo nước không?
:::

::: figure fig:fad-check-undo-the-excess {fig=p4-02-check-undo-the-excess width=0.9}
Cho câu hỏi 3 của phần kiểm tra. Hằng số $k'$ của ba phản ứng theo lượng B.
:::

Nếu bạn không thể lấy dư thì sao? Có thể B quá đắt, hoặc quá sẫm màu đối với đèn của bạn, hoặc lần chạy có chất dư đã xong trước khi bạn kịp nhìn. Khi đó cả hai chất đều giảm, và bạn phải nhận chúng như chúng vốn thế.
