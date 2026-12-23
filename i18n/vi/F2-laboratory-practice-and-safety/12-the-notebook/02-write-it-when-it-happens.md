---
title: Viết ngay lúc nó xảy ra
source: content/F2-laboratory-practice-and-safety/12-the-notebook/02-write-it-when-it-happens.md
source_hash: d6b69938
translator: agent:vi-2026-12
reviewed_by: ""
---

Màn hình cân hiện 12,6 g. Tay bạn ướt, và cuốn sổ nằm ở bàn bên kia. Ngay đây lại có một tờ khăn giấy.

## Tờ khăn giấy {#sec:nbk-paper-towel}

Bạn biết chuyện này kết thúc ra sao rồi. @fig:nbk-paper-towel vẫn cứ vẽ nó ra.

::: figure fig:nbk-paper-towel {fig=f2-12-paper-towel width=1}
Hai con đường từ màn hình vào cuốn sổ. Trên con đường phía trên, con số có bốn dịp để thất lạc.
:::

Trên con đường phía trên không có ai lười. Con số *đã* được viết ra ngay lập tức. Nhưng nó được viết ở một nơi mà không ai giữ lại.

Có một lí do để nghiêm khắc ở chỗ này. Phần lớn mọi việc trong phòng thí nghiệm đều làm lại được. Bạn có thể cân lần thứ hai, chừng nào cái đĩa còn đó. Nhưng đến tối thì cái đĩa đã rửa sạch. Từ lúc ấy, dấu vết duy nhất của khoảnh khắc kia là những gì có trên giấy.

Vì vậy cuốn sổ nằm ở nơi có việc, mở sẵn, với cây bút đặt trên. Nếu một bàn tay ướt để lại vết mực xanh trên trang giấy, thì đó là một vết tốt.

## Màn hình đã nói gì {#sec:nbk-raw}

Giả sử tờ khăn giấy vẫn khô. Trên đó ghi 12,6, và trang viết buổi tối ghi "Muối: 12,6 g". Có gì sai không? Có một con số, lại có cả đơn vị.

Màn hình không nói như thế. Màn hình chẳng biết gì về muối. Nó nói rằng thứ đứng trên đĩa cân nặng 12,6 g, và trên đó có muối *cùng một cái đĩa*. Trên đường đến trang giấy, người viết đã nghĩ thêm một chút, và nghĩ sai.

::: definition def:nbk-raw-data (Số liệu thô) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Số liệu thô** là bản ghi đầu tiên về điều mà màn hình hoặc con mắt đã cho. Số liệu thô gồm giá trị với đủ mọi chữ số, đơn vị, dụng cụ, và đúng cái gì đã được đo, và chúng có trước mọi phép tính.
:::

Từ đó suy ra quy tắc cho trang giấy. Giá trị thô ở bên trái. Phép tính ở bên phải, và nó nói rõ nó được làm từ những gì. @fig:nbk-raw có cả hai.

::: figure fig:nbk-raw {fig=f2-12-raw-and-worked-out width=1}
Bên trái giữ những gì các màn hình đã cho, bên phải giữ những gì đã tính ra từ đó.
:::

Bên trái có ích gì, khi bên phải đã có câu trả lời? Bạn sẽ biết vào cái ngày mà câu trả lời sai.

::: example ex:nbk-lost-tare (Cái đĩa bị quên)
Hai người tách cùng một hỗn hợp 32,0 g. Buổi tối cả hai đều viết: cát 19,8 g, muối 12,6 g, kẹp 2,0 g. Rồi họ cộng lại:

$$ \qty{19.8}{} + \qty{12.6}{} + \qty{2.0}{} = \qty{34.4}{g}. $$

Nhiều hơn lúc đầu 2,4 g. Khối lượng không từ đâu mà sinh ra, vậy có một dòng sai. Nhưng là dòng nào?

*Trang thứ nhất* có ba kết quả và không có gì khác. Có thể cát còn ướt. Có thể kẹp đã được cân cùng với nam châm. Có thể muối đã được cân cùng một thứ ở bên dưới. Cả ba điều đều có thể, và trang giấy không chọn được. Phải làm lại từ đầu.

*Trang thứ hai* có các dòng thô: "đĩa, rỗng 3,0 g" và "đĩa + muối 12,6 g". Bây giờ cái sai tự lộ ra. Muối là

