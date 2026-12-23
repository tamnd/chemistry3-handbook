---
title: Dụng cụ giấu điều gì
source: content/P4-chemical-kinetics/01-what-is-a-rate/05-what-the-instrument-hides.md
source_hash: 7f788514
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái nhiệt kế đi từ cốc nước đá sang cốc nước ấm. Nước quanh nó ấm ngay tức thì. Con số thì leo lên trong mười hay hai mươi giây. Suốt thời gian ấy, nhiệt kế nói với bạn về chính nó chứ không phải về nước.

Cảm biến nào cũng như vậy, có cái trong một phần triệu giây, có cái trong nhiều phút. Làm sao bạn biết cái của mình có đủ nhanh không?

## Một cảm biến chạy theo sau {#sec:rat-late-sensor}

Nhiều cảm biến theo một quy tắc đơn giản: số đọc càng xa sự thật thì nó đi càng nhanh. Một điện cực, một nhiệt kế, và một chất khí phải luồn qua một lớp màng mỏng đều làm như thế, ít nhất là gần đúng.

::: definition def:rat-late-sensor (Một cảm biến có một thời gian đáp ứng) {lean="none: một mô hình của cảm biến, không phải định lí"}
Một cảm biến có số đọc $S$, còn giá trị thật là $c$. Số đọc đi về phía sự thật với tốc độ tỉ lệ với khoảng cách:
$$ \frac{\mathrm{d}S}{\mathrm{d}t} = \frac{c - S}{\tau}. $$ {#eq:rat-late-sensor}
Thời gian $\tau$ là [thời gian đáp ứng]{.idx} của cảm biến. Sau một thay đổi đột ngột, khoảng cách giảm còn 37 phần trăm sau một $\tau$ và còn 5 phần trăm sau ba $\tau$.
:::

Bây giờ cho sự thật là một phản ứng, $c = c_0e^{-kt}$. Cảm biến cho thấy gì? Thay $S = A\,e^{-kt}$ vào phương trình. Bạn được $-kA = (c_0 - A)/\tau$, nên $A = c_0/(1 - k\tau)$. Phải cộng thêm vào đó giai đoạn khởi động của chính cảm biến, một số hạng chứa $e^{-t/\tau}$. Vậy số đọc là tổng của hai sự giảm, một của phản ứng và một của cảm biến.

**Một phản ứng chậm.** Sau vài $\tau$, số hạng thứ hai không còn nữa. Khi đó số đọc là đường cong thật, chỉ muộn hơn một chút. Muộn bao nhiêu? Muộn $-\ln(1 - k\tau)/k$, và con số này gần bằng chính $\tau$. *Dạng* đường cong đúng, và hằng số bạn đọc từ nó cũng đúng.

**Một phản ứng nhanh.** Bây giờ số hạng thứ nhất tắt nhanh, và thứ bạn thấy lúc cuối chỉ là cảm biến. Đường cong trông vẫn như một sự giảm đẹp. Nó có một hằng số, và các điểm nằm đúng trên nó. Hằng số ấy là $1/\tau$.

::: example ex:rat-late (Năm giây, ba phản ứng)
Một cảm biến có $\tau = 5$ s. Nó cho thấy gì với các phản ứng có $k$ = 0,02; 0,2 và 1 mỗi giây?

Với 0,02: $k\tau = 0{,}1$. Đường cong đến muộn 5,3 s, và phần đuôi của nó có hằng số 0,02. Tốt.

Với 1: $k\tau = 5$. Phản ứng xong sau vài giây. Phần đuôi giảm với $1/\tau = 0{,}2$ mỗi giây. Nếu không biết cảm biến, bạn sẽ báo cáo 0,2 với một phép khớp đẹp, và sai năm lần.

Với 0,2 thì cả hai nhanh như nhau. Số đọc đi theo $(1 + t/\tau)\,e^{-t/\tau}$. Nó bắt đầu phẳng và không có phần đuôi rõ ràng.
:::

::: figure fig:rat-late-sensor {fig=p4-01-late-sensor width=1}
Một sự giảm thật (nét mảnh) và điều mà một cảm biến có thời gian đáp ứng 5 s cho thấy (nét đậm), với ba tốc độ. Bên trái, cảm biến chỉ đến muộn. Bên phải, nó cho thấy chính nó. Kết quả tính toán.
:::

::: figure fig:rat-sensor-lag-slider {fig=p4-01-sensor-lag-slider width=1 interactive=sensor-lag-slider}
Hãy làm phản ứng nhanh lên, từng bước một. Trong một lúc, hằng số của phần đuôi đi theo. Rồi nó dừng lại, và chỉ còn cảm biến.
:::

## Phần đuôi này của ai? {#sec:rat-whose-tail}

Ở đây có một điều khó chịu. Cho sản phẩm là thứ bạn nhìn thấy, đi từ 0 lên 1, với một cảm biến bắt đầu từ 0. Khi đó số đọc là
$$ S = 1 - \frac{e^{-kt} - k\tau\,e^{-t/\tau}}{1 - k\tau}. $$ {#eq:rat-product-late}
Hãy đổi chỗ hai thứ, để $k$ vào chỗ của $1/\tau$ và $1/\tau$ vào chỗ của $k$. Công thức vẫn y nguyên (@exr:rat-late-exchange). Vậy đường cong của một phản ứng chậm với cảm biến nhanh và đường cong của một phản ứng nhanh với cảm biến chậm là *một* đường cong. Không ai nói được từ bản ghi rằng phần đuôi là của ai, dù các điểm có chính xác đến đâu.

::: figure fig:rat-tail-belongs-to-whom {fig=p4-01-tail-belongs-to-whom width=1}
Phần còn thiếu trong số đọc, trên một trục logarit. Hai thế giới khác nhau cho cùng các chấm: một phản ứng 0,05 mỗi giây với một cảm biến 0,5, hoặc ngược lại. Kết quả tính toán.
:::

Vậy người ta tìm ra bằng cách nào? Họ làm một thí nghiệm khác. Dưới đây là ba thí nghiệm tốt.

- **Thử riêng cảm biến.** Cho nó một bước thay đổi đột ngột mà không có phản ứng, rồi xem nó cần bao lâu. Thí nghiệm này cho $\tau$.
- **Đổi cảm biến.** Cái thứ hai mỏng hơn hoặc nhanh hơn. Phần đuôi của phản ứng thì ở nguyên, phần đuôi của cảm biến thì dời đi.
- **Đổi phản ứng.** Một hỗn hợp mát hơn hoặc loãng hơn làm nó chậm lại. Phần đuôi nào không để ý đến điều đó thì thuộc về dụng cụ.

Một quy tắc cho cái nhìn đầu tiên: nếu $\tau$ nhỏ hơn một phần mười thời gian của phản ứng thì bạn có thể quên nó đi khi tìm hằng số. Đường cong đến muộn khoảng $\tau$, và không có gì khác.

## Hỗn hợp chưa trộn đều {#sec:rat-mixing}

Cảm biến có thể hoàn hảo mà bản ghi vẫn nói dối. Phản ứng giữa hai dung dịch cần cả hai ở cùng một chỗ. Trong nước đứng yên, phân tử đi rất chậm. Muốn lan ra một milimét nó cần khoảng bốn phút, và một xentimét thì cần nhiều giờ. Một giọt mực trong cốc nước đứng yên cho thấy điều đó: sau 20 giây vẫn còn những sợi màu. Cái thìa làm trong một giây việc mà cuộc đi bộ ấy làm trong nhiều giờ.

::: figure fig:rat-mixing-takes-time {fig=p4-01-mixing-takes-time width=1}
Một giọt mực trong nước đứng yên, 1, 5 và 20 giây sau khi rơi. Hình vẽ.
:::

Vì vậy, với một cái thìa, bạn không theo dõi được một phản ứng xong trong một giây. Thứ bạn đo được sẽ là cánh tay của bạn. Phép thử cũng giống như với cảm biến: chạy lần thứ hai và khuấy nhanh hơn. Nếu tốc độ thay đổi thì đó không phải là tốc độ của phản ứng. Chương 13 kể người ta đã dựng những gì khi cả cách khuấy tốt nhất cũng quá chậm.

Còn viên sủi? Cốc của nó có cả ba chuyện cùng lúc. Bột phải tan rồi mới phản ứng được. Khí phải rời khỏi nước. Và nó phải tràn ra khỏi cốc thì cái cân mới tin là nó đã đi. Nước làm việc như một cảm biến chậm nằm giữa phản ứng và cái cân. Vậy thứ bạn sẽ đo ở nhà là tốc độ thật của một điều gì đó: tốc độ mà *cái cốc* mất khí. Muốn thấy tốc độ của phản ứng, bạn phải tìm một dụng cụ ngồi gần nó hơn.

::: check chk:what-the-instrument-hides
1. Một điện cực đi được 63 phần trăm của một thay đổi đột ngột sau 2 s. $\tau$ của nó là bao nhiêu? Nó cho thấy một phản ứng có $k = 0{,}01$ mỗi giây muộn bao nhiêu?
2. Bạn khuấy nhanh gấp đôi và hằng số tăng thêm một phần ba. Bạn học được gì?
3. Một bản ghi có phần đuôi 0,5 mỗi giây. Riêng cảm biến, sau một bước thay đổi, cũng có phần đuôi 0,5 mỗi giây. Bạn có thể nói gì về phản ứng?
4. Vì sao một cảm biến đến muộn không làm hỏng *hằng số* của một phản ứng chậm?
:::
