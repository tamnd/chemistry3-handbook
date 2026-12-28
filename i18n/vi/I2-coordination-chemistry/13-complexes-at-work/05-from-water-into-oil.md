---
title: Từ nước lên dầu
source: content/I2-coordination-chemistry/13-complexes-at-work/05-from-water-into-oil.md
source_hash: 01c3e840
translator: agent:vi-2026-12
reviewed_by: ""
---

Cobalt và nickel đứng cạnh nhau trong bảng tuần hoàn, và người ta cũng gặp chúng cạnh nhau trong quặng và trong pin cũ. Ion của chúng có cùng điện tích, 2+, và to gần như nhau. Trong nước chúng ở lẫn với nhau, một ion hồng và một ion lục. Không cái lọc nào phân biệt được.

Vậy mà vẫn phải tách chúng ra, vì pin cần hỗn hợp này còn thép cần hỗn hợp kia. Làm sao tách hai ion như thế khỏi nhau?

## Hai lớp {#sec:wrk-two-layers}

Dầu đổ lên nước thì nằm ở trên. Ion kim loại không vào dầu: nó có hai điện tích và một lớp áo nước, mà dầu chẳng có gì để cho nó. Vậy trong dầu phải có thứ gì đó có cái để cho.

::: figure fig:wrk-two-layers {fig=i2-13-two-layers width=1}
Nước ở dưới, dầu ở trên. Chất chiết HL sống trong dầu. Ở mặt phân cách, nó đưa H⁺ cho nước và mang một ion kim loại lên. Đây là hình vẽ.
:::

Thứ đó là một phối tử có hai phía. Một phía là cái đuôi carbon dài, béo, giữ nó ở trong dầu. Phía kia là một bàn tay có nhóm OH. Ở mặt phân cách giữa hai lớp, nó có thể nhả H⁺ ra và nắm lấy một kim loại. Hai phối tử như thế, mỗi phối tử mang một điện tích, tạo ra phức chất $\ce{ML2}$ không có điện tích. Nhìn từ ngoài thì nó toàn là chất béo. Nó đi vào dầu, và kim loại đi theo.

$$\ce{M^2+} + 2\,\ce{HL}_\text{(dầu)} \rightleftharpoons {\ce{ML2}}_\text{(dầu)} + 2\,\ce{H+}$$

Một phối tử như vậy gọi là chất chiết. Hãy nhìn vế phải của phương trình: cứ một kim loại đi lên thì có hai H⁺ đi xuống. Vậy độ acid của nước có phần quyết định ở đây.

::: example ex:wrk-oil-and-acid (Một đơn vị pH)
Lượng kim loại trong dầu phụ thuộc vào pH ra sao?

*Hằng số* của phản ứng là

$$K = \frac{[\ce{ML2}]_\text{dầu}\,[\ce{H+}]^2}{[\text{M}]\,[\ce{HL}]_\text{dầu}^2}$$

<!-- chb:allow Q003 M là một kim loại bất kì -->

*Hỏi tỉ số* giữa kim loại trong dầu và kim loại trong nước, và gọi nó là $D$:

$$D = \frac{[\ce{ML2}]_\text{dầu}}{[\text{M}]} = K\,\frac{[\ce{HL}]_\text{dầu}^2}{[\ce{H+}]^2}$$

Giữ cho chất chiết dư nhiều, để $[\ce{HL}]$ gần như không đổi. Khi đó $D$ đi theo $1/[\ce{H+}]^2$. Tăng một đơn vị pH nghĩa là H⁺ ít đi mười lần, và $D$ lớn lên *một trăm* lần.

*pH ở điểm giữa.* Khi $D = 1$ và hai lớp có cùng thể tích, một nửa kim loại nằm trong dầu. Gọi pH này là pH½. Khi đó

$$\log D = 2\,(\text{pH} - \text{pH}_{1/2})$$

Cao hơn điểm ấy một đơn vị thì 99 % nằm trong dầu. Thấp hơn một đơn vị thì 1 %.
:::

Với mỗi chất chiết, mỗi kim loại có pH½ riêng. Nếu hai kim loại có pH½ khác nhau, hãy chọn một pH ở giữa, và một kim loại đi lên còn kim loại kia ở lại.

## Ai đi trước? {#sec:wrk-who-goes}