$$ \qty{12.6}{} - \qty{3.0}{} = \qty{9.6}{g}, $$

và tổng là $19{,}8 + 9{,}6 + 2{,}0 = \qty{31.4}{g}$. Thế là ít hơn 32,0 g một chút, và đúng là phải như vậy khi vài hạt còn sót lại.

Hai người mắc cùng một lỗi. Một người sửa được lỗi ấy, một tuần sau, bằng một cây bút.
:::

::: pitfall pit:nbk-result-is-data (Kết quả chính là số liệu)
Ta dễ muốn chỉ viết kết quả thôi, vì ai cũng hỏi về nó. Nhưng một kết quả là một giá trị thô cộng với một ý nghĩ. Nếu ý nghĩ sai mà giá trị thô đã mất, thì mất cả hai. Hãy giữ giá trị thô, và lúc nào cũng sửa được ý nghĩ.
:::

Nếu bạn bấm nút về không, và cái cân tự trừ cái đĩa đi thì sao? Khi đó màn hình hiện 9,6 g thật, và đó là giá trị thô. Hãy viết bên cạnh "đã về không cùng với đĩa". Nếu không, sẽ có người trừ cái đĩa thêm một lần nữa.

## Một số không đã đo được {#sec:nbk-zero}

Thô cũng có nghĩa là *đủ mọi chữ số*. Màn hình hiện 5,00 g, và viết "5 g" thì dễ hơn. Bớt đi hai số không, hại gì đâu? Hãy so hai dải trong @fig:nbk-digits.

::: figure fig:nbk-digits {fig=f2-12-digits-that-count width=0.8}
Một dòng ghi nói gì về khối lượng. Với một số không, giá trị thật có thể nằm ở bất cứ đâu trong dải rộng, còn với hai số không thì nằm trong dải hẹp.
:::

"5,0 g" nói rằng cái cân đã hiện 5,1 hoặc 4,9 nếu khối lượng khác đi một chút. Nó để ngỏ mọi giá trị từ 4,95 đến 5,05 g. "5,00 g" chỉ để ngỏ từ 4,995 đến 5,005 g, hẹp hơn mười lần. Số không thứ hai không phải là đồ trang trí. Nó là một phép đo, có người đã bỏ tiền mua cái cân tốt hơn để có nó, và nó chỉ tốn một nét bút.

Chiều ngược lại cũng sai. Nếu cân nhà bếp hiện 5 mà bạn viết 5,00 thì bạn đã bịa ra hai chữ số.

## Một đường gạch qua nó {#sec:nbk-strike}

Bây giờ là điều mà ai cũng làm. Bạn đọc màn hình, viết "16,2 g", nhìn lại, và nó ghi 12,6. Các chữ số đã đổi chỗ cho nhau trên đường từ mắt đến tay. Làm gì bây giờ?

Bàn tay đi tìm cục tẩy, hoặc tô đậm số 1 và số 2 đè lên số 16. Hãy xem hết @fig:nbk-strike trước khi để nó làm thế.

::: figure fig:nbk-strike {fig=f2-12-strike-do-not-erase width=1 interactive=strike-do-not-erase}
Một con số sai và cách sửa. Trong hình động, bạn cũng có thể chọn cục tẩy, rồi đếm xem một năm sau người đọc hỏi những gì.
:::

Một đường gạch, để số cũ vẫn đọc được. Số mới ở bên cạnh, không đè lên. Rồi vài chữ: vì sao, lúc nào, ai. Mất mười giây.

Nhưng giữ một con số sai để làm gì? Hãy nhìn hai trang sau một năm, trong @fig:nbk-erased.

::: figure fig:nbk-erased {fig=f2-12-erased-and-struck width=1}
Cùng một lỗi và cùng một giá trị mới. Trong hai trang, chỉ một trang còn tự giải thích được.
:::

Trang bên trái có một bí mật. Có lẽ nó vô hại. Cũng có lẽ số đầu tiên mới đúng, và có người đã muốn một số đẹp hơn. Người đọc không thể biết, và từ lúc đó cũng bớt tin những con số khác trên trang ấy một chút. Bên phải không có bí mật nào. Ai mà chẳng có lúc đảo chữ số.

