---
title: Mưa trên mái nhà
source: content/A3-instrumental-analysis/02-noise/01-rain-on-a-roof.md
source_hash: e56c24bf
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười một giọt {#sec:noi-two-roofs}

Hai cái mái bằng nhau, một phút, 97 giọt và 108 giọt (@fig:noi-two-roofs). Nếu không ai đếm nhầm, sao hai con số lại không bằng nhau?

::: figure fig:noi-two-roofs {fig=a3-02-rain-on-two-roofs width=1}

Những giọt mưa rơi trúng hai cái mái bằng nhau trong cùng một phút. Vị trí và số giọt do một chương trình gieo ngẫu nhiên.

:::

Hãy theo dõi một giọt. Ở trên cao trong đám mây, nó không biết là bên dưới có hai mái lều. Một cơn gió nhỏ quyết định nó rơi xuống mái trái, mái phải hay bãi cỏ. Giọt tiếp theo không biết gì về giọt đầu. Vậy mưa không *chia* cho mỗi mái một trăm giọt. Mưa vung các giọt xuống, và mái nào hứng được bao nhiêu thì được bấy nhiêu.

Vậy cái gì là cố định? *Trung bình*. Hãy nhìn một cái mái suốt một nghìn phút trong cùng một cơn mưa đều. Các số đếm nằm quanh 100, giống như các số đọc của một cái cân nằm quanh khối lượng của vật (@fig:noi-bars). Ít lần đếm được đúng 100. Khoảng hai phần ba số lần nằm giữa 90 và 110. Độ lệch chuẩn là 10.

::: figure fig:noi-bars {fig=a3-02-counts-as-bars width=1 interactive=rain-counter}

Một nghìn phút mưa trên một cái mái, trung bình 100 giọt mỗi phút. Chiều cao của một cột cho biết có bao nhiêu phút đếm được số giọt ấy. Các cột sẫm cách trung bình không quá 10. Trên web, bạn chọn trung bình và thấy các số đếm trải ra bao xa. Số liệu mô phỏng.

:::

Hai mái của ta chênh nhau 11 giọt. Hai số đếm đều phân tán, nên hiệu của chúng phân tán mạnh hơn, với $\sqrt{10^2 + 10^2} = 14$ (@eq:sca-squares-add). Chênh nhau mười một giọt chẳng có gì đặc biệt. Hai con số bằng nhau mới là điều đáng ngạc nhiên.

## Căn bậc hai của số đếm {#sec:noi-root}

Vì sao lại là 10, khi trung bình là 100? Hãy chia phút ấy thành nhiều khoảnh khắc, ngắn đến mức không khoảnh khắc nào có hai giọt cùng rơi. Lấy 60 000 khoảnh khắc. Trong mỗi khoảnh khắc, xác suất có một giọt là $p = 1/600$, và trung bình là $60\,000/600 = 100$. Đây chính là túi đậu hai màu trong tập A1. Một số đếm như thế phân tán $\sqrt{np(1-p)}$ (@der:qst-count). Ở đây $1 - p$ gần 1 đến mức có thể bỏ đi, còn $np$ chính là trung bình.

::: law law:noi-count (Độ phân tán của một số đếm) {evidence=lab:qst-two-colours lean="none: một định luật thực nghiệm cho các sự kiện có thật; phần toán của nó là độ phân tán của một số đếm trong der:qst-count khi xác suất nhỏ"}

Hãy đếm những sự kiện đến từng cái một, với nhịp trung bình không đổi, và không biết gì về nhau. Nếu số đếm trung bình là $N$ thì các số đếm phân tán với độ lệch chuẩn

$$ s = \sqrt{N}. $$ {#eq:noi-count}

:::

Phần lớn các lần, bạn chỉ có một số đếm và không có trung bình. Khi đó hãy lấy căn bậc hai của số mình có. Với 97, căn là 9,8, còn với 108 là 10,4, và chẳng ai bận tâm đến chỗ khác nhau ấy.

Định luật này đúng cho các giọt mưa trên mái, cho các photon rơi vào đầu dò, cho các ion đến cuối một cái ống, và cho các nguyên tử của một chất phóng xạ khi chúng phân rã. Nó không đúng cho ô tô trên đường, vì chiếc xe sau biết có chiếc xe trước.

Bây giờ cho mưa nặng hạt hơn. Căn bậc hai lớn lên, nhưng số đếm lớn nhanh hơn. Vì thế *phần* của độ run giảm xuống:

$$ \frac{s}{N} = \frac{\sqrt{N}}{N} = \frac{1}{\sqrt{N}}. $$ {#eq:noi-share}

::: example ex:noi-hundred-photons (Một trăm photon)

Một đầu dò đếm được 100 photon trong một lần đọc. Từ lần đọc này sang lần đọc khác, con số ấy run bao nhiêu phần trăm? Còn với 10 000 photon, hay một triệu photon?

Đoán trước đã: ánh sáng nhiều gấp một trăm, nên có lẽ số đọc vững gấp một trăm.

Phép tính: $1/\sqrt{100} = 0{,}10$. Với 10 000 photon là $1/100 = 0{,}01$, và với một triệu là $1/1000 = 0{,}001$. Vậy các số đọc run 10 phần trăm, 1 phần trăm và 0,1 phần trăm.

*Điều này có nghĩa là:* mỗi lần ánh sáng tăng gấp 100 thì ta được lợi gấp 10. Muốn biết một con số chính xác đến 1 phần trăm, bạn cần ít nhất 10 000 photon, và không kĩ sư nào bán được cho bạn một lối đi vòng (@fig:noi-against-count).

:::

::: figure fig:noi-against-count {fig=a3-02-noise-against-count width=1}

Phần của độ run theo số photon. Cả hai trục đều đi theo luỹ thừa của mười. Trên hai trục như thế, căn bậc hai là một đường thẳng: cứ sang phải hai bậc thì xuống một bậc. Số liệu do tính toán.

:::

Chính mắt bạn đã thấy điều này. Chụp một tấm ảnh trong phòng tối, và ảnh đầy những hạt lấm tấm. Ban đêm, chiếc điện thoại không kém đi. Nó chỉ nhận được ít photon hơn (@fig:noi-dark-picture).

::: figure fig:noi-dark-picture {fig=a3-02-picture-in-the-dark width=1}

Ba lần cùng một cái cốc, với 5, với 100 và với 10 000 photon ở những điểm sáng nhất. Ở đây chỉ mô phỏng việc đếm photon, với một đầu dò hoàn hảo.

:::

## Nhiễu và tín hiệu {#sec:noi-words}

Đã đến lúc cần ba từ.

::: definition def:noi-noise (Nhiễu) {lean="none: định nghĩa của một từ, không có gì để chứng minh"}

**Nhiễu** của một số đọc là phần thay đổi từ lần đo lặp này sang lần đo lặp khác, dù trong mẫu không có gì thay đổi. Độ lớn của nó là độ lệch chuẩn $s$ của các lần đo lặp.

:::

Từ này đến từ máy thu thanh, nơi người ta nghe được nó. Ở đây bạn thấy nó: một đường kẻ mọc lông tơ.

Phần nhiễu chỉ do việc đếm mà có, không do thứ gì khác, có tên riêng. Đó là **nhiễu hạt**. Walter Schottky mô tả nó năm 1918 cho các electron trong một bóng đèn của máy thu thanh [@schottky1918; @wikipediashotnoise2026]. Hãy nghĩ đến những viên bi chì nhỏ rơi lộp độp xuống một tấm tôn.

::: definition def:noi-signal-to-noise (Tỉ số tín hiệu trên nhiễu) {lean="none: định nghĩa của một tỉ số, không có gì để chứng minh"}

**Tỉ số tín hiệu trên nhiễu** $S/N$ là tín hiệu, tức là số đọc trừ mẫu trắng, chia cho độ lệch chuẩn của nhiễu. Nó không có đơn vị.

:::

Tín hiệu 30 trên nền nhiễu 10 có $S/N = 3$. Với một số đếm không có mẫu trắng, $S/N = N/\sqrt{N} = \sqrt{N}$. *Ở đây các chữ cái giăng một cái bẫy:* chữ $N$ trong $S/N$ là nhiễu (tiếng Anh là *noise*), còn chữ $N$ kia là một số đếm. Ai cũng viết như thế, nên hãy đọc cả cụm $S/N$ như một từ.

Trong ba hình của @fig:noi-three-views, một hình cho bạn thấy cái kim, một hình cho thấy các photon, và một hình cho thấy định luật. Cả ba là một.

::: figure fig:noi-three-views {fig=a3-02-three-views-noise width=1}

Nhiễu, nhìn ba lần. Bên trái: điều bạn thấy, một cái kim không bao giờ đứng yên. Ở giữa: điều các photon làm. Chúng đến lúc nào tuỳ ý, khi thì hai hạt một lúc, khi thì chẳng có hạt nào. Bên phải: điều ta viết, độ phân tán của một số đếm và phần của nó.

:::

::: check chk:noi-how-much-light

@fig:noi-check-light cho thấy ba bản ghi của cùng một cốc, tính bằng phần trăm của trung bình. Đèn không sáng như nhau trong ba lần.

1. Bản ghi nào có nhiều ánh sáng nhất?
2. Bản ghi A run khoảng 10 phần trăm. Mỗi số đọc có bao nhiêu photon?
3. Bản ghi C run khoảng 1 phần trăm. Ánh sáng của nó nhiều gấp mấy lần của A?

:::

::: figure fig:noi-check-light {fig=a3-02-check-how-much-light width=1}

Dùng cho @chk:noi-how-much-light. Số liệu mô phỏng, chỉ có nhiễu của việc đếm.

:::
