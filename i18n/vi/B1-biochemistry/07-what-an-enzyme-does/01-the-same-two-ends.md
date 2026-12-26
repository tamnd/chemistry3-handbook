---
title: Vẫn hai đầu ấy
source: content/B1-biochemistry/07-what-an-enzyme-does/01-the-same-two-ends.md
source_hash: 218b8385
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong hoá học của tách trà, cái thìa không có phần việc nào. Nó đi vào, đường tan nhanh hơn, và nó đi ra vẫn như cũ. Có phân tử nào cư xử như thế không?

## Kẻ trở lại như cũ {#sec:enz-comes-back}

Bạn đã gặp một phân tử như thế ở Tập P2. *Invertase*, một protein của nấm men, tách đường mía trong nước, rồi lại y như trước và nhận phân tử tiếp theo (@sec:cat-pocket). Loại protein này có ích đến mức một tế bào vi khuẩn có hàng trăm thứ khác nhau. Bây giờ ta cho từ này một nghĩa chính xác.

::: definition def:enz-enzyme (Enzyme) {lean="none: một định nghĩa"}
**Enzyme** là một protein làm chất xúc tác: nó làm phản ứng nhanh lên, và sau mỗi vòng nó lại là chính nó như lúc đầu. Phân tử bị nó biến đổi là *cơ chất* của nó. Trong tế bào có một ít chất xúc tác làm bằng RNA và cũng làm công việc ấy.
:::

Từ đây, bốn chữ cái giúp ta đỡ phải viết nhiều. E là enzyme, S là cơ chất của nó, ES là cả hai khi S ở trong túi, và P là sản phẩm. Một vòng khi đó là
$$ \ce{E + S <=> ES -> E + P} . $$
Chữ E đứng ở cả hai vế. Cả định nghĩa nằm gọn trong một dòng ấy.

*Một enzyme quay vòng nhanh đến đâu?* Người ta đã gom những con số như thế của chừng hai nghìn enzyme. Enzyme đứng giữa danh sách làm khoảng mười vòng trong một giây [@milo2015e]. Những enzyme nhanh nhất làm hơn một triệu vòng, còn những enzyme chậm nhất cần hơn mười giây cho một vòng. Hãy nhớ "mười vòng một giây" cho một enzyme bình thường. Sách thích in các kỉ lục, mà kỉ lục thì hiếm.

## Một đỉnh thấp hơn {#sec:enz-lower-top}

Vì sao một mối nối của protein bền lâu đến thế trong nước? Mở nó ra là đi *xuống dốc*. Trong nước, các mảnh bền hơn cả chuỗi. Vậy không có gì giữ mối nối ngoài ngọn đồi đứng trước nó.

Bạn đã biết cách vẽ điều này từ Tập O1 (@def:hil-energy-profile). Thung lũng bên trái là S, thung lũng bên phải là P, và đỉnh ở giữa là *trạng thái chuyển tiếp*. Enzyme mở một lối khác, đi từ đúng thung lũng ấy sang đúng thung lũng kia, và đỉnh của lối này thấp hơn (@fig:enz-same-ends).

::: figure fig:enz-same-ends {fig=b1-07-same-ends-lower-hill width=1}
Một phản ứng khi có và khi không có enzyme. Hai đầu vẫn như cũ, chỉ lối đi giữa chúng là khác. Khi có enzyme thì có một thung lũng nhỏ, là lúc cơ chất ở trong túi, và sau nó là một đỉnh thấp hơn. Hình vẽ, không phải số đo.
:::

Đỉnh phải thấp đi bao nhiêu để 400 năm thành một giây? Bạn chỉ cần chu kì bán huỷ, và quy tắc nói rằng mỗi phần của ngọn đồi đều được tính ở số mũ (@sec:hil-height-to-time).

::: example ex:enz-four-hundred-years (Từ 400 năm xuống một giây)
Trong nước ở 25 °C, một nửa số mối nối mở ra sau 400 năm. Enzyme mở một mối nối trong một giây. Như vậy là nhanh gấp bao nhiêu lần, và ngọn đồi thấp đi bao nhiêu?