Còn một lí do thứ hai. Đôi khi chính *chỗ sửa* mới là chỗ sai. Bạn gạch một giá trị vì nó không khớp, rồi ba tuần sau hiểu ra rằng đó là giá trị duy nhất đúng. Nếu vẫn đọc được thì bạn lấy lại được nó.

Hãy nhìn lại các trang của Marie Curie trong @fig:nbk-curie-spread một lần nữa. Ở trang bên phải, vài con số bị viết đè bằng số khác, và chúng tôi không đọc được số nằm bên dưới. Bà cũng có lúc như thế.

::: example ex:nbk-factor-of-ten (Mất chín mươi phần trăm?)
Một sinh viên làm sạch 2,60 g một chất rắn trắng bằng cách cho nó kết tinh. Trang giấy kết thúc bằng "hiệu suất 0,25 g". Như thế thì

$$ \frac{\qty{0.25}{}}{\qty{2.60}{}} = \qty{0.096}{} = \qty{9.6}{}\,\%. $$

Mất chín phần mười ư? Nhưng đống chất trong đĩa trông gần to bằng lúc trước. Trước khi có ai đem đổ nó đi, còn hai dòng thô phải xem: "đĩa, rỗng 31,42 g" và "đĩa + tinh thể 33,92 g". Vậy

$$ \qty{33.92}{} - \qty{31.42}{} = \qty{2.50}{g}, \qquad \frac{\qty{2.50}{}}{\qty{2.60}{}} = \qty{0.962}{} = \qty{96.2}{}\,\%. $$

Gần như không mất gì. Cây bút đã đặt dấu phẩy nhầm chỗ. Bạn sinh viên gạch một đường qua 0,25, viết 2,50 bên cạnh, và ghi thêm: "đặt nhầm dấu phẩy, xem các dòng thô".
:::

## Đồng hồ biết nhiều hơn bạn {#sec:nbk-times}

Có một ô gần như không tốn gì, và phần lớn mọi người bỏ qua: giờ, ghi bên lề, ở mỗi bước. Phần lớn các ngày sẽ không ai cần đến nó. Rồi có hôm việc lọc mất cả buổi sáng, và bạn muốn biết vì sao. @fig:nbk-times có trang giấy của một buổi sáng như thế.

::: figure fig:nbk-times {fig=f2-12-time-in-the-margin width=1}
Một buổi sáng chậm. Các thanh được tính ra từ những giờ ghi trên trang. Các thanh đỏ dài là lúc nước chảy qua giấy.
:::

Từ 10:02 đến 11:39 là 97 phút. Trong đó có $35 + 27 + 25 = 87$ phút bạn sinh viên đứng nhìn nước nhỏ giọt. Trí nhớ sẽ nói "lâu ơi là lâu" và đổ tại việc rửa. Trang giấy nói rằng nó chậm ngay từ giọt đầu tiên, và dòng lúc 10:08 có một lí do đáng tin. Toàn bộ cát đã lên giấy cùng với nước, và những hạt mịn bịt kín các lỗ.

Lúc 10:08 cô không biết dòng ấy sẽ có ích. Đó chính là ý nghĩa của việc ghi giờ. Bạn không thể biết trước mình sẽ cần dòng nào.

## Điều này không định trước {#sec:nbk-surprise}

Còn những thứ không hợp với ô nào thì sao? Một tiếng động, một mùi, một màu đáng lẽ không có, cát trong cái đĩa sạch. Đó là những dòng mất đi trước tiên, vì ta ngượng, hoặc vì ta vội. Hãy cho chúng một khung riêng, như trong @fig:nbk-surprise.

::: figure fig:nbk-surprise {fig=f2-12-surprise-box width=0.8}
Khung cho một điều bất ngờ, điền cho tờ giấy lọc để lọt cát trong giờ làm với cát và muối.
:::

Hãy điền vào khung *trước khi* bạn biết nó nghĩa là gì. Nếu chờ đến lúc hiểu ra điều bất ngờ, bạn sẽ chỉ viết phần nào hợp với lời giải thích của mình. Dòng cuối dành cho lời giải thích, và nó được phép sai.

Có khi khung ấy lại là thứ duy nhất đáng chú ý trên cả trang.

## Năm chữ và một hình phác {#sec:nbk-sketch}