Năm 2005, Leszek Gotfryd đo pH ở điểm giữa của bốn kim loại với nhiều chất chiết, ở 20 °C [@gotfryd2005]. Đây là hai trong số đó. Cả hai đều giữ bằng các nguyên tử oxygen trên phosphorus. Ở A, hai trong bốn thứ gắn vào phosphorus là chuỗi carbon; ở B, các chuỗi ấy gắn vào qua oxygen.

| | kẽm | đồng | cobalt | nickel |
| --- | --- | --- | --- | --- |
| A, một acid phosphinic | 2,75 | 3,3 | 5,0 | 6,7 |
| B, một acid phosphoric | 1,8 | 3,1 | 3,6 | 4,2 |

::: figure fig:wrk-hands {fig=i2-13-oily-hands width=1}
Ba chất chiết. Ở A và B, một oxygen mang H và một oxygen nối đôi cùng nằm trên một phosphorus. C, một oxime, giữ bằng một oxygen và một nitrogen. Những cái đuôi dài được vẽ màu xám.
:::

::: example ex:wrk-cobalt-from-nickel (Cobalt lên, nickel ở lại)
Chất nào tách cobalt khỏi nickel tốt hơn, và tốt đến đâu?

*Khoảng cách giữa hai điểm giữa* là 6,7 − 5,0 = 1,7 với A và 4,2 − 3,6 = 0,6 với B.

*Tỉ số của hai $D$* ở pH nào cũng là $10^{2 \times 1{,}7} = 10^{3{,}4} = 2500$ với A và $10^{1{,}2} = 16$ với B.

*Chọn pH chính giữa.* Với A đó là 5,85. Ở đó $D$ của cobalt là $10^{2 \times 0{,}85} = 50$, nên 98 % cobalt nằm trong dầu. Với nickel, số ấy là 1/50, nên cũng có 2 % nickel ở đó. Với B, ở pH 3,9, là 80 % cobalt và 20 % nickel.

*Nhận xét.* Một bước với A làm được việc mà với B phải mất nhiều bước. Dù sao trong thực tế người ta cũng không dừng sau một bước: hai lớp đi qua một dãy bể theo hai chiều ngược nhau.

*Kiểm tra.* 1/(1 + 1/50) = 0,980, và 1/(1 + 50) = 0,020. Cộng lại bằng một, đúng như phải thế với hai điểm nằm cách đều chính giữa.
:::

::: figure fig:wrk-who-goes {fig=i2-13-who-goes-into-oil width=1}
Phần nằm trong dầu theo pH, bên trên là chất chiết A, bên dưới là B. Các điểm giữa là số đo [@gotfryd2005]. Các đường cong thì không: chúng được vẽ qua các điểm ấy theo quy tắc của ví dụ, với thể tích bằng nhau và nhiều chất chiết.
:::

## Vì sao lại theo thứ tự này? {#sec:wrk-why-order}

Bây giờ hãy đọc bảng ấy và nhớ đến Chương 10. Dãy Irving-Williams (@law:stb-irving-williams) nói rằng gần như phối tử nào cũng giữ nickel tốt hơn cobalt, và giữ đồng tốt nhất. Với A và B, nickel lại đi *sau cùng*, còn kẽm đi đầu. Dãy ấy hỏng rồi sao?

Hãy nhớ đến phía bên kia. Kim loại không từ hư không mà đến. Nó đến từ sáu phân tử nước, và phải bỏ chúng lại. Điều quyết định là *hiệu* giữa phối tử và nước.

Một bài báo năm 2026 đo các khe của kim loại trong dầu và trong nước [@raiguel2026]. Với nickel trong nước, khe là $\qty{8500}{cm^-1}$. Với chất chiết B, nó hẹp hơn, $\qty{8140}{cm^-1}$. Nhờ các electron d, nickel được một phần lợi bằng 1,2 lần khe (@def:hmp-stabilization). Vậy trên đường vào dầu, nó mất

<!-- chb:allow I001 1,2 là số thập phân có dấu phẩy, công thức giống hệt bản tiếng Anh -->
$$1{,}2 \times (8500 - 8140) = \qty{432}{cm^-1} = \qty{5.2}{kJ/mol}$$

Kẽm có mười electron d. Phần lợi của nó bằng không trong nước và cũng bằng không trong dầu. Nó chẳng có gì để mất, nên đi trước.

