---
title: Đường bao vẽ bằng nét chấm
source: content/T1-chemical-engineering-principles/01-reading-a-plant/04-the-dotted-line.md
source_hash: 2af4a3e6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy đường có chín hộp và chừng hai mươi mũi tên. Bạn không thể giữ tất cả trong đầu. Vì vậy bạn làm như mọi người vẫn làm với một thứ lớn: nhìn một phần của nó và tạm quên phần còn lại. Muốn thế, bạn phải nói thật rõ phần của mình kết thúc ở đâu.

::: definition def:pla-control-volume (Thể tích kiểm soát) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thể tích kiểm soát** là phần của thế giới mà bạn đã chọn để làm phép cân bằng. Mép của nó là một đường khép kín trên hình vẽ. Trong sách này chúng tôi gọi nó là *đường bao*, và vẽ bằng nét chấm. Nó không có bề dày, không chứa gì, và không cần chạy theo một bức tường nào.
:::

::: figure fig:pla-dotted-line {fig=t1-01-dotted-line width=0.95}
Một đường bao quanh hai hộp. Có bốn mũi tên cắt nó, và chỉ bốn mũi tên ấy được tính. Mũi tên nằm giữa hai hộp không cắt nó.
:::

Khi đường bao đã nằm trên giấy thì chỉ còn một việc. Lấy ngón tay đi dọc theo nó một lần, đi hết cả vòng, và ghi lại từng mũi tên mà bạn gặp. Có mũi tên đi vào, có mũi tên đi ra (@fig:pla-dotted-line). Danh sách ấy là tất cả những gì bạn cần. Phần còn lại của hình vẽ, bạn được phép quên.

## Cùng một nhà máy, nhiều đường bao {#sec:pla-many-lines}

Nên vẽ đường bao ở đâu? Không có chỗ nào là chỗ đúng. Có những chỗ hữu ích, và chúng tuỳ vào câu hỏi của bạn. Hãy thử với @fig:pla-line-to-move.

::: figure fig:pla-line-to-move {fig=t1-01-line-to-move width=1 interactive=pla-line-to-move}
Một nhà máy có năm hộp, lấy muối ra khỏi nước biển. Đường bao đang nằm quanh hộp thứ ba và hộp thứ tư. Trong bản chuyển động, bạn đặt nó quanh những hộp khác, và danh sách dưới hình đổi theo.
:::

Bạn muốn hỏi cả nhà máy lấy gì từ biển và trả lại gì cho biển? Vậy hãy vẽ đường bao quanh tất cả. Danh sách ngắn thôi. Nước biển và một nhúm khoáng chất đi vào. Nước ngọt, nước mặn và những gì bể lọc giữ lại đi ra. Bạn muốn hỏi bể lọc làm gì? Vậy hãy vẽ đường bao chỉ quanh bể lọc thôi. Bạn muốn hỏi có bao nhiêu nước đi qua cái bơm? Vậy đường bao phải *cắt* mũi tên ở cái bơm. Một đường bao quanh cả nhà máy không bao giờ nói cho bạn biết điều đó.

::: figure fig:pla-line-through-a-stream {fig=t1-01-line-through-a-stream width=0.95}
Vẫn hai hộp ấy với hai đường bao. Với đường bao lớn, dòng nằm giữa hai hộp không được tính. Với đường bao nhỏ thì có.
:::

Đây là quy tắc cần nhớ. *Một dòng chỉ có mặt trong phép cân bằng của bạn khi nó cắt đường bao của bạn* (@fig:pla-line-through-a-stream). Muốn biết một dòng, hãy dời đường bao cho đến khi nó cắt mũi tên ấy. Muốn gạt đi một dòng mà bạn không biết, hãy dời đường bao cho đến khi mũi tên ấy nằm trọn bên trong.

Vì sao dòng nằm bên trong lại không được tính? Hãy nghĩ đến hai phòng có một cánh cửa ở giữa. Khi một người đi từ phòng này sang phòng kia, số người trong mỗi phòng đều thay đổi. Số người trong cả căn hộ thì vẫn như trước.