Cái phễu đứng như thế nào? Bạn có thể viết cả một đoạn văn về nó, hoặc vẽ trong một phút. @fig:nbk-sketch có cả hai.

::: figure fig:nbk-sketch {fig=f2-12-sketch-of-a-set-up width=1}
Cùng một bộ dụng cụ, vẽ thành hình phác và viết thành đoạn văn. Hãy thử tìm trong đoạn văn xem đầu cuống phễu cách chất lỏng bao xa.
:::

Hình phác không đẹp, và nó có năm chữ. Nhưng nó cho thấy một điều mà không ai nghĩ đến chuyện viết ra: nước cao đến đâu, giấy lên đến đâu, cuống phễu kết thúc ở đâu. Nếu ngày mai dịch lọc bị đục, chỉ cần nhìn hình phác là biết nước có thể đã tràn qua mép giấy hay không.

Chụp một tấm ảnh chẳng phải tốt hơn sao? Nó nhanh hơn, và nó trung thực. Vậy mà nó có một điểm yếu riêng, và @fig:nbk-photo cho thấy điểm yếu ấy.

::: figure fig:nbk-photo {fig=f2-12-photo-is-not-enough width=1}
Hai tấm ảnh của cùng một cái đĩa, ở đây thì vẽ. Một cái thước và một tấm bìa nhỏ làm nên sự khác nhau.
:::

Một đống trắng trong đĩa. Muối, đường hay cát? Vào tháng Tư hay tháng Sáu? To bằng đồng xu hay bằng cái đĩa ăn? Trong một thư mục có chín trăm tấm ảnh, sau một tháng tấm bên trái chẳng còn giá trị gì. Tấm bên phải cần một cái thước, và một tấm bìa ghi số trang. Rồi hãy viết cả tên tấm ảnh lên trang giấy, để đi được theo cả hai chiều.

## Lúc mà nó đã có thể quan trọng {#sec:nbk-undated}

Tất cả những điều này nghe như phép lịch sự. Hãy nhớ lại @sec:rsk-january-2010, nơi một nhóm có giới hạn 100 mg mà chỉ nói miệng. Trong tháng trước tai nạn, họ làm những mẻ từ 50 đến 300 mg, rồi một mẻ khoảng 10 g. Những người điều tra cũng xem các cuốn sổ, và @fig:nbk-undated cho biết họ tìm thấy gì [@csb2011].

::: figure fig:nbk-undated {fig=f2-12-undated width=1}
Bên trái là điều mà bản báo cáo năm 2011 nói về các cuốn sổ. Hai cột kia là của chúng tôi. Chúng nói một dòng bình thường đã có thể làm được gì.
:::

Một cái ngày và một khối lượng có ngăn được tai nạn này không? Không ai nói được. Nhưng hãy tưởng tượng các trang có cả hai thứ ấy ở mỗi dòng, 50 mg, rồi 300 mg, và có người đọc chúng vào ngày thứ Sáu. Người ấy có một câu để hỏi vào thứ Sáu, chứ không phải sau tai nạn. Cuốn sổ không chặn được gì cả. Nó giúp một người khác nhìn thấy kịp lúc.

::: check chk:nbk-write-it-now
1. Màn hình hiện 7,30 g, và trang giấy ghi "7,3 g". Người viết đã vứt đi điều gì?
2. Một trang có những dòng này: "cốc 48,2 g", "cốc + bột 53,9 g", "bột 6,7 g". Dòng nào sai, và sau khi sửa thì trang giấy trông thế nào?
3. Thứ Hai bạn thấy một dòng của thứ Sáu ghi "đã thêm 25". Bạn chắc chắn đó là mililít. Bạn viết gì, và viết ở đâu?
4. Có người chụp ảnh màn hình và không viết gì. Tấm ảnh có phải là số liệu thô không? Còn thiếu gì?
5. Hãy nhìn lại @fig:nbk-times. Bạn sinh viên mong lần sau bớt được một giờ. Cô nên nghĩ về bước nào, và bước nào không đáng nghĩ đến?
:::

Trang của bạn bây giờ trung thực, và khó đọc. Nó có những dòng bị gạch, có giờ, có hình phác và một điều bất ngờ. Không ai khác chịu đọc mười trang như thế để biết một con số. Mục sau nói về con đường từ trang giấy đến một câu mà bạn nói to lên được, và về con đường quay lại.