Còn nếu phối tử có khe *rộng hơn* nước? Khi đó mọi thứ phải đảo lại. Chất chiết C giữ bằng một nitrogen và một oxygen. Với đồng, khe của nó là 15 200, so với 12 400 trong nước và 11 600 với B. Và với loại phối tử này, thứ tự là đồng, nickel, cobalt, kẽm [@raiguel2026]: lại là dãy Irving-Williams. Trong phép đo của Gotfryd, kẽm cần pH 6,1 với nó, thay vì 1,8 với B [@gotfryd2005].

::: figure fig:wrk-gap-decides {fig=i2-13-gap-turns-the-order width=1}
Khe của đồng(II) với chất chiết B, với nước, và với chất chiết C [@raiguel2026]. Ở bên trái nước, kim loại có phần lợi d bị mất trên đường vào dầu. Ở bên phải nước, nó được thêm.
:::

Vậy công việc này phụ thuộc vào *khe*, và vào phép so với nước. Đó chính là bảng những cái bướu mà bạn đã vẽ ở Chương 7. Ở đó, nó nói về những lượng nhiệt không ai để ý. Ở đây, nó quyết định cobalt nằm trong bể nào.

Khe chưa phải là tất cả. Giữa cobalt và nickel, A tốt hơn B nhiều, dù cả hai giữ bằng cùng những nguyên tử. Hình dạng của các đuôi và khoảng không gian còn lại cũng có phần. Không ai tìm ra được số 1,7 ấy chỉ với cây bút chì.

Hãy hỏi thêm lần nữa câu đầu tiên của hộ chiếu: có bao nhiêu láng giềng? Trong nước, cobalt(II) có sáu. Trong dầu có A hoặc B, ánh sáng của nó là ánh sáng của cobalt có *bốn* láng giềng, xếp thành tứ diện [@raiguel2026]. Giữa những cái đuôi kềnh càng, bốn láng giềng chiếm ít chỗ hơn sáu. Nickel trong phép tính nhỏ của ta thì vẫn có sáu. Cũng theo bài báo ấy, sự thay đổi này ít ảnh hưởng đến thứ tự của các kim loại, nên nó cũng không phải là toàn bộ câu trả lời cho số 1,7.

## Rồi quay về {#sec:wrk-back}

Một kim loại nằm trong dầu thì chẳng ai dùng được. Làm sao lấy nó ra?

Bạn đã có câu trả lời. Giảm một đơn vị pH thì $D$ còn một phần trăm. Khi dầu ấy gặp acid, phản ứng chạy ngược: H⁺ về với phối tử, kim loại xuống nước, lần này không còn kẻ láng giềng của nó. Dầu cùng phối tử trở lại như cũ và quay về bể đầu tiên.

::: figure fig:wrk-cycle {fig=i2-13-acid-takes-it-back width=1}
Chuyến khứ hồi của một phối tử. Bên trái, nó lấy cobalt ở pH 5,85. Bên phải, nó đưa cobalt cho acid và lấy lại H⁺ của mình. Kim loại đi qua, phối tử ở lại. Đồng tiền phải trả là H⁺.
:::

Hãy so với gadolinium. Ở đó, một phối tử buông ra trong acid là hỏng việc. Ở đây, một phối tử *không* buông thì vô dụng, vì mỗi ion kim loại sẽ tốn một phối tử mới. *Bền quá* cũng là một lỗi. Hằng số phải lớn vừa đủ để đổi chiều được khi độ acid thay đổi.

(Những nhà máy như thế làm việc với acid mạnh và với những dung dịch cháy được, trong bể kín và với người được đào tạo. Đây là một câu chuyện về cân bằng, không phải lời hướng dẫn. Và không ai mở pin ở nhà để lấy cobalt: pin có thể bốc cháy, và phải để nguyên như vậy mà đưa đến điểm thu gom.)

## Một bàn tay cho sắt {#sec:wrk-iron-catcher}

Con người không phải là kẻ đầu tiên đi câu kim loại. Trong đất có không khí, sắt ở dạng sắt(III), và gần như toàn bộ là gỉ rắn. Nấm cần sắt mà không đi đến chỗ sắt được. Thế là nó gửi một phân tử đi, phân tử ấy nắm một ion sắt, rồi nấm thu phân tử về.

::: figure fig:wrk-iron-catcher {fig=i2-13-iron-catcher width=1}
Kẻ bắt sắt của một loài nấm, lấy từ tinh thể của nó [@hossain1997]. Ba cánh tay trên một vòng sáu mắt xích giữ sắt bằng sáu nguyên tử oxygen ở 197 đến 203 pm. Các nguyên tử hydrogen không được vẽ.
:::