*Lời giải.* Chu kì bán huỷ $t_{1/2}$ ứng với hằng số tốc độ $k = \ln 2/t_{1/2}$ (@eq:fas-half-life). Một năm có \qty{3.16e7}{s}, nên
$$ k_\mathrm{un} = \frac{\qty{0.693}{}}{400 \times \qty{3.16e7}{s}} = \qty{5.5e-11}{1/s} . $$
Chỉ số "un" viết tắt chữ *uncatalysed*, nghĩa là không có enzyme. Một lượt trong một giây là $k_\mathrm{cat} = \qty{1}{1/s}$. Thừa số là
$$ \frac{k_\mathrm{cat}}{k_\mathrm{un}} = \frac{1}{\qty{5.5e-11}{}} = \qty{1.8e10}{} . $$
Một ngọn đồi thấp đi $\Delta$ làm một bước nhanh lên $e^{\Delta/RT}$ lần. Vậy
$$ \Delta = RT \ln (\qty{1.8e10}{}) = \qty{2.479}{kJ/mol} \times \qty{23.6}{} = \qty{58.6}{kJ/mol} . $$

*Kiểm tra.* Đi theo lối khác: ở nhiệt độ này, một thừa số mười tốn \qty{5.7}{kJ/mol}. Thừa số $1{,}8 \times 10^{10}$ có hơn mười thừa số mười một chút, nên năng lượng phải hơn \qty{57}{kJ/mol} một chút. Đúng như vậy.
:::

Trong nước, cả ngọn đồi cao chừng \qty{132}{kJ/mol}. Enzyme lấy đi chưa đến một nửa, và thế là đủ cho hai mươi tỉ lần.

## Nhanh hơn ở cả hai chiều {#sec:enz-both-ways}

Bây giờ đến dự đoán của bạn. Phản ứng đi theo cả hai chiều. Nếu enzyme làm S thành P nhanh hơn, thì chiều từ P về S ra sao?

Hãy nhìn @fig:enz-same-ends lần nữa, và lần này hãy đi từ phải sang trái. Vẫn là đỉnh ấy. Nếu nó thấp đi với người đến từ S, thì nó cũng thấp đi *đúng bằng ấy* với người đến từ P.

::: theorem thm:enz-same-equilibrium (Một thừa số cho cả hai chiều) {lean="none: hai dòng đại số, có ngay ở đây"}
Cho S và P chuyển thành nhau qua một đỉnh, với các hằng số tốc độ $k_\mathrm{f}$ và $k_\mathrm{r}$. Một enzyme làm đỉnh này thấp đi $\Delta$ và để nguyên S và P. Khi đó cả hai hằng số tốc độ cùng tăng lên $e^{\Delta/RT}$ lần, và hằng số cân bằng $K = k_\mathrm{f}/k_\mathrm{r}$ không đổi.

::: proof
Chiều cao của ngọn đồi là $G_\mathrm{top} - G_\mathrm{S}$ cho chiều đi và $G_\mathrm{top} - G_\mathrm{P}$ cho chiều về. Đỉnh thấp đi thì cả hai hiệu này cùng nhỏ đi $\Delta$. Theo phương trình Eyring (@eq:hil-from-height-to-k), cả hai hằng số tăng lên $e^{\Delta/RT}$ lần. Trong tỉ số, thừa số này giản ước:
$$ \frac{k_\mathrm{f}\, e^{\Delta/RT}}{k_\mathrm{r}\, e^{\Delta/RT}} = \frac{k_\mathrm{f}}{k_\mathrm{r}} = K . $$
:::
:::

Tập P2 có một chứng minh hoàn toàn không cần đến hình một ngọn đồi. Nếu một chất xúc tác chỉ giúp một chiều, người ta có thể dựng một cỗ máy chạy mãi mãi (@der:cat-same-k, @sec:cat-one-side). Chứng minh ấy mạnh hơn. Nó đúng cả khi các túi đã đầy, và cả khi trên lối đi có nhiều đỉnh. Chứng minh của ta dành cho ít phân tử cơ chất và nhiều túi trống, khi ngọn đồi bắt đầu từ S tự do.