## Một ấm nước và ba đường bao {#sec:pla-kettle}

::: example ex:pla-kettle (Nước, ấm, gian bếp)
*Câu hỏi.* Trong ấm có 800 g nước. Nước sôi một lát, và sau đó còn 780 g. Cửa sổ và cửa ra vào của bếp đều đóng. Bao nhiêu khối lượng đã đi ra? *(Những số tròn do chúng tôi đặt ra.)*

*Đường bao thứ nhất, quanh chỗ nước.* Đường này đi theo mặt nước và thành trong của ấm. Có một dòng khối lượng cắt qua nó: hơi nước, 20 g. Nhiệt cũng cắt qua nó, từ phía dưới.

*Đường bao thứ hai, quanh cái ấm.* Bây giờ phần kim loại, cái nắp và dây điện đều nằm bên trong. Hơi nước cắt đường này ở vòi ấm, và vẫn là 20 g. Nhưng nhiệt thì không còn cắt đường bao nữa. Nó sinh ra ở bên trong. Thứ cắt qua là điện, đi theo dây.

*Đường bao thứ ba, quanh gian bếp.* Hơi nước vẫn còn trong phòng, ở trong không khí và thành những giọt trên cửa kính. Vậy khối lượng cắt qua là
$$ \qty{0}{g} , $$
nếu không có không khí lọt qua các khe. Chỉ có điện đi vào, và một ít hơi ấm đi ra qua tường.

*Nhìn lại.* Vẫn một cái ấm và vẫn một phút ấy. Vậy mà câu hỏi "bao nhiêu đã đi ra?" có các câu trả lời là 20 g, 20 g và không gì cả. Không câu nào sai. *Ra khỏi cái gì?* là một phần của câu hỏi.
:::

::: figure fig:pla-three-lines-round-a-kettle {fig=t1-01-three-lines-round-a-kettle width=1}
Ba đường bao quanh một cái ấm: chỗ nước, cái ấm, gian bếp. Mũi tên lượn sóng màu đỏ là năng lượng, mũi tên thường là khối lượng.
:::

Vì vậy, khi đọc trên báo rằng "nhà máy không thải ra nước", trước hết hãy hỏi người viết đã vẽ đường bao ở đâu. Quanh nhà xưởng? Quanh hàng rào? Hay quanh cả nhà máy lẫn nhà máy điện cấp điện cho nó? Những người cãi nhau về một câu như thế thường đồng ý với nhau về các con số, chỉ là trong đầu họ có hai đường bao khác nhau.

Còn một điều nữa dễ quên. Đường bao đứng ở một chỗ, và phép cân bằng còn có một *khoảng thời gian*. Ta đã nhìn cái ấm từ lúc bắt đầu đến lúc kết thúc. Nếu chọn một phút khác, bạn được một con số khác. Với một nhà máy đường, ta nói "trong một giờ" hoặc "cho 100 tấn mía".

::: figure fig:pla-check-what-crosses {fig=t1-01-check-what-crosses width=1}
Dùng cho câu 1 dưới đây. Một xưởng nhỏ làm sữa chua với bốn đường bao, từ A đến D.
:::

::: check chk:pla-dotted-line
1. Với mỗi đường bao trong @fig:pla-check-what-crosses, hãy viết danh sách: cái gì đi vào, cái gì đi ra.
2. Bạn muốn biết dòng 5, sữa chua nguyên vị. Trong bốn đường bao, đường nào giúp được bạn, và đường nào không?
3. Một bồn tắm đang đầy dần, và không có gì chảy ra. Bạn vẽ đường bao quanh chỗ nước. Nước nhiều lên. Đường bao của bạn có di chuyển không? Mũi tên nào cắt qua nó?
4. Một đường bao có thể có hai mũi tên đi vào và không có mũi tên nào đi ra không? Hãy cho một ví dụ trong nhà.
:::