Hãy xem xét nó bằng những dụng cụ của tập sách này. Sắt(III) nhỏ, điện tích cao: cứng. Kẻ bắt sắt đưa oxygen cho nó, sáu lần. Cả sáu đến từ một phân tử, nên một sắt giải phóng cả một lớp áo nước (@law:che-count-the-free). Năm electron d không cho phần lợi nào và không đòi hình dạng riêng. Dựa vào bảng, không ai có thể thiết kế nó tốt hơn, mà nó lại già hơn mọi cái bảng.

Còn đường về? Nấm phải lấy sắt ra khỏi cái càng của chính mình. Ở đây bạn lại đoán trước được. Sắt(II) to hơn và có điện tích nhỏ hơn, nên những oxygen như thế giữ nó kém hơn nhiều. Một electron, và bàn tay mở ra. Lại chính là electron của mực.

## Điều không bảng nào đoán trước {#sec:wrk-no-table}

Bây giờ bạn đã đi qua năm công việc, và ở mỗi việc, bốn câu hỏi là đủ để *hiểu*. Chúng có đủ để *đoán trước* không? Hãy thành thật.

::: figure fig:wrk-no-table {fig=i2-13-what-no-table-foretells width=1}
Điều bạn nói được về một phối tử mới trước khi có người làm ra nó, và điều bạn không nói được.
:::

Từ một hình vẽ, bạn nói được nguyên tử nào hợp với kim loại nào, một cái càng hay một cái vòng có giúp ích không, có bao nhiêu electron độc thân, và dãy kim loại sẽ đi theo chiều nào. Bạn không nói được hằng số, dù chỉ cần đúng trong một luỹ thừa của mười. Bạn không nói được kim loại ở lại bao lâu: người ta biết vòng thì chậm là vì đã có người đo. Bạn không nói được phức chất sẽ tan trong dầu hay tách ra ở mặt phân cách thành lớp thứ ba. Còn nó làm gì trong vật sống thì không đọc được từ bảng nào: không ai đoán trước được những vi khuẩn dài ngoằng kia.

Đó không phải là điểm yếu của môn học khiến bạn phải xấu hổ. Đó là lí do vẫn còn việc để làm. I3 hỏi chuyện gì xảy ra khi kim loại liên kết với carbon, I6 hỏi kim loại làm gì trong vật sống, và I7 hỏi chuyện gì xảy ra trên đường, giữa bức hình đầu và bức hình cuối.

## Hộ chiếu của chất chiết {#sec:wrk-passport-oil}

| Câu hỏi | Trả lời |
| --- | --- |
| Kim loại | cobalt(II) và nickel(II), bảy và tám electron d |
| Láng giềng | các nguyên tử oxygen trên phosphorus, bên ngoài là lớp áo béo |
| Khe | hẹp hơn trong nước, nên kim loại có phần lợi d bị mất |
| Spin | ba electron độc thân ở cobalt, hai ở nickel; ở đây không có vai trò gì |
| Độ bền và thời gian | pH½ 5,0 và 6,7; hai lớp được trộn trong 10 phút [@gotfryd2005] |
| **Công việc phụ thuộc vào** | **độ bền đổi chiều được bằng acid, và khe** |
| Cái gì hỏng | yếu quá thì không lấy được gì, bền quá thì không trả lại gì |

::: check chk:wrk-oil
1. Một thứ nước có kẽm(II), đồng(II) và nickel(II) đang ở pH 5, thể tích bằng thể tích dầu có chất chiết A. Kim loại nào nằm phần lớn trong dầu? Ở pH nào thì một nửa đồng trở lại nước, và ở pH nào thì một nửa kẽm trở lại?
2. Có người có một chất chiết mới với pH½ = −3 cho cobalt. Cô ấy tự hào về nó. Về sau cô ấy sẽ kêu trời vì chuyện gì?
3. Một chất chiết có khe rộng hơn trong nước. Nickel hay kẽm đi trước?
:::

**Nhìn lại.** Một phối tử mặc áo béo, một đồng tiền tên là H⁺, và một phép so với nước. Bạn đã gặp bốn câu hỏi ấy năm lần, và mỗi lần một câu khác làm nên việc. Ở trang sau, chúng đang chờ trong bếp nhà bạn.
