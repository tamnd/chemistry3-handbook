---
title: Chọn một cơ sở tính toán
source: content/T1-chemical-engineering-principles/02-units-flow-and-composition/05-choose-a-basis.md
source_hash: df5f698e
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người đưa cho bạn một chất khí dưới dạng một danh sách phần trăm và hỏi khối lượng của nó. Khối lượng của bao nhiêu khí? Không ai nói. Bạn có thể nghĩ là thiếu một con số. Thật ra bạn được tự do: bạn có thể tự chọn lấy.

::: definition def:ucf-basis (Cơ sở tính toán) {lean="none: định nghĩa một sự lựa chọn, không có gì để chứng minh"}
**Cơ sở tính toán** là lượng, hoặc khoảng thời gian, mà bạn lấy để làm cả bài toán. Bạn chọn nó trước dòng đầu tiên, bạn ghi nó ở đầu trang, và mọi con số bên dưới đều thuộc về nó.
:::

"Cho 1000 kg nước mía" là cơ sở của bài si-rô ở Chương 1. "Cho 100 mol không khí" là cơ sở của bảng trong @ex:ucf-air. Các phần tính ra ở cuối không phụ thuộc vào nó. Nếu bạn lấy 200 mol, mỗi hàng gấp đôi, tổng gấp đôi, và mọi phần vẫn như cũ.

## Cơ sở nào tốt nhất? {#sec:ucf-good-basis}

Cơ sở tốt nhất là cơ sở làm cho dòng đầu tiên dễ viết. Hãy nhìn xem bạn đã biết gì.

- *Biết các phần theo số mol:* lấy 100 mol. Mỗi phần trăm thành luôn số mol, mà bạn chưa phải tính gì.
- *Biết các phần theo khối lượng:* lấy 100 kg hoặc 1000 kg.
- *Biết một lưu lượng, và hỏi một lưu lượng:* lấy một giờ, hoặc một ngày.
- *Có thứ đi thẳng qua:* lấy chính nó. Phần sau của mục này cho thấy vì sao.

::: figure fig:ucf-basis-changes-the-sum {fig=t1-02-basis-changes-the-sum width=1}
Một bài toán với bốn cơ sở. Cả bốn cho cùng một đáp số. Cách đầu tiên thì ngắn, còn các cách kia bắt đầu bằng những việc chẳng ai yêu cầu.
:::

@fig:ucf-basis-changes-the-sum có một bài toán và bốn cơ sở. Lần nào đáp số cũng giống nhau. Cái khác nhau là đường đi dài hay ngắn.

::: example ex:ucf-loop-gas (Khí cho một nhà máy ammonia)
*Câu hỏi.* Khí cho một nhà máy ammonia có 24,75 phần trăm nitơ, 74,25 phần trăm hydrogen và 1,00 phần trăm argon, theo số mol. Một mol khí ấy nặng bao nhiêu? Thành phần này là số tròn của chúng tôi, và Chương 5 sẽ dùng lại nó.

*Cơ sở:* 100 mol khí, vì các phần tính theo số mol.

| Khí | Lượng chất, mol | Khối lượng mol, g/mol | Khối lượng, g |
| --- | ---: | ---: | ---: |
| \ce{N2} | 24,75 | 28,014 | 693,3 |
| \ce{H2} | 74,25 | 2,016 | 149,7 |
| \ce{Ar} | 1,00 | 39,95 | 40,0 |
| *tổng* | 100,00 | | 883,0 |

*Câu trả lời.* 100 mol nặng 0,883 kg, nên một mol nặng 8,83 g.

*Nhìn lại.* Ba phần tư số phân tử là hydrogen, mà chúng chỉ mang 17 phần trăm khối lượng. Cứ một trăm phân tử mới có một argon, mà argon có 4,5 phần trăm khối lượng. Ở Chương 5, vị khách nhỏ này gây ra rất nhiều rắc rối.
:::

## Một hệ số cho mọi hàng {#sec:ucf-scale}

Bạn tính với 100 mol. Nhà máy thì không. Chẳng hạn, mỗi giờ nó lấy vào 1000 kg khí này. Bạn có phải làm lại từ đầu không?