::: example ex:enz-both-ways (Hai ngày và một cái chớp mắt)
S thành P với $k_\mathrm{f} = \qty{4e-6}{1/s}$ và trở lại với $k_\mathrm{r} = \qty{1e-6}{1/s}$. Một enzyme làm việc này nhanh lên một triệu lần. Phản ứng dừng ở đâu, và khi nào? (Tự đặt ra cho trang này.)

*Lời giải.* Khi không có enzyme, $K = 4/1 = 4$, nên cuối cùng có bốn P cho mỗi S, tức là 80 phần trăm P. Khi có enzyme, hai hằng số là \qty{4}{1/s} và \qty{1}{1/s}. Tỉ số lại là 4, và cuối cùng *vẫn* là 80 phần trăm P. Cái thay đổi là thời gian. Khoảng cách đến điểm cuối giảm một nửa sau $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$. Đó là \qty{1.4e5}{s}, hay 39 giờ, khi không có enzyme, và \qty{0.14}{s} khi có enzyme.

*Kiểm tra.* Hãy bắt đầu với P tinh khiết. Bây giờ enzyme làm ra S từ P, cho đến khi hỗn hợp có 80 phần trăm P. Vậy chính enzyme "làm ra P" cũng tháo P ra. Nó không đứng về phía nào.
:::

::: figure fig:enz-field {fig=b1-07-field-both-ways width=1}
Ví dụ trên, trong bốn lần chạy. Hai lần bắt đầu với S tinh khiết và hai lần với P tinh khiết. Cả bốn dừng ở 80 phần trăm P. Enzyme dời các đường theo trục thời gian chứ không theo trục kia. Tính ra.
:::

::: figure fig:enz-slide {fig=b1-07-same-ends-lower-hill width=1 interactive=slide-the-hill}
Bạn hãy tự hạ đỉnh xuống. Trong bản đọc trên màn hình có một thanh trượt cho chiều cao của đỉnh, và nó cho thấy cả hai hằng số tốc độ cùng tỉ số của chúng. Trên giấy, hãy so sánh hai đỉnh trong hình. Mũi tên từ bên trái và mũi tên từ bên phải ngắn đi cùng một đoạn.
:::

Vậy vì sao trong tế bào có nhiều phản ứng đến thế chỉ đi theo một chiều? Không phải nhờ enzyme của chúng. Enzyme tiếp theo đã lấy sản phẩm đi trước khi nó kịp quay về, hoặc phản ứng được buộc vào một phản ứng khác đang lao dốc. Chương 14 của tập này tính xem điều đó tốn bao nhiêu. Enzyme mở cửa, còn năng lượng tự do nói đám đông đi về phía nào.

::: check chk:the-same-two-ends
1. @fig:enz-check-changed có bốn giản đồ. Đường màu xám là một phản ứng trong nước. Trong ba đường kia, đường nào có thể là chính phản ứng ấy khi có enzyme, và hai đường còn lại sai ở đâu?
2. Một enzyme hạ ngọn đồi xuống \qty{11.4}{kJ/mol} ở 25 °C. Phản ứng nhanh lên bao nhiêu lần?
3. S tinh khiết cuối cùng cho 30 phần trăm P, sau một năm. Bạn cho enzyme vào. Cuối cùng bạn được bao nhiêu P?
4. Một phân tử của một enzyme bình thường làm việc suốt một giờ. Nó đã biến đổi bao nhiêu phân tử cơ chất, nếu lúc nào cũng có đủ cơ chất?
:::

::: figure fig:enz-check-changed {fig=b1-07-check-what-changed width=1}
Cho câu kiểm tra 1. Đường cong màu xám là phản ứng trong nước. Các đường cong *a*, *b* và *c* là ba lời khẳng định về một enzyme.
:::
