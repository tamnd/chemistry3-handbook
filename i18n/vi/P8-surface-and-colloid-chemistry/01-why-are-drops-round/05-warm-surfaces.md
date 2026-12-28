---
title: Bề mặt ấm thì rẻ hơn
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/05-warm-surfaces.md
source_hash: 58b1fb8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi một nồi nước nóng lên, sức căng của nó giảm dần. Ở 25 °C, một mét vuông tốn 72 mJ, còn ở 100 °C chỉ tốn 59. Vì sao một bề mặt lại rẻ đi khi nó ấm lên? Câu trả lời đưa trở lại phần nhiệt mà chúng ta đã bỏ ra ngoài từ mục đầu tiên.

## Đường đi xuống {#sec:dro-the-line-falls}

::: figure fig:dro-tension-falls-with-heat {fig=p8-01-tension-falls-with-heat width=1 interactive=dro-tension-falls-with-heat}
Sức căng bề mặt của nước từ 0 °C đến điểm tới hạn ở 374 °C. Các chấm là giá trị đo được, đường là công thức của [@iapws2014].
:::

@fig:dro-tension-falls-with-heat cho thấy các phép đo trên cả quãng đời của nước lỏng. Trên 100 °C, nước chịu áp suất của chính hơi nó, nhờ thế nó vẫn lỏng. Ở vùng nhiệt độ trong bếp, từ 0 đến 100 °C, đường gần như thẳng. Nó kết thúc ở 0. Công thức chỉ có ba con số được khớp:

$$ \gamma = \qty{235.8}{mN/m}\;\tau^{\qty{1.256}{}}\,(1-\qty{0.625}{}\,\tau) \qquad\text{với}\qquad \tau = 1-\frac{T}{\qty{647.096}{K}}. $$ {#eq:dro-iapws}

| Nhiệt độ, °C | sức căng, mN/m | thay đổi khi tăng một kelvin, mN/m |
| ------------------ | ------------------ | ------------------ |
| 0 | 75,65 | −0,140 |
| 10 | 74,22 | −0,146 |
| 25 | 71,97 | −0,154 |
| 50 | 67,94 | −0,168 |
| 100 | 58,91 | −0,193 |
| 200 | 37,67 | −0,228 |
| 300 | 14,36 | −0,229 |

Table: Sức căng của nước và độ dốc của nó. Tính từ @eq:dro-iapws.

Hãy nhìn xem hiệu ứng này lớn cỡ nào. Từ 25 đến 50 °C, sức căng giảm 6 phần trăm. Có thể bạn từng đọc rằng nước ấm giặt sạch hơn vì sức căng của nó thấp hơn. Sáu phần trăm khó mà là lí do chính. Mỡ chảy ra là một lí do tốt hơn.

## Một bề mặt lấy nhiệt vào {#sec:dro-a-surface-takes-heat}

Một phân tử ngoài rìa đã mất vài láng giềng. Điều đó tốn năng lượng. Nhưng nó cũng có nhiều chỗ hơn và bị giữ lỏng hơn. Nó lắc lư và xoay được theo những cách mà một phân tử bên trong không làm được. Vì thế các phân tử ở bề mặt có nhiều cách sắp xếp hơn so với khi chính chúng nằm bên trong. Nói theo ngôn ngữ của Tập P3, bề mặt có *entropy*.

::: figure fig:dro-surface-has-entropy {fig=p8-01-surface-has-entropy width=1}
Cùng những phân tử ấy ở bên trong và ngoài rìa. Các bóng xám là những chỗ mà một phân tử đến được trong một thời gian ngắn. Ở ngoài rìa có nhiều chỗ như thế hơn. Vẽ tay.
:::

Cái giá $\gamma$ là một năng lượng Gibbs, và trong năng lượng Gibbs thì entropy góp vào số hạng $-TS$. Bề mặt càng có nhiều entropy thì cái giá của nó càng giảm nhanh khi $T$ tăng. Vậy độ dốc của đường trong @fig:dro-tension-falls-with-heat *chính là* entropy. Chúng ta có thể chứng tỏ điều này bằng một chu trình. Chu trình ấy không cần hình dung gì về các phân tử.

::: derivation der:dro-film-loop (Cái màng như một chiếc tủ lạnh nhỏ) {lean="none: một chu trình với định luật thứ hai, cho một màng lỏng"}
Hãy lấy một cái màng mở ra và khép lại được, và tính cho một mét vuông bề mặt của nó.

1. Mở màng ở nhiệt độ $T$. Bạn trả công $\gamma(T)$. Màng lấy nhiệt $q$ từ căn phòng để giữ nguyên ở $T$.
2. Làm màng ấm lên một chút, đến $T+\mathrm{d}T$.
3. Khép màng ở nhiệt độ ấy. Bạn nhận lại công $\gamma(T+\mathrm{d}T)$. Số này ít hơn số bạn đã trả.
4. Làm màng nguội về $T$. Mọi thứ lại như trước.

Bạn đã mất công $\gamma(T)-\gamma(T+\mathrm{d}T) = -\mathrm{d}\gamma$. Công ấy làm được gì? Nhiệt đã được lấy vào ở $T$ và trả ra ở $T+\mathrm{d}T$. Cái màng đã chuyển nhiệt từ chỗ lạnh sang chỗ ấm, như một chiếc tủ lạnh. Nếu mọi bước đều làm thật chậm, thì công ít nhất cho việc ấy là $q\,\mathrm{d}T/T$ (Tập P3, Chương 4). Vậy
$$ -\mathrm{d}\gamma = q\,\frac{\mathrm{d}T}{T} \qquad\text{và}\qquad q = -T\,\frac{\mathrm{d}\gamma}{\mathrm{d}T}. $$
Nhiệt ở bước 2 và bước 4 đi vào và đi ra ở nhiệt độ gần như nhau. Phần của chúng trong công chỉ nhỏ cỡ $(\mathrm{d}T)^2$, nên bỏ qua được.
:::

Nhiệt lấy vào ở một nhiệt độ không đổi, chia cho nhiệt độ ấy, là một entropy.

::: theorem thm:dro-surface-entropy (Độ dốc là một entropy) {lean="none: dựa trên định luật thứ hai và một độ dốc đo được"}
Một mét vuông bề mặt mới, tạo ra thật chậm ở nhiệt độ $T$, đem đến **entropy bề mặt**
$$ S_A = -\frac{\mathrm{d}\gamma}{\mathrm{d}T}, $$ {#eq:dro-surface-entropy}
và nó lấy vào nhiệt $T S_A$. Năng lượng của nó là
$$ U_A = \gamma + T S_A. $$ {#eq:dro-surface-total}
:::

Cả công lẫn nhiệt đều đi vào bề mặt mới. $\gamma$ là phần mà ai đó phải trả bằng công. $TS_A$ là phần mà môi trường xung quanh cho không.

::: example ex:dro-cooling (Một bề mặt mới thì lạnh)
Một mét vuông mặt nước mới lấy vào bao nhiêu nhiệt ở 25 °C? Điều đó làm gì lít nước đã biến thành sương 1 µm?

*Độ dốc.* Theo bảng, $S_A = \qty{0.154}{mJ/(m^2 K)}$.

*Nhiệt.* $TS_A = \qty{298}{K}\times\qty{0.154}{mJ/(m^2 K)} = \qty{46}{mJ/m^2}$.

*Năng lượng.* $U_A = 72+46 = \qty{118}{mJ/m^2}$. Hơn một phần ba năng lượng của bề mặt đi vào dưới dạng nhiệt.

*Đám sương.* 6000 m² của nó lấy vào $6000\times\qty{0.046}{J} = \qty{2.8e2}{J}$. Nếu không có nhiệt nào từ ngoài vào, chính nước phải cho nhiệt ấy. Một lít nước cho ra 4,18 kJ khi nguội đi một kelvin, nên nó lạnh đi 0,07 °C.

*Kiểm tra độ dốc.* @eq:dro-iapws cho 72,74 ở 20 °C và 71,19 ở 30 °C. Hiệu là $-1{,}55$ cho 10 K, tức $-0{,}155$ cho một kelvin.
:::

Vậy một cái màng bị kéo rộng ra thì lạnh đi, và một cái màng co lại thì ấm lên. Hiệu ứng này nhỏ, và một đám sương thật lạnh đi vì lí do khác: nước của nó bay hơi. Nhưng con số này có một công dụng. Nó sửa lại ước lượng ở mục đầu tiên.

## Hai phần của cái giá {#sec:dro-two-parts}

::: figure fig:dro-two-parts-of-the-price {fig=p8-01-two-parts-of-the-price width=1}
Năng lượng của một mét vuông mặt nước và hai phần của nó. Phần đậm là công, phần nhạt là nhiệt. Tính từ [@iapws2014].
:::

Trong @fig:dro-two-parts-of-the-price, đường phía trên hầu như không nhúc nhích. Từ 0 đến 100 °C, năng lượng đi từ 114 đến 131 mJ/m². Những láng giềng bị thiếu tốn gần như nhau ở mọi nhiệt độ. Cái thay đổi là cách chia hoá đơn. Càng ấm thì phần trả bằng nhiệt càng nhiều.

Bây giờ hãy nhớ lại cách chúng ta đã ước lượng ra 119 mJ/m². Chúng ta đếm những cặp bị tách. Đó là một *năng lượng*. Vậy phải so nó với $U_A$ chứ không phải với $\gamma$. Với nước, $U_A$ là 118. Đó có phải một thắng lợi không?

Hãy cẩn thận. Một con số khớp chứng tỏ được rất ít. Hãy thử như thế với các chất lỏng khác. Cột cuối hỏi một phân tử mất bao nhiêu phần sự giữ chặt của mình khi nó ra đến rìa.

| Chất lỏng | $\gamma$ | nhiệt $TS_A$ | năng lượng $U_A$ | toàn bộ sự giữ | phần bị mất |
| ------------------ | ---------- | ---------- | ---------- | ---------- | ---------- |
| nitơ, 77 K | 8,9 | 17,5 | 26,4 | 55 | 0,48 |
| hexane | 17,9 | 31,2 | 49,0 | 133 | 0,37 |
| benzene | 28,2 | 39,6 | 67,8 | 186 | 0,36 |
| methanol | 22,1 | 25,0 | 47,1 | 350 | 0,13 |
| nước | 72,0 | 46,0 | 117,9 | 714 | 0,17 |

Table: Các năng lượng tính bằng mJ/m², ở 25 °C trừ nitơ. Toàn bộ sự giữ là năng lượng giữ một phân tử lại trong chất lỏng, tính cho diện tích chỗ của nó. Tính từ [@webbook2026].

Những phân tử không có gì để giấu mất từ một phần ba đến một nửa sự giữ. Như thế là nhiều hơn một phần sáu. Bề mặt của một chất lỏng thật thì lỏng lẻo. Các phân tử ở đó không chỉ thiếu những phân tử phía trên, chúng còn nằm cách nhau xa hơn. Nước và methanol mất ít hơn các chất khác rất nhiều, chỉ khoảng một phần bảy. Phân tử của chúng xoay mình ở rìa và giữ lại phần lớn liên kết hydrogen. Vậy một phần sáu là lời đoán tốt cho nước vì hai sai lầm bù trừ nhau: bề mặt lỏng lẻo hơn một chồng khối lập phương, và các phân tử tiết kiệm được nhiều hơn mức mà một chồng khối lập phương có thể.

Nên dùng một ước lượng thô theo cách ấy. Nó cho đúng cỡ. Khi chúng ta nhìn kĩ hơn, những chỗ nó *trượt* cho biết nhiều điều hơn những chỗ nó trúng.

## Bề mặt biến mất {#sec:dro-the-edge-that-disappears}

::: figure fig:dro-edge-that-disappears {fig=p8-01-edge-that-disappears width=1}
Nước và hơi nước trong một buồng kín và bền, ở ba nhiệt độ. Các chấm biểu diễn khối lượng riêng. Gần 374 °C, hai phía trở nên giống nhau, và đường phân cách mờ đi. Vẽ từ các khối lượng riêng trong [@webbook2026].
:::

Chuyện gì xảy ra ở cuối đường? Trong @fig:dro-edge-that-disappears, chất lỏng nở ra khi nóng lên, còn hơi ở phía trên nó thì đặc lại. Ở 374 °C, hai phía có cùng khối lượng riêng. Khi ấy không còn bên trong và bên ngoài, và không ai nói được một phân tử thuộc về phía nào. Không còn thiếu láng giềng nào. Vậy bề mặt không thể tốn gì cả, và nó không tồn tại. Đó là điểm tới hạn của Tập P3, Chương 8. Nhìn từ phía sức căng, bạn thấy nó đang đến từ rất sớm: ở 300 °C đã mất bốn phần năm cái giá.

Điều này đúng với mọi chất lỏng. *Sức căng giảm theo nhiệt độ và bằng 0 ở điểm tới hạn.* Nó còn cho ta một cách ước lượng nhanh. Một chất lỏng ở gần điểm tới hạn của mình thì có sức căng thấp. Nitơ ở 77 K đã ở mức ba phần năm nhiệt độ tới hạn 126 K của nó, còn nước ở 25 °C thì chưa đến một nửa.

::: check chk:warm-surfaces
1. Một cái màng bị kéo rộng ra thật nhanh, đến mức nhiệt không kịp đi vào. Nó ấm lên hay lạnh đi?
2. Sức căng của một chất lỏng giảm từ 30,0 xuống 28,0 mN/m giữa 290 và 310 K. $S_A$ và $U_A$ ở 300 K là bao nhiêu?
3. Một người bạn nói: "Bề mặt có nhiều entropy hơn bên trong. Vậy bề mặt phải tự hình thành." Câu ấy còn thiếu điều gì?
4. Vì sao sức căng phải bằng 0 ở điểm tới hạn? Hãy dùng chữ "láng giềng".
:::