Không. Bạn đã có đáp số cho 0,883 kg. Nhà máy có 1000 kg. Vậy mọi thứ đều lớn lên theo hệ số
$$ \frac{\qty{1000}{kg}}{\qty{0.883}{kg}} = \qty{1132.5}{} , $$
và đó là cùng một hệ số cho *mọi* hàng, mọi cột. Nitơ là $24{,}75 \times 1132{,}5 = 28{\,}000$ mol mỗi giờ, hydrogen là 84 100 mol, argon là 1130 mol. Các phần không hề thay đổi.

::: figure fig:ucf-scale-up-and-down {fig=t1-02-scale-up-and-down width=1}
Từ bài toán nhỏ đến lưu lượng thật. Một hệ số cho mọi con số. Phần trăm và khối lượng mol không nhân với hệ số, vì chúng không nói có bao nhiêu.
:::

Những con số nào được nhân với hệ số? Tất cả những con số nói *bao nhiêu*: kilôgam, mol, lít, và các lưu lượng của chúng. Những con số nào không? Các phần, khối lượng riêng, khối lượng mol, nhiệt độ. Nồi canh to hơn không mặn hơn, và cũng không nóng hơn (@fig:ucf-scale-up-and-down).

Có một cách làm hỏng tất cả. Đừng bắt đầu với 100 mol cho một dòng rồi lại 100 mol cho một dòng thứ hai của cùng nhà máy. Hai dòng ấy không lớn bằng nhau, và chỉ một trong hai được làm cơ sở. Độ lớn của dòng kia tính ra được từ đó, hoặc phải có người cho bạn biết.

## Thứ đi thẳng qua {#sec:ucf-what-stays}

Đây là cơ sở thứ tư, và là cơ sở khôn ngoan. Trong nhiều nhà máy có một chất đi vào bằng một lối, đi ra bằng một lối, và không có gì xảy ra với nó. Phần khô của bánh mì là như thế trong cái lò sấy bánh. Nếu bạn nắm lấy chất này, nó buộc hai dòng lại với nhau.

::: example ex:ucf-rusk (Bánh mì thành bánh mì sấy)
*Câu hỏi.* 100 kg bánh mì có 38 phần trăm nước được sấy từ từ cho đến khi còn 5 phần trăm nước. Đó là bánh mì sấy. Được bao nhiêu bánh mì sấy?

*Cơ sở:* 62 kg phần khô của bánh. Chúng đi vào, và chúng đi ra.

*Trong bánh mì sấy.* Bây giờ phần khô là 95 phần trăm của tổng. Vậy bánh mì sấy nặng
$$ \frac{\qty{62.0}{kg}}{\qty{0.95}{}} = \qty{65.3}{kg} . $$

*Nhìn lại.* Phần trăm nước giảm đi 33, từ 38 xuống 5. Nhiều người bớt đi 33 kg và nói "67 kg". Thế là sai, vì 5 phần trăm kia là phần của một cái tổng khác. Thật ra bánh đã mất 34,7 kg.
:::

::: figure fig:ucf-substance-that-stays {fig=t1-02-substance-that-stays width=1}
Phần khô của bánh đi thẳng qua. Nó là 62 phần trăm của những gì đi vào và 95 phần trăm của những gì đi ra, và cả hai lần nó đều là 62 kg.
:::

Khi không khí khô hút thêm nước, chính không khí khô là chất như thế. Trong ngọn lửa, đó là nitơ. Trong nhà máy ammonia, đó là argon. Khi gặp một bản vẽ mới, hãy tìm chất mà không có gì xảy ra với nó. Bạn đã làm việc này một lần rồi, ở Chương 1: đó là đường trong si-rô.

Bây giờ bạn có mọi thứ mà một mũi tên cần. Nó có một lưu lượng, trong đó có thời gian. Nó có một thành phần, với một cái tổng rõ ràng. Và nó có một cơ sở ghi ở đầu trang.

::: check chk:ucf-basis
1. Một danh sách quặng cho các phần trăm theo khối lượng. Bạn chọn cơ sở nào?
2. Bạn đã tính với 100 mol, còn nhà máy lấy vào 5000 mol mỗi giờ. Một phần là 12 phần trăm, một khối lượng là 1,2 kg. Với nhà máy, hai con số ấy là bao nhiêu?
3. Sữa có 13 phần trăm chất khô, còn sữa bột có 96 phần trăm. Từ 1000 kg sữa, bạn thu được bao nhiêu sữa bột?
4. Một người bạn lấy 100 kg nước mía *và* 100 kg si-rô làm cơ sở. Bạn nói gì?
:::
